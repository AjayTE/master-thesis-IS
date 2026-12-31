#!/usr/bin/env python3
"""Evaluate passage-level rule-candidate presence against proposed pilot labels."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            row = json.loads(line)
        except json.JSONDecodeError as exc:
            raise ValueError(f"{path}:{line_number}: invalid JSON: {exc}") from exc
        if not isinstance(row, dict):
            raise ValueError(f"{path}:{line_number}: expected an object")
        rows.append(row)
    return rows


def score(labels: dict[str, str], predicted: set[str], excluded: set[str] | None = None) -> dict[str, Any]:
    excluded = excluded or set()
    tp = fp = fn = tn = 0
    fp_ids: list[str] = []
    fn_ids: list[str] = []
    for input_id, label in labels.items():
        if input_id in excluded:
            continue
        found = input_id in predicted
        if label == "yes" and found:
            tp += 1
        elif label == "yes":
            fn += 1
            fn_ids.append(input_id)
        elif label == "no" and found:
            fp += 1
            fp_ids.append(input_id)
        elif label == "no":
            tn += 1
        else:
            raise ValueError(f"Unsupported label {label!r} for {input_id}")

    def ratio(numerator: int, denominator: int) -> float | None:
        return numerator / denominator if denominator else None

    precision = ratio(tp, tp + fp)
    recall = ratio(tp, tp + fn)
    specificity = ratio(tn, tn + fp)
    f1 = (2 * precision * recall / (precision + recall)) if precision is not None and recall is not None and precision + recall else None
    return {
        "n": tp + fp + fn + tn,
        "tp": tp, "fp": fp, "fn": fn, "tn": tn,
        "precision": precision, "recall": recall, "f1": f1,
        "accuracy": ratio(tp + tn, tp + fp + fn + tn),
        "specificity": specificity,
        "balanced_accuracy": ((specificity + recall) / 2) if specificity is not None and recall is not None else None,
        "false_positive_input_ids": fp_ids,
        "false_negative_input_ids": fn_ids,
    }


def evaluate(
    task_results: list[dict[str, Any]],
    propositions: list[dict[str, Any]],
    adjudication_candidates: list[dict[str, Any]],
) -> dict[str, Any]:
    labels = {row["input_id"]: row["proposed_adjudicated_label"] for row in adjudication_candidates}
    if len(labels) != len(adjudication_candidates):
        raise ValueError("Duplicate input_id in adjudication candidates")
    full_predicted = {row["input_id"] for row in task_results if int(row["candidate_count"]) > 0}
    explicit_predicted = {row["input_id"] for row in propositions if row.get("modal_encoding") == "rfcxml_entity"}
    contextual = {
        row["input_id"] for row in adjudication_candidates
        if row.get("context_dependency") is not None
    }
    registry = {
        row["input_id"] for row in adjudication_candidates
        if row.get("annotation_id") == "NTA-F3A4A81621"
    }
    return {
        "evaluation_unit": "passage_presence",
        "full_baseline": score(labels, full_predicted),
        "explicit_bcp14_only_ablation": score(labels, explicit_predicted),
        "sensitivity_excluding_contextual": score(labels, full_predicted, contextual),
        "sensitivity_excluding_contextual_and_registry": score(labels, full_predicted, contextual | registry),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--task-results", type=Path, required=True)
    parser.add_argument("--propositions", type=Path, required=True)
    parser.add_argument("--adjudication-candidates", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = evaluate(
        read_jsonl(args.task_results),
        read_jsonl(args.propositions),
        read_jsonl(args.adjudication_candidates),
    )
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
