"""Provider-neutral structured LLM extraction with verifiable source spans.

The production adapter speaks the OpenAI Chat Completions-compatible HTTP
interface. Credentials are read from environment variables and never written
to run artefacts. Tests inject a fake provider and make no network calls.
"""
from __future__ import annotations

import hashlib
import ipaddress
import json
import math
import os
import re
import time
import urllib.error
import urllib.request
from urllib.parse import urlsplit
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Mapping, Protocol, Sequence

from .io import read_jsonl
from .propositions import make_proposition_id, surface_digest, validate_proposition_record

LLM_PIPELINE_VERSION = "0.1.0"
REQUIRED_INPUT_FIELDS = (
    "input_id", "episode_id", "document_id", "version_id", "version_order",
    "document_uri", "document_locator", "source_text", "source_record_ids", "evidence_ids",
)
REQUIRED_CANDIDATE_FIELDS = (
    "start", "end", "surface_text", "modal_surface", "modal_encoding", "force",
    "actor", "action", "object", "scope", "condition", "polarity", "exception",
)


class LLMProviderError(RuntimeError):
    """Provider or transport failure; secret credentials are excluded."""


@dataclass(frozen=True)
class OpenAICompatibleConfig:
    base_url: str
    api_key: str
    model: str
    timeout_seconds: float = 60.0
    max_retries: int = 2
    temperature: float = 0.0
    max_tokens: int = 2500
    json_mode: bool = True

    def __post_init__(self) -> None:
        """Validate endpoint and credentials before they enter run metadata."""
        if not isinstance(self.base_url, str) or not self.base_url:
            raise ValueError("base_url must be a non-empty HTTP(S) URL.")
        if self.base_url != self.base_url.strip():
            raise ValueError("base_url must not contain surrounding whitespace.")
        parsed = urlsplit(self.base_url)
        try:
            _ = parsed.port
        except ValueError as exc:
            raise ValueError("base_url contains an invalid port.") from exc
        host = parsed.hostname
        if (
            parsed.scheme not in {"https", "http"}
            or not parsed.netloc
            or not host
            or parsed.username
            or parsed.password
            or parsed.query
            or parsed.fragment
        ):
            raise ValueError(
                "base_url must be an HTTP(S) URL without embedded credentials, query, or fragment."
            )
        is_loopback = host.casefold() == "localhost"
        try:
            is_loopback = is_loopback or ipaddress.ip_address(host).is_loopback
        except ValueError:
            pass
        if parsed.scheme == "http" and not is_loopback:
            raise ValueError("Non-local provider endpoints must use HTTPS.")
        object.__setattr__(self, "base_url", self.base_url.rstrip("/"))

        if (
            not isinstance(self.api_key, str)
            or not self.api_key.strip()
            or "\\r" in self.api_key
            or "\\n" in self.api_key
        ):
            raise ValueError("api_key must be a non-empty single-line string.")
        if not isinstance(self.model, str) or not self.model.strip():
            raise ValueError("model must be a non-empty string.")
        if (
            isinstance(self.timeout_seconds, bool)
            or not isinstance(self.timeout_seconds, (int, float))
            or not math.isfinite(float(self.timeout_seconds))
            or self.timeout_seconds <= 0
        ):
            raise ValueError("timeout_seconds must be a finite positive number.")
        if (
            isinstance(self.max_retries, bool)
            or not isinstance(self.max_retries, int)
            or self.max_retries < 0
        ):
            raise ValueError("max_retries must be a non-negative integer.")
        if (
            isinstance(self.max_tokens, bool)
            or not isinstance(self.max_tokens, int)
            or self.max_tokens < 1
        ):
            raise ValueError("max_tokens must be a positive integer.")
        if (
            isinstance(self.temperature, bool)
            or not isinstance(self.temperature, (int, float))
            or not math.isfinite(float(self.temperature))
            or not 0 <= self.temperature <= 2
        ):
            raise ValueError("temperature must be a finite number in [0, 2].")

    @classmethod
    def from_environment(
        cls, *, base_url: str | None = None, model: str | None = None,
        timeout_seconds: float = 60.0, max_retries: int = 2,
        temperature: float = 0.0, max_tokens: int = 2500, json_mode: bool = True,
    ) -> "OpenAICompatibleConfig":
        api_key = os.environ.get("NORMTRACE_LLM_API_KEY")
        resolved_model = model or os.environ.get("NORMTRACE_LLM_MODEL")
        if not api_key:
            raise ValueError("Set NORMTRACE_LLM_API_KEY in the process environment.")
        if not resolved_model:
            raise ValueError("Set NORMTRACE_LLM_MODEL or pass --model.")
        return cls(
            base_url=(base_url or os.environ.get(
                "NORMTRACE_LLM_BASE_URL", "https://api.openai.com/v1"
            )).rstrip("/"),
            api_key=api_key,
            model=resolved_model,
            timeout_seconds=timeout_seconds,
            max_retries=max_retries,
            temperature=temperature,
            max_tokens=max_tokens,
            json_mode=json_mode,
        )

    def public_dict(self) -> dict[str, Any]:
        """Safe run-manifest view that deliberately excludes the API key."""
        return {
            "base_url": self.base_url,
            "model": self.model,
            "timeout_seconds": self.timeout_seconds,
            "max_retries": self.max_retries,
            "temperature": self.temperature,
            "max_tokens": self.max_tokens,
            "json_mode": self.json_mode,
            "credential_source": "NORMTRACE_LLM_API_KEY environment variable",
        }

