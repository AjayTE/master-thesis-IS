#!/usr/bin/env python3
"""Recompute cross-case first-pass discourse annotation agreement.

Run from the repository root:
  python normative_change_lab/scripts/analyze_discourse_annotation_agreement.py

The script preserves the original A/B submissions, treats empty secondary moves
as an explicit category, uses nominal Cohen's kappa for categorical fields and
linear-weighted Cohen's kappa for confidence, and emits both a JSON summary and
a row-level disagreement inventory. It never rewrites the input annotations.
"""
from __future__ import annotations

import argparse
import csv
import json
from collections import Counter
from pathlib import Path
from statistics import mean
from typing import Any

FIELDS = (
    "primary_move",
    "secondary_move",
    "normative_stance",
    "relation_to_change",
    "decision_signal",
    "reply_relation",
    "confidence",
)
CATEGORICAL_FIELDS = FIELDS[:-1]
CONFIDENCE_ORDER = ("low", "medium", "high")

CASE_LAYOUT = {
    "HTTP-007": {
        "batch": "HTTP-007-discourse-v1",
        "annotator_A": "adjudication_v1/annotator_A_submission_parsed_v1.jsonl",
        "annotator_B": "adjudication_v1/annotator_B_submission_parsed_v1.jsonl",
        "adjudicated": "adjudication_v1/adjudicated_discourse_annotations_v1.jsonl",
    },
    "HTTP-006": {
        "batch": "HTTP-006-discourse-v1",
        "annotator_A": "adjudication_v1/annotator_A_submission.csv",
        "annotator_B": "adjudication_v1/annotator_B_submission.csv",
        "adjudicated": "adjudication_v1/adjudicated_annotations_v1.jsonl",
    },
    "HTTP-004": {
        "batch": "HTTP-004-discourse-v1",
        "annotator_A": "adjudication_v1/annotator_A_coding_v1.csv",
        "annotator_B": "adjudication_v1/annotator_B_coding_v1.csv",
        "adjudicated": "adjudication_v1/adjudicated_annotations_v1.jsonl",
    },
    "HTTP-010": {
        "batch": "HTTP-010-discourse-v1",
        "annotator_A": "adjudication_v1/annotator_A_coding_v1.csv",
        "annotator_B": "adjudication_v1/annotator_B_coding_v1.csv",
        "adjudicated": "adjudication_v1/adjudicated_annotations_v1.jsonl",
    },
}


def norm(value: Any) -> str:
    """Map null and whitespace-only values to the shared blank category."""
    return "" if value is None else str(value).strip()


def load_records(path: Path) -> list[dict[str, Any]]:
    if path.suffix.lower() == ".jsonl":
        records = []
        with path.open("r", encoding="utf-8") as handle:
            for line_number, line in enumerate(handle, start=1):
                if not line.strip():
                    continue
                item = json.loads(line)
                if not isinstance(item, dict):
                    raise ValueError(f"{path}:{line_number}: expected a JSON object")
                records.append(item)
        return records
    if path.suffix.lower() == ".csv":
        with path.open("r", encoding="utf-8-sig", newline="") as handle:
            return [dict(row) for row in csv.DictReader(handle)]
    raise ValueError(f"Unsupported annotation file format: {path}")


def index_records(records: list[dict[str, Any]], path: Path) -> dict[str, dict[str, Any]]:
    indexed: dict[str, dict[str, Any]] = {}
    for row in records:
        annotation_id = norm(row.get("annotation_id"))
        if not annotation_id:
            raise ValueError(f"{path}: row without annotation_id")
        if annotation_id in indexed:
            raise ValueError(f"{path}: duplicate annotation_id {annotation_id}")
        indexed[annotation_id] = row
    return indexed


def pair_case(
    episode: str, episode_root: Path, layout: dict[str, str]
) -> list[dict[str, Any]]:
    batch_root = episode_root / "annotation_batches" / layout["batch"]
    paths = {
        role: batch_root / relative
        for role, relative in layout.items()
        if role != "batch"
    }
    loaded = {role: index_records(load_records(path), path) for role, path in paths.items()}
    id_sets = {role: set(rows) for role, rows in loaded.items()}
    reference_ids = id_sets["annotator_A"]
    if any(ids != reference_ids for ids in id_sets.values()):
        details = {role: sorted(ids.symmetric_difference(reference_ids)) for role, ids in id_sets.items()}
        raise ValueError(f"{episode}: annotation ID mismatch: {details}")
    return [
        {
            "episode": episode,
            "annotation_id": annotation_id,
            "annotator_A": loaded["annotator_A"][annotation_id],
            "annotator_B": loaded["annotator_B"][annotation_id],
            "adjudicated_reference": loaded["adjudicated"][annotation_id],
        }
        for annotation_id in sorted(reference_ids)
    ]


