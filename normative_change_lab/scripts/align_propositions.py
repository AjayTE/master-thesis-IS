#!/usr/bin/env python3
"""Generate a human-review queue of adjacent-version proposition alignments."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from normtrace.alignment import propose_adjacent_alignments, summarise_alignments
from normtrace.io import read_jsonl


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--propositions", required=True, help="Input normative propositions JSONL.")
    parser.add_argument("--output", required=True, help="Output alignment candidates JSONL.")
    parser.add_argument("--min-similarity", type=float, default=0.25)
    parser.add_argument("--top-k-per-before", type=int, default=5)
    args = parser.parse_args()

    records = read_jsonl(args.propositions)
    alignments = propose_adjacent_alignments(
        records,
        min_sequence_similarity=args.min_similarity,
        top_k_per_before=args.top_k_per_before,
    )
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", encoding="utf-8", newline="\n") as handle:
        for record in alignments:
            handle.write(json.dumps(record, ensure_ascii=False, sort_keys=True) + "\n")
    print(json.dumps({
        "input_proposition_count": len(records),
        **summarise_alignments(alignments),
        "output": str(output),
    }, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
