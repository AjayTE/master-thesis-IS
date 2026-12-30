"""Deterministic proposition candidates from lexical and RFCXML cues.

The baseline identifies candidate sentences; it does not infer a full semantic
decomposition. Lowercase BCP 14 forms and the auxiliary "can" remain unclear.
"""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path
from typing import Any, Mapping, Sequence

from .llm import validate_extraction_input
from .normative import extract_mentions, sentence_spans
from .propositions import make_proposition_id, surface_digest, validate_proposition_record

RULE_BASELINE_VERSION = "0.1.0"
_CAN_PATTERN = re.compile(r"(?<![A-Za-z])can(?![A-Za-z])", re.IGNORECASE)


def _canonical_json(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def _sha256_text(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def _rule_cues(
    source_text: str,
    *,
    include_lowercase_candidates: bool,
    include_prose_can: bool,
) -> list[dict[str, Any]]:
    cues = [mention.to_dict() for mention in extract_mentions(
        source_text, include_lowercase_candidates=include_lowercase_candidates
    )]
    if include_prose_can:
        for match in _CAN_PATTERN.finditer(source_text):
            cues.append({
                "text": match.group(0),
                "start": match.start(),
                "end": match.end(),
                "surface": match.group(0),
                "normalized_force": "unclear",
                "case_status": "prose_modal_candidate",
                "is_bcp14_surface": False,
            })
    cues.sort(key=lambda item: (item["start"], item["end"], item["case_status"]))
    return cues


def extract_rule_based_propositions(
    input_records: Sequence[Mapping[str, Any]],
    *,
    include_lowercase_candidates: bool = True,
    include_prose_can: bool = True,
) -> list[dict[str, Any]]:
    """Return exact-span, version-specific proposition candidates.

    One candidate is emitted per cue in a candidate sentence. All semantic
    dimensions other than force are deliberately left unknown.
    """
    if not input_records:
        raise ValueError("At least one extraction input record is required.")
    seen_inputs: set[str] = set()
    output: list[dict[str, Any]] = []

    for source in input_records:
        validate_extraction_input(source)
        input_id = source["input_id"]
        if input_id in seen_inputs:
            raise ValueError(f"Duplicate input_id: {input_id}")
        seen_inputs.add(input_id)
        source_text = source["source_text"]
        declared_digest = source.get("source_text_sha256")
        if declared_digest is not None and declared_digest != surface_digest(source_text):
            raise ValueError(f"source_text_sha256 mismatch for {input_id}.")

        cues = _rule_cues(
            source_text,
            include_lowercase_candidates=include_lowercase_candidates,
            include_prose_can=include_prose_can,
        )
        for start, end, sentence in sentence_spans(source_text):
            local_cues = [
                cue for cue in cues
                if start <= cue["start"] and cue["end"] <= end
            ]
            for cue in local_cues:
                if source_text[start:end] != sentence:
                    raise ValueError(f"Sentence offsets do not reproduce the source span for {input_id}.")
                if source_text[cue["start"]:cue["end"]] != cue["surface"]:
                    raise ValueError(f"Modal cue offsets do not reproduce the source span for {input_id}.")
                modal_surface = cue["surface"]
                modal_encoding = (
                    "rfcxml_entity" if cue["case_status"] == "xml_entity" else "plain_text"
                )
                force = cue["normalized_force"] if cue["is_bcp14_surface"] else "unclear"
                locator = (
                    f"{source['document_locator']}[char={start}:{end};"
                    f"cue={cue['start']}:{cue['end']}]"
                )
                proposition = {
                    "schema_version": "1.0.0",
                    "proposition_id": make_proposition_id(
                        source["episode_id"], source["document_id"], source["version_id"],
                        locator, sentence,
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
                    "surface_text": sentence,
                    "surface_sha256": surface_digest(sentence),
                    "modal_surface": modal_surface,
                    "modal_encoding": modal_encoding,
                    "force": force,
                    "actor": None,
                    "action": None,
                    "object": None,
                    "scope": None,
                    "condition": None,
                    "polarity": "unclear",
                    "exception": None,
                    "evidence_ids": list(source["evidence_ids"]),
                    "source_record_ids": list(source["source_record_ids"]),
                    "annotation_status": "machine_candidate",
                    "extraction_method": "heuristic",
                    "confidence": None,
                    "notes": (
                        f"Rule-baseline candidate from cue {modal_surface!r} "
                        f"({cue['case_status']}); exact sentence span verified. "
                        "Force is unclear unless the cue is an uppercase BCP 14 surface "
                        "or RFCXML entity. Actor/action/object/scope/condition are not inferred."
                    ),
                }
                validate_proposition_record(proposition)
                output.append(proposition)

    output.sort(key=lambda row: (
        row["episode_id"], row["version_order"], row["document_locator"], row["proposition_id"]
    ))
    return output


def _write_jsonl(path: Path, rows: Sequence[Mapping[str, Any]]) -> None:
    with path.open("w", encoding="utf-8", newline="\n") as handle:
        for row in rows:
            handle.write(_canonical_json(dict(row)) + "\n")


def run_rule_based_extraction(
    input_records: Sequence[Mapping[str, Any]],
    output_dir: str | Path,
    *,
    include_lowercase_candidates: bool = True,
    include_prose_can: bool = True,
) -> dict[str, Any]:
    """Write a reproducible offline run with the same proposition schema as LLM output."""
    if not input_records:
        raise ValueError("At least one extraction input record is required.")
    inputs = [dict(row) for row in input_records]
    for row in inputs:
        validate_extraction_input(row)
    input_payload = "".join(_canonical_json(row) + "\n" for row in inputs)
    input_sha256 = _sha256_text(input_payload)
    configuration = {
        "include_lowercase_candidates": include_lowercase_candidates,
        "include_prose_can": include_prose_can,
        "candidate_unit": "sentence",
        "rule_baseline_version": RULE_BASELINE_VERSION,
    }
    run_id = _sha256_text(_canonical_json({
        "input_sha256": input_sha256,
        "configuration": configuration,
    }))[:20]
    propositions = extract_rule_based_propositions(
        inputs,
        include_lowercase_candidates=include_lowercase_candidates,
        include_prose_can=include_prose_can,
    )
    by_input = {row["input_id"]: [] for row in inputs}
    for proposition in propositions:
        input_id = proposition["document_locator"].split("[char=", 1)[0]
        # Map by source lineage rather than attempting to parse the locator.
        matching = [
            source for source in inputs
            if source["episode_id"] == proposition["episode_id"]
            and source["version_id"] == proposition["version_id"]
            and source["document_id"] == proposition["document_id"]
            and proposition["document_locator"].startswith(source["document_locator"] + "[char=")
        ]
        if len(matching) != 1:
            raise ValueError(f"Cannot map candidate back to a unique input record: {proposition['proposition_id']}")
        by_input[matching[0]["input_id"]].append(proposition["proposition_id"])

    task_results = []
    for source in inputs:
        candidate_ids = by_input[source["input_id"]]
        task_results.append({
            "input_id": source["input_id"],
            "status": "candidates_found" if candidate_ids else "no_candidates",
            "candidate_count": len(candidate_ids),
            "candidate_proposition_ids": candidate_ids,
        })

    root = Path(output_dir)
    if root.exists() and any(root.iterdir()):
        raise FileExistsError(f"Refusing to overwrite non-empty rule-based run directory: {root}")
    root.mkdir(parents=True, exist_ok=True)
    propositions_path = root / "propositions.jsonl"
    task_results_path = root / "task_results.jsonl"
    _write_jsonl(propositions_path, propositions)
    _write_jsonl(task_results_path, task_results)
    propositions_sha = hashlib.sha256(propositions_path.read_bytes()).hexdigest()
    task_results_sha = hashlib.sha256(task_results_path.read_bytes()).hexdigest()
    manifest = {
        "run_id": run_id,
        "pipeline_version": RULE_BASELINE_VERSION,
        "method": "rule_based_candidate_extraction",
        "input_record_count": len(inputs),
        "candidate_proposition_count": len(propositions),
        "candidate_input_count": sum(bool(ids) for ids in by_input.values()),
        "configuration": configuration,
        "input_jsonl_sha256": input_sha256,
        "propositions_sha256": propositions_sha,
        "task_results_sha256": task_results_sha,
        "output_files": ["propositions.jsonl", "task_results.jsonl"],
        "interpretation_note": (
            "Deterministic candidate generator only. It does not infer actor, action, object, "
            "scope, conditions or semantic change. Lowercase BCP 14 forms and the prose auxiliary "
            "'can' are flagged as candidates with force='unclear'. No gold-label or performance claim."
        ),
    }
    (root / "run_manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    return manifest