def nominal_agreement(pairs: list[dict[str, Any]], field: str) -> dict[str, Any]:
    values_a = [norm(row["annotator_A"].get(field)) for row in pairs]
    values_b = [norm(row["annotator_B"].get(field)) for row in pairs]
    n = len(pairs)
    if n == 0:
        raise ValueError(f"No paired annotations available for {field}")
    categories = sorted(set(values_a) | set(values_b))
    counts_a = Counter(values_a)
    counts_b = Counter(values_b)
    agreement_n = sum(a == b for a, b in zip(values_a, values_b))
    observed = agreement_n / n
    expected = sum((counts_a[c] / n) * (counts_b[c] / n) for c in categories)
    kappa = 1.0 if expected == 1.0 and observed == 1.0 else (
        0.0 if expected == 1.0 else (observed - expected) / (1.0 - expected)
    )
    disagreements = Counter(
        f"{a} -> {b}" for a, b in zip(values_a, values_b) if a != b
    )
    return {
        "n": n,
        "agreement_n": agreement_n,
        "raw_agreement": observed,
        "cohen_kappa": kappa,
        "kappa_method": "nominal",
        "annotator_A_prevalence": dict(sorted(
            (key, value / n) for key, value in counts_a.items()
        )),
        "annotator_B_prevalence": dict(sorted(
            (key, value / n) for key, value in counts_b.items()
        )),
        "disagreement_pairs": [
            {"pair": pair, "count": count}
            for pair, count in disagreements.most_common()
        ],
    }


def weighted_confidence_agreement(pairs: list[dict[str, Any]]) -> dict[str, Any]:
    values_a = [norm(row["annotator_A"].get("confidence")) for row in pairs]
    values_b = [norm(row["annotator_B"].get("confidence")) for row in pairs]
    unknown = sorted((set(values_a) | set(values_b)) - set(CONFIDENCE_ORDER))
    if unknown:
        raise ValueError(f"Unexpected confidence values: {unknown}")
    n = len(pairs)
    if n == 0:
        raise ValueError("No paired confidence annotations")
    counts_a, counts_b = Counter(values_a), Counter(values_b)

    def weight(left: str, right: str) -> float:
        return abs(CONFIDENCE_ORDER.index(left) - CONFIDENCE_ORDER.index(right)) / (
            len(CONFIDENCE_ORDER) - 1
        )

    agreement_n = sum(a == b for a, b in zip(values_a, values_b))
    observed = agreement_n / n
    observed_disagreement = sum(
        weight(a, b) for a, b in zip(values_a, values_b)
    ) / n
    categories = sorted(set(values_a) | set(values_b))
    expected_disagreement = sum(
        (counts_a[left] / n)
        * (counts_b[right] / n)
        * weight(left, right)
        for left in categories
        for right in categories
    )
    kappa = (
        1.0
        if expected_disagreement == 0.0 and observed_disagreement == 0.0
        else 0.0
        if expected_disagreement == 0.0
        else 1.0 - observed_disagreement / expected_disagreement
    )
    disagreements = Counter(
        f"{a} -> {b}" for a, b in zip(values_a, values_b) if a != b
    )
    return {
        "n": n,
        "agreement_n": agreement_n,
        "raw_agreement": observed,
        "cohen_kappa": kappa,
        "kappa_method": "linear_weighted_ordinal_low_medium_high",
        "annotator_A_prevalence": dict(sorted(
            (key, value / n) for key, value in counts_a.items()
        )),
        "annotator_B_prevalence": dict(sorted(
            (key, value / n) for key, value in counts_b.items()
        )),
        "disagreement_pairs": [
            {"pair": pair, "count": count}
            for pair, count in disagreements.most_common()
        ],
    }


def span_summary(pairs: list[dict[str, Any]]) -> dict[str, int]:
    counts = Counter()
    for row in pairs:
        span_a = norm(row["annotator_A"].get("target_normative_span"))
        span_b = norm(row["annotator_B"].get("target_normative_span"))
        if not span_a and not span_b:
            counts["both_blank"] += 1
        elif span_a and span_b and span_a == span_b:
            counts["both_filled_exact"] += 1
        elif span_a and span_b:
            counts["both_filled_different"] += 1
        elif span_a:
            counts["annotator_A_only"] += 1
        else:
            counts["annotator_B_only"] += 1
    counts["both_filled"] = (
        counts["both_filled_exact"] + counts["both_filled_different"]
    )
    return dict(counts)


