#!/usr/bin/env python3
"""Evaluate rule-based candidates against adjudicated versioned propositions."""
from __future__ import annotations
import argparse, json
from pathlib import Path
from typing import Any
from normtrace.proposition_evaluation import evaluate_propositions

def read_jsonl(path: Path) -> list[dict[str, Any]]:
    rows = []
    for line_no, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip(): continue
        try: value = json.loads(line)
        except json.JSONDecodeError as exc: raise ValueError(f"{path}:{line_no}: invalid JSON: {exc}") from exc
        if not isinstance(value, dict): raise ValueError(f"{path}:{line_no}: expected JSON object")
        rows.append(value)
    return rows

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("gold","provenance","candidates","task-results","output"): parser.add_argument("--"+name, type=Path, required=True)
    args = parser.parse_args()
    result = evaluate_propositions(read_jsonl(args.gold),read_jsonl(args.provenance),read_jsonl(args.candidates),read_jsonl(args.task_results))
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(result,indent=2))
    return 0

if __name__ == "__main__": raise SystemExit(main())