#!/usr/bin/env python3
"""Run the deterministic rule-based proposition candidate baseline."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from normtrace.io import read_jsonl  # noqa: E402
from normtrace.rule_based import run_rule_based_extraction  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-jsonl", required=True)
    parser.add_argument("--output-dir", required=True)
    parser.add_argument(
        "--bcp14-only",
        action="store_true",
        help="Disable lowercase BCP 14 variants and the prose auxiliary 'can' candidate cue.",
    )
    args = parser.parse_args()
    manifest = run_rule_based_extraction(
        read_jsonl(args.input_jsonl),
        args.output_dir,
        include_lowercase_candidates=not args.bcp14_only,
        include_prose_can=not args.bcp14_only,
    )
    print(json.dumps(manifest, ensure_ascii=False, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
