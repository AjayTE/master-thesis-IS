"""Loss-preserving adapter for the repository's flattened GitHub collection.

The adapter creates source records, not evidence judgements. It must not infer
that a collected source supports a claim, establishes consensus, or is relevant
to a normative change. The original JSONL remains the immutable collection.
"""
from __future__ import annotations

import hashlib
import json
from collections import Counter
from pathlib import Path
from typing import Any, Iterable

SCHEMA_VERSION = "1.0.0"

SOURCE_TYPE_MAP = {
    "issue": "issue",
    "issue_comment": "discussion_comment",
    "issue_timeline_event": "process_event",
    "pull_request": "pull_request",
    "pr_comment": "discussion_comment",
    "pr_review": "review",
    "pr_review_comment": "review_comment",
    "pr_commit": "commit",
}


def _canonical_json(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def _stable_source_record_id(episode_id: str, record_type: str, record_id: Any, record: dict[str, Any]) -> str:
    """Return a deterministic identifier without relying on collection order."""
    identity = str(record_id) if record_id is not None else hashlib.sha256(
        _canonical_json(record).encode("utf-8")
    ).hexdigest()
    key = f"{episode_id}|{record_type}|{identity}"
    digest = hashlib.sha256(key.encode("utf-8")).hexdigest()[:20]
    return f"{episode_id}-SRC-{digest}"


def _text_for_record(record: dict[str, Any]) -> str:
    """Create a convenience text field while retaining title/body separately."""
    parts: list[str] = []
    title = record.get("title")
    body = record.get("body")
    event = record.get("event")
    subject = record.get("subject")
    for value in (title, subject, body, event):
        if isinstance(value, str) and value.strip():
            parts.append(value.strip())
    return "\n\n".join(parts)


def normalize_github_record(
    record: dict[str, Any],
    *,
    episode_id: str,
    repository: str = "httpwg/http-core",
    collection_id: str | None = None,
) -> dict[str, Any]:
    """Normalize one flattened collector record without discarding its payload.

    record_author identifies who authored the GitHub record. event_actor
    captures the actor attached to a timeline event. Neither field is an
    annotation of the person whose position is represented in the text.
    """
    if not isinstance(record, dict):
        raise TypeError("GitHub source record must be a JSON object")
    if not episode_id or not isinstance(episode_id, str):
        raise ValueError("episode_id must be a non-empty string")

    record_type = record.get("record_type")
    if record_type not in SOURCE_TYPE_MAP:
        raise ValueError(f"Unsupported GitHub record_type: {record_type!r}")

    raw_event = record.get("raw_event")
    if not isinstance(raw_event, dict):
        raw_event = {}
    actor = raw_event.get("actor") or raw_event.get("user")
    if not isinstance(actor, dict):
        actor = {}

    record_id = record.get("record_id")
    source_record = {
        "schema_version": SCHEMA_VERSION,
        "source_record_id": _stable_source_record_id(episode_id, record_type, record_id, record),
        "episode_id": episode_id,
        "repository": repository,
        "collection_id": collection_id,
        "source_type": SOURCE_TYPE_MAP[record_type],
        "record_type": record_type,
        "record_id": str(record_id) if record_id is not None else None,
        "thread_key": record.get("source"),
        "canonical_url": record.get("html_url") or raw_event.get("html_url"),
        "created_at": record.get("created_at"),
        "updated_at": record.get("updated_at"),
        "merged_at": record.get("merged_at"),
        "record_author": record.get("author"),
        "event_actor": actor.get("login"),
        "title": record.get("title"),
        "subject": record.get("subject"),
        "body": record.get("body"),
        "text": _text_for_record(record),
        "state": record.get("state"),
        "event": record.get("event"),
        "commit_id": record.get("commit_id"),
        "path": record.get("path"),
        "in_reply_to_id": record.get("in_reply_to_id"),
        "source_record_sha256": hashlib.sha256(
            _canonical_json(record).encode("utf-8")
        ).hexdigest(),
        "review_status": "collected_unreviewed",
        # Keep the original flattened record, including nested API event data.
        "raw_record": record,
    }
    return source_record


def normalize_github_records(
    records: Iterable[dict[str, Any]],
    *,
    episode_id: str,
    repository: str = "httpwg/http-core",
    collection_id: str | None = None,
) -> list[dict[str, Any]]:
    """Normalize a collection and reject duplicate stable source identifiers."""
    output: list[dict[str, Any]] = []
    seen: set[str] = set()
    for record in records:
        normalized = normalize_github_record(
            record,
            episode_id=episode_id,
            repository=repository,
            collection_id=collection_id,
        )
        source_record_id = normalized["source_record_id"]
        if source_record_id in seen:
            raise ValueError(f"Duplicate GitHub source record: {source_record_id}")
        seen.add(source_record_id)
        output.append(normalized)
    return output


def ingest_github_jsonl(
    input_path: str | Path,
    output_path: str | Path,
    *,
    episode_id: str,
    repository: str = "httpwg/http-core",
    collection_id: str | None = None,
    manifest_path: str | Path | None = None,
) -> dict[str, Any]:
    """Convert collector JSONL into a normalized source-record JSONL plus manifest."""
    source_path = Path(input_path)
    output_file = Path(output_path)
    raw_bytes = source_path.read_bytes()
    try:
        decoded = raw_bytes.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise ValueError(f"Input is not valid UTF-8: {source_path}") from exc

    records: list[dict[str, Any]] = []
    for line_number, line in enumerate(decoded.splitlines(), start=1):
        if not line.strip():
            continue
        try:
            item = json.loads(line)
        except json.JSONDecodeError as exc:
            raise ValueError(f"Invalid JSON at {source_path}:{line_number}: {exc}") from exc
        if not isinstance(item, dict):
            raise ValueError(f"Expected a JSON object at {source_path}:{line_number}")
        records.append(item)

    normalized = normalize_github_records(
        records,
        episode_id=episode_id,
        repository=repository,
        collection_id=collection_id,
    )
    output_file.parent.mkdir(parents=True, exist_ok=True)
    with output_file.open("w", encoding="utf-8", newline="\n") as handle:
        for item in normalized:
            handle.write(_canonical_json(item) + "\n")

    counts = dict(sorted(Counter(item["record_type"] for item in normalized).items()))
    output_bytes = output_file.read_bytes()
    manifest = {
        "ingest_schema_version": SCHEMA_VERSION,
        "episode_id": episode_id,
        "repository": repository,
        "collection_id": collection_id,
        "input_path": str(source_path),
        "input_sha256": hashlib.sha256(raw_bytes).hexdigest(),
        "output_path": str(output_file),
        "output_sha256": hashlib.sha256(output_bytes).hexdigest(),
        "record_count": len(normalized),
        "record_type_counts": counts,
        "source_status": "collected_unreviewed",
        "interpretation_note": (
            "This output normalizes source records only. It does not create "
            "claim-support links, stance labels, consensus judgements, or "
            "normative-change classifications."
        ),
    }
    if manifest_path is not None:
        manifest_file = Path(manifest_path)
        manifest_file.parent.mkdir(parents=True, exist_ok=True)
        manifest_file.write_text(
            json.dumps(manifest, indent=2, ensure_ascii=False, sort_keys=True) + "\n",
            encoding="utf-8",
        )
    return manifest
