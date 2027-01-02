"""Evaluation helpers with explicit empty-set semantics."""
from __future__ import annotations

from collections import Counter
from typing import Iterable, Sequence


def _prf(tp: int, fp: int, fn: int) -> dict[str, float | int]:
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    return {"tp": tp, "fp": fp, "fn": fn, "precision": precision, "recall": recall, "f1": f1}


def classification_metrics(gold: Sequence[str], predicted: Sequence[str], labels: Iterable[str] | None = None) -> dict:
    if len(gold) != len(predicted):
        raise ValueError("gold and predicted must have equal length")
    if labels is None:
        labels = sorted(set(gold) | set(predicted))
    per_label = {}
    for label in labels:
        tp = sum(g == label and p == label for g, p in zip(gold, predicted))
        fp = sum(g != label and p == label for g, p in zip(gold, predicted))
        fn = sum(g == label and p != label for g, p in zip(gold, predicted))
        per_label[label] = _prf(tp, fp, fn)
    macro_f1 = sum(v["f1"] for v in per_label.values()) / len(per_label) if per_label else 0.0
    correct = sum(g == p for g, p in zip(gold, predicted))
    micro_tp = correct
    total = len(gold)
    # Single-label multiclass micro P/R/F1 equals accuracy.
    micro = {"precision": correct / total if total else 0.0,
             "recall": correct / total if total else 0.0,
             "f1": correct / total if total else 0.0}
    return {"n": total, "accuracy": micro["f1"], "micro": micro, "macro_f1": macro_f1, "per_label": per_label}


def evidence_link_metrics(gold: Iterable[str], predicted: Iterable[str]) -> dict:
    g, p = set(gold), set(predicted)
    return _prf(len(g & p), len(p - g), len(g - p)) | {"gold_count": len(g), "predicted_count": len(p)}


def exact_span_metrics(gold_spans: Sequence[tuple[int, int]], predicted_spans: Sequence[tuple[int, int]]) -> dict:
    return _prf(len(set(gold_spans) & set(predicted_spans)),
                len(set(predicted_spans) - set(gold_spans)),
                len(set(gold_spans) - set(predicted_spans)))
