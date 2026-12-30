#!/usr/bin/env python3
"""Link curated evidence locators to collected source records without inferring support."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from normtrace.io import read_jsonl
from normtrace.provenance import link_evidence_to_sources, summarise_source_links


def write_jsonl(path: Path, rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as handle:
        for row in rows:
            handle.write(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--evidence", required=True, help="Curated episode evidence.jsonl")
    parser.add_argument("--source-records", required=True, help="Normalized source-record JSONL")
    parser.add_argument("--output", required=True, help="Evidence-source links JSONL")
    parser.add_argument("--report", required=True, help="Summary report JSON")
    args = parser.parse_args()

    evidence = read_jsonl(args.evidence)
    sources = read_jsonl(args.source_records)
    links = link_evidence_to_sources(evidence, sources)
    summary = summarise_source_links(links)
    output_path = Path(args.output)
    report_path = Path(args.report)
    write_jsonl(output_path, links)
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
