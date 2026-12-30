#!/usr/bin/env python3
"""Build/check the independently sampled passage-level extraction controls."""
from __future__ import annotations
import argparse
import json
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
REPO_ROOT = PROJECT_ROOT.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))
from normtrace.control_sampling import build_independent_passage_controls, render_jsonl  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--http003-source", default=str(REPO_ROOT / "data/raw/http003-cache-latest.xml"))
    parser.add_argument("--http004-source", default=str(REPO_ROOT / "data/raw/http004-semantics-latest.xml"))
    parser.add_argument("--output", default=str(PROJECT_ROOT / "corpus/controls/independent_passage_controls_v1.jsonl"))
    parser.add_argument("--manifest", default=str(PROJECT_ROOT / "corpus/controls/independent_passage_controls_v1_manifest.json"))
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--overwrite", action="store_true")
    args = parser.parse_args()
    sources = {
        "HTTP-003": Path(args.http003_source).read_text(encoding="utf-8"),
        "HTTP-004": Path(args.http004_source).read_text(encoding="utf-8"),
    }
    rows, manifest = build_independent_passage_controls(sources)
    jsonl = render_jsonl(rows)
    manifest_text = json.dumps(manifest, ensure_ascii=False, indent=2) + "\n"
    output, manifest_path = Path(args.output), Path(args.manifest)
    if args.check:
        if not output.is_file() or not manifest_path.is_file():
            raise FileNotFoundError("Both committed outputs must exist for --check.")
        if output.read_text(encoding="utf-8") != jsonl:
            raise ValueError("Passage-control JSONL is stale.")
        if manifest_path.read_text(encoding="utf-8") != manifest_text:
            raise ValueError("Passage-control manifest is stale.")
        print(json.dumps({"status": "current", "input_count": len(rows),
                          "sha256": manifest["input_jsonl_sha256"]}, indent=2))
        return 0
    if not args.overwrite and (output.exists() or manifest_path.exists()):
        raise FileExistsError("Refusing to overwrite; use --check or --overwrite.")
    output.parent.mkdir(parents=True, exist_ok=True)
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(jsonl, encoding="utf-8", newline="\n")
    manifest_path.write_text(manifest_text, encoding="utf-8", newline="\n")
    print(json.dumps({"status": "written", "input_count": len(rows),
                      "sha256": manifest["input_jsonl_sha256"]}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