class StructuredChatProvider(Protocol):
    def complete(
        self, messages: Sequence[Mapping[str, str]], config: OpenAICompatibleConfig,
    ) -> dict[str, Any]:
        """Return content, raw_response, request_id, usage, and attempt_count."""


class OpenAICompatibleProvider:
    """Small standard-library client for OpenAI Chat Completions-compatible APIs."""

    RETRYABLE_STATUS = {408, 409, 429, 500, 502, 503, 504}

    def complete(
        self, messages: Sequence[Mapping[str, str]], config: OpenAICompatibleConfig,
    ) -> dict[str, Any]:
        config.__post_init__()

        payload: dict[str, Any] = {
            "model": config.model,
            "messages": [dict(message) for message in messages],
            "temperature": config.temperature,
            "max_tokens": config.max_tokens,
        }
        if config.json_mode:
            payload["response_format"] = {"type": "json_object"}

        request = urllib.request.Request(
            config.base_url + "/chat/completions",
            data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
            headers={
                "Authorization": "Bearer " + config.api_key,
                "Content-Type": "application/json",
                "Accept": "application/json",
            },
            method="POST",
        )

        last_error: Exception | None = None
        for attempt in range(config.max_retries + 1):
            try:
                with urllib.request.urlopen(request, timeout=config.timeout_seconds) as response:
                    response_bytes = response.read()
                try:
                    raw = json.loads(response_bytes.decode("utf-8"))
                except (UnicodeDecodeError, json.JSONDecodeError) as exc:
                    raise LLMProviderError("Provider returned a non-JSON response envelope.") from exc
                if not isinstance(raw, dict):
                    raise LLMProviderError("Provider response envelope is not an object.")
                choices = raw.get("choices")
                if not isinstance(choices, list) or not choices:
                    raise LLMProviderError("Provider response contains no choices.")
                message = choices[0].get("message") if isinstance(choices[0], dict) else None
                content = message.get("content") if isinstance(message, dict) else None
                if isinstance(content, list):
                    content = "".join(
                        str(item.get("text", "")) for item in content
                        if isinstance(item, dict) and item.get("type") == "text"
                    )
                if not isinstance(content, str):
                    raise LLMProviderError("Provider response has no textual message content.")
                return {
                    "content": content,
                    "raw_response": raw,
                    "request_id": raw.get("id"),
                    "usage": raw.get("usage"),
                    "attempt_count": attempt + 1,
                }
            except urllib.error.HTTPError as exc:
                exc.close()
                last_error = LLMProviderError(
                    f"Provider returned HTTP status {exc.code}; response body suppressed."
                )
                if exc.code not in self.RETRYABLE_STATUS or attempt >= config.max_retries:
                    raise last_error from exc
                retry_after = exc.headers.get("Retry-After")
                try:
                    delay = float(retry_after) if retry_after else 2 ** attempt
                except ValueError:
                    delay = 2 ** attempt
            except (urllib.error.URLError, TimeoutError, OSError) as exc:
                last_error = LLMProviderError(
                    f"Provider transport error: {type(exc).__name__}; details suppressed."
                )
                if attempt >= config.max_retries:
                    raise last_error from exc
                delay = 2 ** attempt
            time.sleep(min(max(delay, 0.0), 20.0))

        raise LLMProviderError("Provider request exhausted retries.") from last_error


