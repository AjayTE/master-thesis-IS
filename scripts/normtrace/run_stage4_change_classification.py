"""Run the M4 deterministic classifier over the adjudicated HTTP lineage edges."""
from __future__ import annotations

import argparse
import json
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT / "src") not in sys.path:
    sys.path.insert(0, str(ROOT / "src"))

from normtrace.change_classification import classify_proposition_change
from normtrace.propositions import validate_proposition_records


DEFAULT_EPISODES = ("HTTP-006", "HTTP-007", "HTTP-010")


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    """Read JSONL while retaining line-specific parse errors."""
    rows: list[dict[str, Any]] = []
    with path.open("r", encoding="utf-8") as handle:
        for line_number, line in enumerate(handle, start=1):
            if not line.strip():
                continue
            try:
                value = json.loads(line)
            except json.JSONDecodeError as exc:
                raise ValueError(f"{path}:{line_number}: invalid JSON: {exc}") from exc
            if not isinstance(value, dict):
                raise ValueError(f"{path}:{line_number}: expected a JSON object")
            rows.append(value)
    return rows


def count_values(rows: list[dict[str, Any]], field: str) -> dict[str, int]:
    return dict(sorted(Counter(str(row[field]) for row in rows).items()))


def run(output_path: Path, episodes: tuple[str, ...]) -> dict[str, Any]:
    annotation_dir = ROOT / "data/real/http_core/annotations"
    propositions_path = annotation_dir / "adjudicated_propositions_v6.jsonl"
    propositions = read_jsonl(propositions_path)
    validate_proposition_records(propositions)
    propositions_by_id = {row["proposition_id"]: row for row in propositions}

    rows: list[dict[str, Any]] = []
    seen_relation_ids: set[str] = set()
    relation_paths: list[str] = []

    for episode_id in episodes:
        relation_path = annotation_dir / f"{episode_id.replace('-', '').lower()}_proposition_relations_v1.jsonl"
        if not relation_path.exists():
            raise FileNotFoundError(f"Missing relation file for {episode_id}: {relation_path}")
        relation_paths.append(str(relation_path.relative_to(ROOT)))
        for relation in read_jsonl(relation_path):
            relation_id = relation.get("relation_id")
            if not isinstance(relation_id, str) or not relation_id:
                raise ValueError(f"Relation file contains a row without relation_id: {relation_path}")
            if relation_id in seen_relation_ids:
                raise ValueError(f"Duplicate relation_id: {relation_id}")
            seen_relation_ids.add(relation_id)

            before_id = relation["source_proposition_id"]
            after_id = relation["target_proposition_id"]
            if before_id not in propositions_by_id:
                raise KeyError(f"{relation_id}: missing source proposition {before_id}")
            if after_id not in propositions_by_id:
                raise KeyError(f"{relation_id}: missing target proposition {after_id}")

            before = propositions_by_id[before_id]
            after = propositions_by_id[after_id]
            diagnosis = classify_proposition_change(before, after)
            rows.append({
                "relation_id": relation_id,
                "episode_id": episode_id,
                "gold_relation_label": relation.get("relation"),
                "gold_status": relation.get("status"),
                "decision_id": relation.get("decision_id"),
                "scope_note": relation.get("scope_note"),
                "diagnosis": diagnosis,
            })

    rows.sort(key=lambda row: (row["episode_id"], row["relation_id"]))
    summary = {
        "diagnostic_pair_count": len(rows),
        "episode_counts": dict(sorted(Counter(row["episode_id"] for row in rows).items())),
        "dimensional_status_counts": count_values(
            [row["diagnosis"] for row in rows], "dimensional_status"
        ),
        "change_class_counts": count_values(
            [row["diagnosis"] for row in rows], "change_class"
        ),
        "direction_counts": count_values(
            [row["diagnosis"] for row in rows], "direction"
        ),
        "dimension_coverage_counts": {
            "complete": sum(row["diagnosis"]["dimension_coverage_complete"] for row in rows),
            "partial_or_unknown": sum(not row["diagnosis"]["dimension_coverage_complete"] for row in rows),
        },
        "cross_document_pairs": sum(
            row["diagnosis"]["before_document_id"] != row["diagnosis"]["after_document_id"]
            for row in rows
        ),
        "force_direction_resolved": sum(
            row["diagnosis"]["direction"] in {"strengthening", "weakening"}
            for row in rows
        ),
    }
    result = {
        "schema_version": "1.0.0",
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "method": "dimension_delta_force_hierarchy_v1",
        "source_files": [
            str(propositions_path.relative_to(ROOT)),
            *relation_paths,
        ],
        "summary": summary,
        "rows": rows,
        "interpretation_note": (
            "This is a descriptive application of a deterministic baseline to "
            "existing adjudicated lineage pairs. Relation labels are retained "
            "verbatim; no accuracy, precision, recall or F1 is computed because "
            "the relation taxonomy is not a one-to-one change-class gold schema."
        ),
    }

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(
        json.dumps(result, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    return summary


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        default=ROOT / "results/stage4_2027-01-02/lineage_diagnostics.json",
        help="Path for the detailed JSON diagnostic output.",
    )
    parser.add_argument(
        "--episodes",
        nargs="+",
        choices=DEFAULT_EPISODES,
        default=list(DEFAULT_EPISODES),
        help="Adjudicated HTTP episode relation sets to include.",
    )
    args = parser.parse_args()
    summary = run(args.output, tuple(args.episodes))
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
