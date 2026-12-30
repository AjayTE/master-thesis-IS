"""Candidate alignment of normative propositions across adjacent versions.

The output is deliberately a review queue, not a semantic change classifier.
Similarity is lexical and uncalibrated. Many-to-many candidates are preserved;
split/merge, semantic equivalence, and change direction require adjudication.
"""
from __future__ import annotations

import hashlib
import json
import re
from collections import Counter, defaultdict
from difflib import SequenceMatcher
from typing import Any, Mapping, Sequence

from .propositions import (
    compare_proposition_dimensions,
    validate_proposition_records,
)


def _tokens(text: str) -> list[str]:
    return re.findall(r"[a-z0-9]+", text.casefold())


def _similarity(left: str, right: str) -> tuple[float, float]:
    left_tokens = _tokens(left)
    right_tokens = _tokens(right)
    if not left_tokens or not right_tokens:
        return 0.0, 0.0
    left_text = " ".join(left_tokens)
    right_text = " ".join(right_tokens)
    sequence_ratio = SequenceMatcher(None, left_text, right_text).ratio()
    left_set = set(left_tokens)
    right_set = set(right_tokens)
    token_jaccard = len(left_set & right_set) / len(left_set | right_set)
    return round(sequence_ratio, 6), round(token_jaccard, 6)


def _alignment_id(
    before_id: str,
    after_id: str,
) -> str:
    raw = f"{before_id}\n{after_id}".encode("utf-8")
    return "ALIGN-" + hashlib.sha256(raw).hexdigest()[:20]


def propose_adjacent_alignments(
    propositions: Sequence[Mapping[str, Any]],
    *,
    min_sequence_similarity: float = 0.25,
    top_k_per_before: int = 5,
) -> list[dict[str, Any]]:
    """Propose version-adjacent before/after links for human review.

    The function compares propositions only within the same episode and
    document, and only across adjacent supplied version_order values. It does
    not assign a semantic-change label or direction.
    """
    if (
        isinstance(min_sequence_similarity, bool)
        or not isinstance(min_sequence_similarity, (int, float))
        or not 0 <= min_sequence_similarity <= 1
    ):
        raise ValueError("min_sequence_similarity must be a number in [0, 1].")
    if isinstance(top_k_per_before, bool) or not isinstance(top_k_per_before, int) or top_k_per_before < 1:
        raise ValueError("top_k_per_before must be an integer >= 1.")

    validate_proposition_records(propositions)

    groups: dict[tuple[str, str], dict[str, list[Mapping[str, Any]]]] = defaultdict(
        lambda: defaultdict(list)
    )
    version_orders: dict[tuple[str, str], dict[str, int]] = defaultdict(dict)

    for record in propositions:
        group_key = (record["episode_id"], record["document_id"])
        version_id = record["version_id"]
        groups[group_key][version_id].append(record)
        prior_order = version_orders[group_key].get(version_id)
        if prior_order is not None and prior_order != record["version_order"]:
            raise ValueError(
                f"Inconsistent version_order for {record['document_id']} / {version_id}."
            )
        version_orders[group_key][version_id] = record["version_order"]

    results: list[dict[str, Any]] = []
    for (episode_id, document_id), versions in sorted(groups.items()):
        ordered_versions = sorted(
            ((order, version_id) for version_id, order in version_orders[(episode_id, document_id)].items()),
            key=lambda item: (item[0], item[1]),
        )
        seen_orders: set[int] = set()
        for order, _ in ordered_versions:
            if order in seen_orders:
                raise ValueError(
                    f"Duplicate version_order {order} for {episode_id} / {document_id}."
                )
            seen_orders.add(order)

        for (_, before_version), (_, after_version) in zip(
            ordered_versions, ordered_versions[1:]
        ):
            before_rows = sorted(
                versions[before_version], key=lambda row: row["proposition_id"]
            )
            after_rows = sorted(
                versions[after_version], key=lambda row: row["proposition_id"]
            )
            for before in before_rows:
                candidates: list[tuple[float, float, Mapping[str, Any]]] = []
                for after in after_rows:
                    seq_score, jaccard = _similarity(
                        before["surface_text"], after["surface_text"]
                    )
                    if seq_score >= min_sequence_similarity:
                        candidates.append((seq_score, jaccard, after))
                candidates.sort(
                    key=lambda item: (-item[0], -item[1], item[2]["proposition_id"])
                )
                for seq_score, jaccard, after in candidates[:top_k_per_before]:
                    results.append({
                        "schema_version": "1.0.0",
                        "alignment_id": _alignment_id(
                            before["proposition_id"], after["proposition_id"]
                        ),
                        "episode_id": episode_id,
                        "document_id": document_id,
                        "before_version_id": before_version,
                        "after_version_id": after_version,
                        "before_version_order": before["version_order"],
                        "after_version_order": after["version_order"],
                        "before_proposition_id": before["proposition_id"],
                        "after_proposition_id": after["proposition_id"],
                        "sequence_similarity": seq_score,
                        "token_jaccard": jaccard,
                        "same_section": (
                            bool(before.get("section"))
                            and before.get("section") == after.get("section")
                        ),
                        "requirement_family_id_match": (
                            bool(before.get("requirement_family_id"))
                            and before.get("requirement_family_id")
                            == after.get("requirement_family_id")
                        ),
                        "dimension_comparison": compare_proposition_dimensions(
                            before, after
                        ),
                        "alignment_status": "machine_suggested",
                        "semantic_change_status": "unadjudicated",
                        "direction": "unresolved",
                        "method": "lexical_sequence_ratio_and_token_jaccard_v1",
                        "interpretation_note": (
                            "Uncalibrated lexical candidate score, not a probability or "
                            "semantic-equivalence judgement. Candidate links are not "
                            "exclusive; many-to-many links may indicate alternatives, "
                            "splits, merges, or false positives. Human review is required."
                        ),
                    })

    before_counts = Counter(row["before_proposition_id"] for row in results)
    after_counts = Counter(row["after_proposition_id"] for row in results)
    for row in results:
        row["candidate_count_for_before"] = before_counts[row["before_proposition_id"]]
        row["candidate_count_for_after"] = after_counts[row["after_proposition_id"]]

    return sorted(
        results,
        key=lambda row: (
            row["episode_id"],
            row["document_id"],
            row["before_version_order"],
            row["before_proposition_id"],
            -row["sequence_similarity"],
            row["after_proposition_id"],
        ),
    )


def summarise_alignments(rows: Sequence[Mapping[str, Any]]) -> dict[str, Any]:
    """Return descriptive counts without treating candidates as gold alignments."""
    return {
        "candidate_alignment_count": len(rows),
        "unique_before_propositions": len({
            row["before_proposition_id"] for row in rows
        }),
        "unique_after_propositions": len({
            row["after_proposition_id"] for row in rows
        }),
        "many_candidate_before_propositions": sum(
            count > 1 for count in Counter(
                row["before_proposition_id"] for row in rows
            ).values()
        ),
        "many_candidate_after_propositions": sum(
            count > 1 for count in Counter(
                row["after_proposition_id"] for row in rows
            ).values()
        ),
        "mean_sequence_similarity": (
            round(sum(row["sequence_similarity"] for row in rows) / len(rows), 6)
            if rows else None
        ),
        "semantic_change_labels_assigned": 0,
    }
