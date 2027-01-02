"""Versioned normative-proposition records and conservative validation.

A proposition is a structured representation of a requirement in one specific
document version. It is not a discussion claim, evidence item, or model
prediction. Unknown dimensions remain null rather than being guessed.
"""
from __future__ import annotations

import hashlib
import json
import math
import re
import unicodedata
from typing import Any, Mapping, Sequence

PROPOSITION_SCHEMA_VERSION = "1.0.0"

DIMENSION_FIELDS = (
    "actor",
    "force",
    "action",
    "object",
    "scope",
    "condition",
    "polarity",
    "exception",
)

FORCE_CLASSES = {
    "obligation",
    "prohibition",
    "recommendation",
    "recommendation_against",
    "permission",
    "permission_or_option",
    "descriptive",
    "unclear",
}
MODAL_ENCODINGS = {
    "plain_text",
    "rfcxml_entity",
    "implicit",
    "none",
    "unknown",
}
POLARITIES = {"positive", "negative", "mixed", "unclear"}
ANNOTATION_STATUSES = {
    "machine_candidate",
    "human_reviewed",
    "adjudicated",
    "unresolved",
    "rejected",
}
EXTRACTION_METHODS = {"manual", "heuristic", "llm", "imported", "unknown"}

REQUIRED_FIELDS = (
    "schema_version",
    "proposition_id",
    "episode_id",
    "requirement_family_id",
    "document_id",
    "version_id",
    "version_order",
    "document_uri",
    "section",
    "document_locator",
    "surface_text",
    "surface_sha256",
    "modal_surface",
    "modal_encoding",
    "force",
    "actor",
    "action",
    "object",
    "scope",
    "condition",
    "polarity",
    "exception",
    "evidence_ids",
    "source_record_ids",
    "annotation_status",
    "extraction_method",
    "confidence",
)

_OPTIONAL_TEXT_FIELDS = (
    "requirement_family_id",
    "document_uri",
    "section",
    "surface_sha256",
    "modal_surface",
    *DIMENSION_FIELDS,
)
_OPTIONAL_METADATA_FIELDS = ("version_date", "notes")
_ALLOWED_FIELDS = set(REQUIRED_FIELDS) | {
    "commit_sha",
    *_OPTIONAL_METADATA_FIELDS,
}


