#!/usr/bin/env python3
"""Recalculate first-pass HTTP-007 discourse annotation agreement."""
from __future__ import annotations

import argparse
import html
import json
import re
from collections import Counter
from pathlib import Path
from typing import Any, Sequence

FIELDS = (
    "primary_move", "secondary_move", "normative_stance", "relation_to_change",
    "decision_signal", "reply_relation", "confidence",
)
RELATION_TO_CHANGE = {
    "introduces", "supports", "contests", "narrows", "broadens", "explains",
    "revises_wording", "records_status", "unrelated", "unclear",
}
CONFIDENCE_ORDER = ("low", "medium", "high")


def load_jsonl(path: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    with path.open(encoding="utf-8") as handle:
        for line_number, line in enumerate(handle, start=1):
            if not line.strip():
                continue
            try:
                value = json.loads(line)
            except json.JSONDecodeError as exc:
                raise ValueError(f"{path}:{line_number}: invalid JSON: {exc}") from exc
            if not isinstance(value, dict) or not isinstance(value.get("annotation_id"), str):
                raise ValueError(f"{path}:{line_number}: expected object with annotation_id")
            rows.append(value)
    ids = [row["annotation_id"] for row in rows]
    if len(ids) != len(set(ids)):
        raise ValueError(f"{path}: duplicate annotation_id values")
    return rows


def cohen_kappa(a: Sequence[str], b: Sequence[str], order: Sequence[str] | None = None) -> float:
    """Compute nominal Cohen's kappa, or linearly weighted kappa when order is given."""
    if len(a) != len(b) or not a:
        raise ValueError("Cohen's kappa requires equally sized, non-empty samples")
    labels = list(order) if order is not None else sorted(set(a) | set(b))
    if not set(a).issubset(labels) or not set(b).issubset(labels):
        raise ValueError("Observed labels fall outside the declared category order")
    n = len(a)
    ca, cb = Counter(a), Counter(b)
    observed = Counter(zip(a, b))
    if order is None:
        po = sum(observed[(label, label)] for label in labels) / n
        pe = sum((ca[label] / n) * (cb[label] / n) for label in labels)
        return 1.0 if pe == 1.0 and po == 1.0 else (0.0 if pe == 1.0 else (po - pe) / (1.0 - pe))

    width = max(1, len(labels) - 1)
    po_w = pe_w = 0.0
    for i, left in enumerate(labels):
        for j, right in enumerate(labels):
            weight = 1.0 - (abs(i - j) / width)
            po_w += weight * observed[(left, right)] / n
            pe_w += weight * (ca[left] / n) * (cb[right] / n)
    return 1.0 if pe_w == 1.0 and po_w == 1.0 else (0.0 if pe_w == 1.0 else (po_w - pe_w) / (1.0 - pe_w))


def normalized_span(value: Any) -> str:
    if value is None:
        return ""
    text = html.unescape(str(value)).strip()
    return re.sub(r"\\s+", " ", text)


def summarize(a_rows: list[dict[str, Any]], b_rows: list[dict[str, Any]]) -> dict[str, Any]:
    a_map = {row["annotation_id"]: row for row in a_rows}
    b_map = {row["annotation_id"]: row for row in b_rows}
    if set(a_map) != set(b_map):
        raise ValueError(
            "Annotator ID sets differ: "
            f"A-only={sorted(set(a_map) - set(b_map))}; "
            f"B-only={sorted(set(b_map) - set(a_map))}"
        )
    ids = sorted(a_map)
    metrics: dict[str, Any] = {"n": len(ids), "fields": {}}
    for field in FIELDS:
        av = [str(a_map[key].get(field) or "<blank>") for key in ids]
        bv = [str(b_map[key].get(field) or "<blank>") for key in ids]
        agrees = sum(x == y for x, y in zip(av, bv))
        order = CONFIDENCE_ORDER if field == "confidence" else None
        metrics["fields"][field] = {
            "agreement_n": agrees,
            "raw_agreement": round(agrees / len(ids), 4),
            "cohen_kappa": round(cohen_kappa(av, bv, order=order), 4),
            "kappa_type": "linear_weighted_ordinal" if order else "nominal",
            "A_distribution": dict(Counter(av)),
            "B_distribution": dict(Counter(bv)),
        }

    invalid: list[dict[str, str]] = []
    valid_ids: list[str] = []
    for key in ids:
        valid = True
        for who, row in (("A", a_map[key]), ("B", b_map[key])):
            value = row.get("relation_to_change")
            if value not in RELATION_TO_CHANGE:
                valid = False
                invalid.append({"annotation_id": key, "annotator": who, "value": str(value)})
        if valid:
            valid_ids.append(key)
    av = [str(a_map[key]["relation_to_change"]) for key in valid_ids]
    bv = [str(b_map[key]["relation_to_change"]) for key in valid_ids]
    agrees = sum(x == y for x, y in zip(av, bv))
    valid_subset = {
        "n": len(valid_ids),
        "agreement_n": agrees,
        "raw_agreement": round(agrees / len(valid_ids), 4) if valid_ids else None,
        "cohen_kappa": round(cohen_kappa(av, bv), 4) if valid_ids else None,
    }

    both_blank = both_filled = a_only = b_only = both_filled_equal = 0
    for key in ids:
        left = normalized_span(a_map[key].get("target_normative_span"))
        right = normalized_span(b_map[key].get("target_normative_span"))
        if not left and not right:
            both_blank += 1
        elif left and right:
            both_filled += 1
            both_filled_equal += left == right
        elif left:
            a_only += 1
        else:
            b_only += 1

    all_field_matches = sum(
        all((a_map[key].get(field) or "<blank>") == (b_map[key].get(field) or "<blank>") for field in FIELDS)
        for key in ids
    )
    metrics.update({
        "target_span": {
            "both_blank": both_blank,
            "both_filled": both_filled,
            "A_only": a_only,
            "B_only": b_only,
            "both_filled_exact_after_whitespace_entity_normalization": both_filled_equal,
        },
        "all_seven_field_exact_matches": all_field_matches,
        "invalid_relation_to_change_values": invalid,
        "invalid_relation_to_change_cells": len(invalid),
        "invalid_relation_to_change_units": len({row["annotation_id"] for row in invalid}),
        "valid_relation_to_change_subset": valid_subset,
        "notes": [
            "Rows are joined by annotation_id; input order is not used.",
            "Blank optional fields are treated as an explicit empty category for agreement.",
            "Confidence is ordinal (low < medium < high) and uses linear weighted kappa.",
            "Span normalization is used only for the equality diagnostic; submitted values are not changed.",
            "Agreement describes the submitted first-pass annotations, not adjudicated labels.",
        ],
    })
    return metrics


def main() -> int:
    default_dir = Path(__file__).parents[1] / "corpus" / "episodes" / "HTTP-007" / "annotation_batches" / "HTTP-007-discourse-v1" / "adjudication_v1"
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--annotator-a", type=Path, default=default_dir / "annotator_A_submission_parsed_v1.jsonl")
    parser.add_argument("--annotator-b", type=Path, default=default_dir / "annotator_B_submission_parsed_v1.jsonl")
    parser.add_argument("--output", type=Path, default=default_dir / "first_pass_agreement_recomputed_v1.json")
    args = parser.parse_args()
    result = summarize(load_jsonl(args.annotator_a), load_jsonl(args.annotator_b))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\\n", encoding="utf-8")
    print(json.dumps({"n": result["n"], "output": str(args.output), "agreement": result["fields"]}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
