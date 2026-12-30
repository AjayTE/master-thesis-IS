"""Build the common, source-versioned input fixture for extraction experiments."""
from __future__ import annotations

import hashlib
import json
from collections import Counter
from typing import Any, Mapping, Sequence

from .propositions import surface_digest, validate_proposition_records

INPUT_DATASET_VERSION = "1.0.0"


def canonical_json(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def render_jsonl(rows: Sequence[Mapping[str, Any]]) -> str:
    return "".join(canonical_json(dict(row)) + "\\n" for row in rows)


def sha256_text(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def build_versioned_extraction_inputs(
    propositions: Sequence[Mapping[str, Any]],
    inventories: Mapping[str, Mapping[str, Any]],
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """Build model-safe input rows and a separate lineage map.

    The input rows deliberately omit seed proposition IDs and all seed labels.
    The separate lineage map is for researcher-side audit only and must not be
    supplied to either extraction system.
    """
    validate_proposition_records(propositions)
    ordered = sorted(
        propositions,
        key=lambda row: (
            row["episode_id"],
            row["version_order"],
            row["document_locator"],
            row["proposition_id"],
        ),
    )
    ordinals: Counter[str] = Counter()
    rows: list[dict[str, Any]] = []
    lineage: list[dict[str, Any]] = []

    for proposition in ordered:
        episode_id = proposition["episode_id"]
        inventory = inventories.get(episode_id)
        if not isinstance(inventory, Mapping):
            raise ValueError(f"No commit inventory supplied for {episode_id}.")
        if inventory.get("episode_id") != episode_id:
            raise ValueError(f"Inventory episode mismatch for {episode_id}.")
        if inventory.get("target_file") != proposition["document_id"]:
            raise ValueError(f"Inventory target-file mismatch for {proposition['proposition_id']}.")

        source_ids = proposition["source_record_ids"]
        if len(source_ids) != 1:
            raise ValueError(
                f"{proposition['proposition_id']} must resolve to exactly one patch source record."
            )
        source_record_id = source_ids[0]
        commits = inventory.get("commits")
        if not isinstance(commits, list):
            raise ValueError(f"Inventory for {episode_id} has no commits list.")
        matched = [
            commit for commit in commits
            if f"{episode_id}-GIT-{str(commit.get('full_hash', ''))[:12]}" == source_record_id
        ]
        if len(matched) != 1:
            raise ValueError(
                f"Source record {source_record_id} resolves to {len(matched)} inventory commits."
            )
        commit = matched[0]
        commit_sha = commit.get("full_hash")
        parents = commit.get("parents") or []
        on_commit_tree = commit_sha == proposition["version_id"]
        on_parent_side = proposition["version_id"] in parents
        if on_commit_tree == on_parent_side:
            raise ValueError(
                f"Version/patch relation is ambiguous or unresolved for {proposition['proposition_id']}."
            )
        if proposition["commit_sha"] != proposition["version_id"]:
            raise ValueError(f"commit_sha/version_id mismatch for {proposition['proposition_id']}.")

        exact_text = proposition["surface_text"]
        expected_digest = surface_digest(exact_text)
        if proposition.get("surface_sha256") != expected_digest:
            raise ValueError(f"Exact source-text digest mismatch for {proposition['proposition_id']}.")
        expected_uri = (
            "https://github.com/httpwg/http-core/blob/"
            f"{proposition['version_id']}/{proposition['document_id']}"
        )
        if proposition.get("document_uri") != expected_uri:
            raise ValueError(f"Non-canonical source blob URL for {proposition['proposition_id']}.")

        ordinals[episode_id] += 1
        input_id = f"{episode_id}-INPUT-{ordinals[episode_id]:03d}"
        relation = "commit_tree" if on_commit_tree else "parent_side_of_patch"
        row = {
            "input_id": input_id,
            "episode_id": episode_id,
            "document_id": proposition["document_id"],
            "version_id": proposition["version_id"],
            "version_order": proposition["version_order"],
            "document_uri": proposition["document_uri"],
            "document_locator": proposition["document_locator"],
            "source_text": exact_text,
            "source_text_sha256": expected_digest,
            "source_record_ids": list(source_ids),
            "evidence_ids": list(proposition["evidence_ids"]),
            "commit_sha": proposition["commit_sha"],
            "version_date": proposition["version_date"],
            "section": proposition["section"],
            "source_version_relation": relation,
            "source_patch_commit_sha": commit_sha,
        }
        rows.append(row)
        lineage.append({
            "input_id": input_id,
            "source_proposition_id": proposition["proposition_id"],
            "version_id": proposition["version_id"],
            "source_record_id": source_record_id,
            "source_version_relation": relation,
            "source_patch_commit_sha": commit_sha,
            "source_text_sha256": expected_digest,
        })

    if len({row["input_id"] for row in rows}) != len(rows):
        raise ValueError("Generated duplicate input IDs.")
    return rows, lineage


def build_dataset_manifest(
    rows: Sequence[Mapping[str, Any]],
    lineage: Sequence[Mapping[str, Any]],
    *,
    proposition_path: str,
    proposition_file_sha256: str,
    inventory_file_sha256: Mapping[str, str],
) -> dict[str, Any]:
    """Create a deterministic manifest; no generation timestamp is included."""
    jsonl = render_jsonl(rows)
    episode_counts = dict(sorted(Counter(row["episode_id"] for row in rows).items()))
    relations = Counter(row["source_version_relation"] for row in rows)
    versions = {
        (row["episode_id"], row["document_id"], row["version_id"])
        for row in rows
    }
    return {
        "schema_version": INPUT_DATASET_VERSION,
        "dataset_id": "normtrace-versioned-extraction-pilot-v1",
        "dataset_status": "development_fixture_not_benchmark",
        "input_record_count": len(rows),
        "episode_counts": episode_counts,
        "distinct_document_version_count": len(versions),
        "source_version_relation_counts": {
            "commit_tree": relations.get("commit_tree", 0),
            "parent_side_of_patch": relations.get("parent_side_of_patch", 0),
        },
        "negative_control_count": 0,
        "human_reference_labels_in_input_rows": False,
        "source_proposition_records": {
            "path": proposition_path,
            "sha256": proposition_file_sha256,
        },
        "source_inventory_records": dict(sorted(inventory_file_sha256.items())),
        "input_jsonl_sha256": sha256_text(jsonl),
        "input_rows": list(lineage),
        "interpretation_note": (
            "All seven inputs are sourced from a prior machine-candidate seed set. "
            "They are intentionally positive-enriched development fixtures, not a "
            "representative sample, not negative controls, and not human gold labels. "
            "Model and rule-based systems receive the same source_text and core document "
            "metadata; source IDs and evidence IDs are retained for audit."
        ),
    }