def _canonical_json(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def _sha256_text(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def _redact_secret(value: Any, secret: str) -> Any:
    """Recursively redact the configured API key from persisted artefacts."""
    if not secret:
        return value
    if isinstance(value, str):
        return value.replace(secret, "[REDACTED]")
    if isinstance(value, list):
        return [_redact_secret(item, secret) for item in value]
    if isinstance(value, tuple):
        return tuple(_redact_secret(item, secret) for item in value)
    if isinstance(value, dict):
        return {
            key: _redact_secret(item, secret)
            for key, item in value.items()
        }
    return value


def _write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )


def _write_jsonl(path: Path, rows: Sequence[Mapping[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as handle:
        for row in rows:
            handle.write(_canonical_json(dict(row)) + "\n")


def validate_extraction_input(record: Mapping[str, Any]) -> None:
    if not isinstance(record, Mapping):
        raise ValueError("Extraction input must be an object.")
    missing = [field for field in REQUIRED_INPUT_FIELDS if field not in record]
    if missing:
        raise ValueError(f"Missing extraction input fields: {', '.join(missing)}")
    for field in (
        "input_id", "episode_id", "document_id", "version_id",
        "document_uri", "document_locator", "source_text",
    ):
        if not isinstance(record[field], str) or not record[field].strip():
            raise ValueError(f"{field} must be a non-empty string.")
    if isinstance(record["version_order"], bool) or not isinstance(record["version_order"], int):
        raise ValueError("version_order must be an integer.")
    if record["version_order"] < 0:
        raise ValueError("version_order must be non-negative.")
    for field in ("source_record_ids", "evidence_ids"):
        values = record[field]
        if not isinstance(values, list) or any(
            not isinstance(value, str) or not value.strip() for value in values
        ):
            raise ValueError(f"{field} must be a list of non-empty strings.")
        if len(values) != len(set(values)):
            raise ValueError(f"{field} must not contain duplicate values.")


def _render_user_prompt(template: str, record: Mapping[str, Any]) -> str:
    marker = "{{SOURCE_PAYLOAD_JSON}}"
    if template.count(marker) != 1:
        raise ValueError("Prompt template must contain exactly one {{SOURCE_PAYLOAD_JSON}} marker.")
    metadata = {
        key: record.get(key) for key in (
            "input_id", "episode_id", "document_id", "version_id", "version_order",
            "document_uri", "document_locator", "commit_sha", "version_date", "section",
        )
    }
    payload = {
        "document_metadata": metadata,
        "source_text": record["source_text"],
    }
    serialized = json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True)
    return template.replace(marker, serialized)

def _candidate_to_proposition(
    candidate: Mapping[str, Any], source: Mapping[str, Any],
) -> dict[str, Any]:
    missing = [field for field in REQUIRED_CANDIDATE_FIELDS if field not in candidate]
    if missing:
        raise ValueError(f"Candidate missing fields: {', '.join(missing)}")
    start, end = candidate["start"], candidate["end"]
    source_text = source["source_text"]
    if (
        isinstance(start, bool) or not isinstance(start, int)
        or isinstance(end, bool) or not isinstance(end, int)
    ):
        raise ValueError("Candidate start/end offsets must be integers.")
    if not (0 <= start < end <= len(source_text)):
        raise ValueError("Candidate offsets are outside the source text.")
    exact_span = source_text[start:end]
    if candidate["surface_text"] != exact_span:
        raise ValueError(
            "Candidate surface_text is not an exact source_text substring at the supplied offsets."
        )

    modal_surface = candidate["modal_surface"]
    modal_encoding = candidate["modal_encoding"]
    if modal_surface is not None:
        if not isinstance(modal_surface, str) or not modal_surface.strip():
            raise ValueError("modal_surface must be a non-empty string or null.")
        if modal_surface not in exact_span:
            raise ValueError("modal_surface is not present in the exact quoted source span.")
    if modal_encoding == "rfcxml_entity":
        if (
            not isinstance(modal_surface, str)
            or re.fullmatch(r"&[A-Z][A-Z0-9-]*;", modal_surface) is None
        ):
            raise ValueError("rfcxml_entity requires an exact RFCXML entity modal_surface.")
    elif modal_encoding == "plain_text":
        if not isinstance(modal_surface, str) or modal_surface.startswith("&"):
            raise ValueError("plain_text encoding requires an exact non-entity modal_surface.")
    elif modal_encoding in {"implicit", "none"} and modal_surface is not None:
        raise ValueError("implicit/none modal encoding requires modal_surface to be null.")

    locator = f"{source['document_locator']}[char={start}:{end}]"
    proposition = {
        "schema_version": "1.0.0",
        "proposition_id": make_proposition_id(
            source["episode_id"], source["document_id"], source["version_id"],
            locator, exact_span,
        ),
        "episode_id": source["episode_id"],
        "requirement_family_id": None,
        "document_id": source["document_id"],
        "version_id": source["version_id"],
        "version_order": source["version_order"],
        "document_uri": source["document_uri"],
        "version_date": source.get("version_date"),
        "commit_sha": source.get("commit_sha"),
        "section": source.get("section"),
        "document_locator": locator,
        "surface_text": exact_span,
        "surface_sha256": surface_digest(exact_span),
        "modal_surface": candidate["modal_surface"],
        "modal_encoding": candidate["modal_encoding"],
        "force": candidate["force"],
        "actor": candidate["actor"],
        "action": candidate["action"],
        "object": candidate["object"],
        "scope": candidate["scope"],
        "condition": candidate["condition"],
        "polarity": candidate["polarity"],
        "exception": candidate["exception"],
        "evidence_ids": list(source["evidence_ids"]),
        "source_record_ids": list(source["source_record_ids"]),
        "annotation_status": "machine_candidate",
        "extraction_method": "llm",
        "confidence": None,
        "notes": (
            "LLM-extracted candidate. Exact quotation span verified against supplied "
            "source_text; semantic decomposition remains unadjudicated."
        ),
    }
    validate_proposition_record(proposition)
    return proposition


def run_proposition_extraction(
    input_records: Sequence[Mapping[str, Any]], *, prompt_text: str,
    output_dir: str | Path, provider: StructuredChatProvider,
    config: OpenAICompatibleConfig, system_prompt: str,
) -> dict[str, Any]:
    """Run structured extraction, preserving raw responses and task failures."""
    if not input_records:
        raise ValueError("At least one extraction input record is required.")
    if not prompt_text.strip() or not system_prompt.strip():
        raise ValueError("Prompt text and system prompt must be non-empty.")
    inputs = [dict(record) for record in input_records]
    seen_inputs: set[str] = set()
    for row in inputs:
        validate_extraction_input(row)
        if row["input_id"] in seen_inputs:
            raise ValueError(f"Duplicate input_id: {row['input_id']}")
        seen_inputs.add(row["input_id"])

    root = Path(output_dir)
    if root.exists() and any(root.iterdir()):
        raise FileExistsError(f"Refusing to overwrite non-empty LLM run directory: {root}")
    root.mkdir(parents=True, exist_ok=True)
    raw_root = root / "raw_responses"
    raw_root.mkdir(parents=True, exist_ok=True)

    prompt_hash = _sha256_text(prompt_text)
    input_hashes = {row["input_id"]: _sha256_text(_canonical_json(row)) for row in inputs}
    public_config = config.public_dict()
    run_identity = _canonical_json({
        "pipeline_version": LLM_PIPELINE_VERSION,
        "prompt_sha256": prompt_hash,
        "inputs": input_hashes,
        "provider_config": public_config,
        "system_prompt_sha256": _sha256_text(system_prompt),
    })
    run_id = "NORMTRACE-LLM-" + _sha256_text(run_identity)[:16]

    task_results: list[dict[str, Any]] = []
    propositions: list[dict[str, Any]] = []
    seen_proposition_ids: set[str] = set()
    for row in inputs:
        task_id = row["input_id"]
        raw_name = hashlib.sha256(task_id.encode("utf-8")).hexdigest()[:24] + ".json"
        raw_path = raw_root / raw_name
        user_prompt = _render_user_prompt(prompt_text, row)
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ]
        result: dict[str, Any] = {
            "task_id": task_id,
            "input_sha256": input_hashes[task_id],
            "prompt_sha256": prompt_hash,
            "provider": "openai-compatible",
            "model": config.model,
            "status": None,
            "candidate_count": 0,
            "accepted_count": 0,
            "rejected_count": 0,
            "candidate_errors": [],
            "request_id": None,
            "provider_response_received": False,
            "attempt_count": 0,
            "usage": None,
            "raw_response_path": str(Path("raw_responses") / raw_name),
            "raw_response_sha256": None,
        }
        try:
            completion = provider.complete(messages, config)
            result["provider_response_received"] = True
            _write_json(raw_path, {
                "task_id": task_id,
                "model": config.model,
                "request_messages": _redact_secret(messages, config.api_key),
                "raw_response": _redact_secret(completion.get("raw_response"), config.api_key),
                "content": _redact_secret(completion.get("content"), config.api_key),
            })
            result["request_id"] = completion.get("request_id")
            result["attempt_count"] = completion.get("attempt_count", 1)
            result["usage"] = completion.get("usage")
            result["raw_response_sha256"] = _sha256_text(
                raw_path.read_text(encoding="utf-8")
            )

            content = completion.get("content")
            if not isinstance(content, str):
                raise ValueError("Provider completion content must be a string.")
            try:
                parsed = json.loads(content)
            except json.JSONDecodeError as exc:
                result["status"] = "parse_error"
                result["error"] = f"Model content is not valid JSON: {exc}"
                task_results.append(result)
                continue
            if not isinstance(parsed, dict) or set(parsed) != {"propositions"}:
                result["status"] = "schema_error"
                result["error"] = "Model JSON must contain exactly one top-level propositions field."
                task_results.append(result)
                continue
            candidates = parsed["propositions"]
            if not isinstance(candidates, list):
                result["status"] = "schema_error"
                result["error"] = "propositions must be a list."
                task_results.append(result)
                continue

            result["candidate_count"] = len(candidates)
            for index, candidate in enumerate(candidates):
                try:
                    if not isinstance(candidate, dict) or set(candidate) != set(REQUIRED_CANDIDATE_FIELDS):
                        raise ValueError("Candidate must contain exactly the required extraction fields.")
                    proposition = _candidate_to_proposition(candidate, row)
                    if proposition["proposition_id"] in seen_proposition_ids:
                        raise ValueError("Duplicate proposition candidate within this run.")
                    seen_proposition_ids.add(proposition["proposition_id"])
                    propositions.append(proposition)
                    result["accepted_count"] += 1
                except (TypeError, ValueError) as exc:
                    result["rejected_count"] += 1
                    result["candidate_errors"].append({
                        "candidate_index": index,
                        "error": str(exc),
                    })
            if result["rejected_count"]:
                result["status"] = (
                    "partial_validation_error" if result["accepted_count"]
                    else "validation_error"
                )
            else:
                result["status"] = "ok"
        except Exception as exc:
            result["status"] = "provider_or_execution_error"
            result["error"] = _redact_secret(
                f"{type(exc).__name__}: {str(exc)[:1000]}", config.api_key
            )
            _write_json(raw_path, {
                "task_id": task_id,
                "model": config.model,
                "request_messages": _redact_secret(messages, config.api_key),
                "error": result["error"],
            })
            result["raw_response_sha256"] = _sha256_text(
                raw_path.read_text(encoding="utf-8")
            )
        task_results.append(result)

    _write_jsonl(root / "task_results.jsonl", task_results)
    _write_jsonl(root / "propositions.jsonl", propositions)
    status_counts: dict[str, int] = {}
    for result in task_results:
        status = str(result["status"])
        status_counts[status] = status_counts.get(status, 0) + 1
    manifest = {
        "run_id": run_id,
        "pipeline": "normtrace_structured_proposition_extraction",
        "pipeline_version": LLM_PIPELINE_VERSION,
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "provider": "openai-compatible",
        "model": config.model,
        "provider_configuration": public_config,
        "system_prompt_sha256": _sha256_text(system_prompt),
        "prompt_sha256": prompt_hash,
        "input_count": len(inputs),
        "input_hashes": input_hashes,
        "task_status_counts": dict(sorted(status_counts.items())),
        "candidate_count": sum(row["candidate_count"] for row in task_results),
        "accepted_proposition_count": len(propositions),
        "rejected_candidate_count": sum(row["rejected_count"] for row in task_results),
        "outputs": {
            name: _sha256_text((root / name).read_text(encoding="utf-8"))
            for name in ("task_results.jsonl", "propositions.jsonl")
        },
        "provider_responses_received": sum(
            bool(row["provider_response_received"]) for row in task_results
        ),
        "model_inference_attempted": True,
        "interpretation_note": (
            "Raw model responses are preserved. Accepted propositions have exact "
            "quotation offsets verified against source_text, but their normative "
            "dimensions and cross-version identity are not human-adjudicated. "
            "No semantic change direction or evidence entailment is inferred."
        ),
    }
    _write_json(root / "run_manifest.json", manifest)
    return manifest


def run_proposition_extraction_from_files(
    input_jsonl: str | Path, prompt_file: str | Path, output_dir: str | Path,
    *, provider: StructuredChatProvider, config: OpenAICompatibleConfig,
    system_prompt: str,
) -> dict[str, Any]:
    return run_proposition_extraction(
        read_jsonl(input_jsonl),
        prompt_text=Path(prompt_file).read_text(encoding="utf-8"),
        output_dir=output_dir,
        provider=provider,
        config=config,
        system_prompt=system_prompt,
    )