def exact_match_counts(pairs: list[dict[str, Any]]) -> dict[str, int]:
    exact_categorical = 0
    exact_with_confidence = 0
    for row in pairs:
        matches = [
            norm(row["annotator_A"].get(field))
            == norm(row["annotator_B"].get(field))
            for field in FIELDS
        ]
        exact_categorical += all(matches[:-1])
        exact_with_confidence += all(matches)
    return {
        "six_categorical_fields": exact_categorical,
        "seven_fields_including_confidence": exact_with_confidence,
    }


def make_summary(
    case_pairs: dict[str, list[dict[str, Any]]],
    allowed_relation_values: set[str],
    source_root: Path,
) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    per_case: dict[str, Any] = {}
    all_pairs: list[dict[str, Any]] = []
    adjudicated_counts = {field: Counter() for field in FIELDS}
    adjudicated_span_count = 0
    disagreements: list[dict[str, Any]] = []

    for episode, pairs in case_pairs.items():
        all_pairs.extend(pairs)
        field_metrics = {
            field: (
                weighted_confidence_agreement(pairs)
                if field == "confidence"
                else nominal_agreement(pairs, field)
            )
            for field in FIELDS
        }
        spans = span_summary(pairs)
        exact = exact_match_counts(pairs)
        invalid_cells = 0
        invalid_units = 0
        for row in pairs:
            relation_values = [
                norm(row["annotator_A"].get("relation_to_change")),
                norm(row["annotator_B"].get("relation_to_change")),
            ]
            cell_count = sum(value not in allowed_relation_values for value in relation_values)
            invalid_cells += cell_count
            invalid_units += cell_count > 0
            reference = row["adjudicated_reference"]
            for field in FIELDS:
                adjudicated_counts[field][norm(reference.get(field)) or "<blank>"] += 1
            adjudicated_span_count += bool(
                norm(reference.get("target_normative_span"))
            )

            disagreed_fields = [
                field
                for field in FIELDS
                if norm(row["annotator_A"].get(field))
                != norm(row["annotator_B"].get(field))
            ]
            span_a = norm(row["annotator_A"].get("target_normative_span"))
            span_b = norm(row["annotator_B"].get("target_normative_span"))
            span_differs = span_a != span_b
            if disagreed_fields or span_differs:
                disagreements.append({
                    "episode": episode,
                    "annotation_id": row["annotation_id"],
                    "disagreed_fields": disagreed_fields,
                    "annotator_A": {
                        field: row["annotator_A"].get(field)
                        for field in (*FIELDS, "target_normative_span")
                    },
                    "annotator_B": {
                        field: row["annotator_B"].get(field)
                        for field in (*FIELDS, "target_normative_span")
                    },
                    "adjudicated_reference": {
                        field: row["adjudicated_reference"].get(field)
                        for field in (*FIELDS, "target_normative_span")
                    },
                })

        valid_relation_pairs = [
            row for row in pairs
            if norm(row["annotator_A"].get("relation_to_change"))
            in allowed_relation_values
            and norm(row["annotator_B"].get("relation_to_change"))
            in allowed_relation_values
        ]
        per_case[episode] = {
            "n": len(pairs),
            "fields": field_metrics,
            "exact_match_counts": exact,
            "target_span": spans,
            "invalid_relation_to_change_cells": invalid_cells,
            "invalid_relation_to_change_units": invalid_units,
            "valid_relation_to_change_pair_subset": (
                nominal_agreement(valid_relation_pairs, "relation_to_change")
                if valid_relation_pairs else None
            ),
        }

    pooled_fields = {
        field: (
            weighted_confidence_agreement(all_pairs)
            if field == "confidence"
            else nominal_agreement(all_pairs, field)
        )
        for field in FIELDS
    }
    valid_pooled = [
        row for row in all_pairs
        if norm(row["annotator_A"].get("relation_to_change"))
        in allowed_relation_values
        and norm(row["annotator_B"].get("relation_to_change"))
        in allowed_relation_values
    ]
    invalid_by_case = {
        episode: {
            "cells": values["invalid_relation_to_change_cells"],
            "units": values["invalid_relation_to_change_units"],
        }
        for episode, values in per_case.items()
    }
    macro_mean = {}
    for field in FIELDS:
        metric_name = "cohen_kappa"
        macro_mean[field] = {
            "mean_episode_raw_agreement": mean(
                per_case[episode]["fields"][field]["raw_agreement"]
                for episode in per_case
            ),
            "mean_episode_cohen_kappa": mean(
                per_case[episode]["fields"][field][metric_name]
                for episode in per_case
            ),
        }

    pooled_spans = span_summary(all_pairs)
    pooled_exact = exact_match_counts(all_pairs)
    summary = {
        "analysis_id": "DISCOURSE-ANNOTATION-CROSS-CASE-V1",
        "n_total": len(all_pairs),
        "case_order": list(case_pairs),
        "per_case": per_case,
        "pooled": {
            "fields": pooled_fields,
            "exact_match_counts": pooled_exact,
            "target_span": pooled_spans,
            "valid_relation_to_change_pair_subset": nominal_agreement(
                valid_pooled, "relation_to_change"
            ) if valid_pooled else None,
            "invalid_relation_to_change": {
                "allowed_values_from_schema": sorted(allowed_relation_values),
                "invalid_cells_total": sum(
                    item["cells"] for item in invalid_by_case.values()
                ),
                "invalid_units_total": sum(
                    item["units"] for item in invalid_by_case.values()
                ),
                "by_case": invalid_by_case,
            },
        },
        "macro_episode_mean": macro_mean,
        "adjudicated_reference_label_counts": {
            field: dict(sorted(counter.items()))
            for field, counter in adjudicated_counts.items()
        },
        "adjudicated_reference_nonempty_target_spans": adjudicated_span_count,
        "disagreement_inventory_units": len(disagreements),
        "method": {
            "join_key": "annotation_id",
            "categorical_kappa": "Cohen nominal kappa",
            "confidence_kappa": "linear-weighted Cohen kappa; low < medium < high",
            "secondary_move": "blank values retained as an explicit shared category",
            "invalid_relation_to_change": (
                "raw submitted values retained in the primary statistic; "
                "schema-valid paired subset reported separately"
            ),
            "target_spans": (
                "compared separately after trimming leading/trailing whitespace; "
                "not part of the seven-field exact-match statistic"
            ),
            "adjudication": (
                "researcher-led, AI-assisted reference layer; not an independent "
                "third annotator and not described as an independent gold standard"
            ),
        },
        "inputs": {
            episode: {
                role: str(
                    Path(episode) / "annotation_batches" / layout["batch"] / relative
                )
                for role, relative in layout.items()
                if role != "batch"
            }
            for episode, layout in CASE_LAYOUT.items()
        },
        "limitations": [
            "The four cases are purposive and come from one IETF working group.",
            "Pooled results are descriptive and must be accompanied by case-specific results.",
            "The cases differ in size and discourse structure; pooled kappa can mask heterogeneity.",
            "Adjudicated references were researcher-approved with AI assistance, not produced by an independent third annotator.",
            "The annotation set is not a random sample and does not establish population-level reliability.",
        ],
    }
    disagreements.sort(key=lambda row: (row["episode"], row["annotation_id"]))
    return summary, disagreements


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--episodes-root",
        type=Path,
        default=Path("normative_change_lab/corpus/episodes"),
    )
    parser.add_argument(
        "--schema",
        type=Path,
        default=Path("normative_change_lab/schemas/discourse_move_annotation.schema.json"),
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(
            "normative_change_lab/corpus/experiments/"
            "discourse_annotation_cross_case_v1/summary.json"
        ),
    )
    parser.add_argument(
        "--disagreements-output",
        type=Path,
        default=Path(
            "normative_change_lab/corpus/experiments/"
            "discourse_annotation_cross_case_v1/disagreement_inventory_v1.jsonl"
        ),
    )
    args = parser.parse_args()

    schema = json.loads(args.schema.read_text(encoding="utf-8"))
    allowed_relation_values = set(
        schema["properties"]["relation_to_change"]["enum"]
    )
    case_pairs = {
        episode: pair_case(
            episode,
            args.episodes_root / episode,
            layout,
        )
        for episode, layout in CASE_LAYOUT.items()
    }
    summary, disagreements = make_summary(
        case_pairs, allowed_relation_values, args.episodes_root
    )

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(summary, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    args.disagreements_output.parent.mkdir(parents=True, exist_ok=True)
    with args.disagreements_output.open("w", encoding="utf-8") as handle:
        for record in disagreements:
            handle.write(json.dumps(record, ensure_ascii=False) + "\n")

    print(
        f"Analysed {summary['n_total']} paired contributions across "
        f"{len(case_pairs)} cases; exact seven-field matches: "
        f"{summary['pooled']['exact_match_counts']['seven_fields_including_confidence']}; "
        f"disagreement inventory: {len(disagreements)} rows."
    )


if __name__ == "__main__":
    main()
