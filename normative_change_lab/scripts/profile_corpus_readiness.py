#!/usr/bin/env python3
"""Profile episode coverage, provenance status and recorded verification flags."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from normtrace.readiness import profile_corpus, render_markdown


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", type=Path, default=ROOT)
    parser.add_argument("--output-json", type=Path, default=ROOT / "results" / "corpus_readiness.json")
    parser.add_argument("--output-md", type=Path, default=ROOT / "results" / "corpus_readiness.md")
    args = parser.parse_args()

    report = profile_corpus(args.project.resolve())
    args.output_json.parent.mkdir(parents=True, exist_ok=True)
    args.output_md.parent.mkdir(parents=True, exist_ok=True)
    args.output_json.write_text(
        json.dumps(report, indent=2, ensure_ascii=False, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    args.output_md.write_text(render_markdown(report), encoding="utf-8")
    print(json.dumps(report["summary"], indent=2, ensure_ascii=False, sort_keys=True))
    return 0 if report["summary"]["structural_error_count"] == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
