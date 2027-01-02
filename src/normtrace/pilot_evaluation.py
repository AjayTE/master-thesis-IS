"""Passage-level metrics for the adjudicated pilot label set."""
from __future__ import annotations

from typing import Any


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
            raise ValueError(f"Unsupported adjudicated label {label!r} for {input_id}")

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


def evaluate(task_results: list[dict[str, Any]], propositions: list[dict[str, Any]], adjudicated_labels: list[dict[str, Any]]) -> dict[str, Any]:
    labels = {row["input_id"]: row["adjudicated_label"] for row in adjudicated_labels}
    if len(labels) != len(adjudicated_labels):
        raise ValueError("Duplicate input_id in adjudicated labels")
    if any(row.get("adjudication_status") != "finalized" for row in adjudicated_labels):
        raise ValueError("Evaluation requires finalized adjudicated labels")
    proposition_by_id = {row["proposition_id"]: row for row in propositions}
    if len(proposition_by_id) != len(propositions):
        raise ValueError("Duplicate proposition_id in proposition records")
    full_predicted = {row["input_id"] for row in task_results if int(row["candidate_count"]) > 0}
    explicit_predicted: set[str] = set()
    for task in task_results:
        for proposition_id in task.get("candidate_proposition_ids", []):
            if proposition_id not in proposition_by_id:
                raise ValueError(f"Task result references unknown proposition_id {proposition_id!r}")
            if proposition_by_id[proposition_id].get("modal_encoding") == "rfcxml_entity":
                explicit_predicted.add(task["input_id"])
                break
    contextual = {row["input_id"] for row in adjudicated_labels if row.get("context_dependency") is not None}
    registry = {row["input_id"] for row in adjudicated_labels if row.get("annotation_id") == "NTA-F3A4A81621"}
    return {
        "evaluation_unit": "passage_presence",
        "full_baseline": score(labels, full_predicted),
        "explicit_bcp14_only_ablation": score(labels, explicit_predicted),
        "sensitivity_excluding_contextual": score(labels, full_predicted, contextual),
        "sensitivity_excluding_contextual_and_registry": score(labels, full_predicted, contextual | registry),
    }