def _nonempty(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def validate_proposition_record(record: Mapping[str, Any]) -> None:
    """Raise ValueError when a proposition record violates the v1 contract."""
    if not isinstance(record, Mapping):
        raise ValueError("A proposition record must be a JSON object.")

    missing = [field for field in REQUIRED_FIELDS if field not in record]
    if missing:
        raise ValueError(f"Missing required proposition fields: {', '.join(missing)}")
    unexpected = sorted(set(record) - _ALLOWED_FIELDS)
    if unexpected:
        raise ValueError(f"Unexpected proposition fields: {', '.join(unexpected)}")

    for field in ("proposition_id", "episode_id", "document_id", "version_id",
                  "document_locator", "surface_text", "extraction_method"):
        if not _nonempty(record[field]):
            raise ValueError(f"{field} must be a non-empty string.")

    if record["schema_version"] != PROPOSITION_SCHEMA_VERSION:
        raise ValueError(
            f"Unsupported proposition schema_version: {record['schema_version']!r}"
        )

    if isinstance(record["version_order"], bool) or not isinstance(record["version_order"], int):
        raise ValueError("version_order must be an integer.")
    if record["version_order"] < 0:
        raise ValueError("version_order must be non-negative.")

    for field in _OPTIONAL_TEXT_FIELDS:
        value = record[field]
        if value is not None and not isinstance(value, str):
            raise ValueError(f"{field} must be a string or null.")

    for field in _OPTIONAL_METADATA_FIELDS:
        if field in record and record[field] is not None and not isinstance(record[field], str):
            raise ValueError(f"{field} must be a string or null.")
    if "commit_sha" in record and record["commit_sha"] is not None:
        if not isinstance(record["commit_sha"], str) or not re.fullmatch(r"[0-9a-f]{40}", record["commit_sha"]):
            raise ValueError("commit_sha must be a full lowercase Git SHA or null.")

    categorical_fields = {
        "modal_encoding": MODAL_ENCODINGS,
        "force": FORCE_CLASSES,
        "polarity": POLARITIES,
        "annotation_status": ANNOTATION_STATUSES,
        "extraction_method": EXTRACTION_METHODS,
    }
    for field, allowed in categorical_fields.items():
        value = record[field]
        if not isinstance(value, str) or value not in allowed:
            raise ValueError(f"Invalid {field}: {value!r}")

    for field in ("evidence_ids", "source_record_ids"):
        values = record[field]
        if not isinstance(values, list) or any(not _nonempty(v) for v in values):
            raise ValueError(f"{field} must be a list of non-empty strings.")
        if len(values) != len(set(values)):
            raise ValueError(f"{field} must not contain duplicate identifiers.")

    confidence = record["confidence"]
    if confidence is not None:
        if isinstance(confidence, bool) or not isinstance(confidence, (int, float)):
            raise ValueError("confidence must be a number in [0, 1] or null.")
        if not math.isfinite(float(confidence)) or not 0 <= confidence <= 1:
            raise ValueError("confidence must be a finite number in [0, 1] or null.")

    if record["surface_sha256"] is not None:
        if not re.fullmatch(r"[0-9a-f]{64}", record["surface_sha256"]):
            raise ValueError("surface_sha256 must be a lowercase SHA-256 hex digest or null.")
        expected = hashlib.sha256(record["surface_text"].encode("utf-8")).hexdigest()
        if record["surface_sha256"] != expected:
            raise ValueError("surface_sha256 does not match the exact surface_text.")


def validate_proposition_records(
    records: Sequence[Mapping[str, Any]],
) -> dict[str, int]:
    """Validate a collection and return transparent coverage counts."""
    seen: set[str] = set()
    for index, record in enumerate(records):
        try:
            validate_proposition_record(record)
        except ValueError as exc:
            raise ValueError(f"Invalid proposition at index {index}: {exc}") from exc
        proposition_id = record["proposition_id"]
        if proposition_id in seen:
            raise ValueError(f"Duplicate proposition_id: {proposition_id}")
        seen.add(proposition_id)

    return {
        "proposition_count": len(records),
        "with_requirement_family_id": sum(
            bool(record["requirement_family_id"]) for record in records
        ),
        "with_evidence_ids": sum(bool(record["evidence_ids"]) for record in records),
        "human_reviewed_or_adjudicated": sum(
            record["annotation_status"] in {"human_reviewed", "adjudicated"}
            for record in records
        ),
    }


def make_proposition_id(
    episode_id: str,
    document_id: str,
    version_id: str,
    document_locator: str,
    surface_text: str,
) -> str:
    """Create a deterministic, version-specific ID; never infer cross-version identity."""
    identity = {
        "episode_id": episode_id,
        "document_id": document_id,
        "version_id": version_id,
        "document_locator": document_locator,
        "surface_text": surface_text,
    }
    encoded = json.dumps(identity, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    digest = hashlib.sha256(encoded.encode("utf-8")).hexdigest()[:20]
    return f"{episode_id}-PROP-{digest}"


def surface_digest(surface_text: str) -> str:
    """Hash exact UTF-8 surface text without normalizing or rewriting it."""
    return hashlib.sha256(surface_text.encode("utf-8")).hexdigest()


def compare_proposition_dimensions(
    before: Mapping[str, Any],
    after: Mapping[str, Any],
) -> dict[str, list[str]]:
    """Compare populated values without interpreting semantic direction.

    A field missing on either side is reported as unassessed, not as a change.
    """
    changed: list[str] = []
    unchanged: list[str] = []
    unassessed: list[str] = []
    for field in DIMENSION_FIELDS:
        left = before.get(field)
        right = after.get(field)
        if not _nonempty(left) or not _nonempty(right):
            unassessed.append(field)
            continue
        left_value = unicodedata.normalize("NFKC", left).casefold()
        right_value = unicodedata.normalize("NFKC", right).casefold()
        left_value = re.sub(r"\s+", " ", left_value).strip()
        right_value = re.sub(r"\s+", " ", right_value).strip()
        (unchanged if left_value == right_value else changed).append(field)

    return {
        "changed_dimensions": changed,
        "unchanged_dimensions": unchanged,
        "unassessed_dimensions": unassessed,
    }
