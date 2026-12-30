#!/usr/bin/env python3
"""Audit all episode bundles for provenance-graph integrity.

The audit checks referential integrity; it does not judge whether cited sources
semantically support a claim. That remains an annotation/adjudication task.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from normtrace.evidence_graph import validate_episode_bundle, summarise_validation  # noqa: E402
from normtrace.io import read_jsonl  # noqa: E402


def load_json(path: Path, default):
    if not path.exists():
        return default
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def audit(root: Path) -> dict:
    episodes_root = root / "corpus" / "episodes"
    results = []
    for case_path in sorted(episodes_root.iterdir()):
        if not case_path.is_dir():
            continue
        metadata_path = case_path / "episode.json"
        if not metadata_path.exists():
            # Legacy single-file episode layout is deliberately surfaced.
            if (case_path / "case-study.md").exists():
                results.append({"episode_id": case_path.name, "valid": False,
                                "counts": {"error": 1}, "by_code": {"episode_metadata_missing": 1},
                                "issues": [{"severity": "error", "code": "episode_metadata_missing",
                                            "record_id": case_path.name,
                                            "message": "episode.json is missing."}]})
            continue
        with metadata_path.open(encoding="utf-8") as handle:
            episode = json.load(handle)
        claims = load_json(case_path / "claims.json", [])
        changes = load_json(case_path / "changes.json", [])
        evidence_path = case_path / "evidence.jsonl"
        evidence = read_jsonl(evidence_path) if evidence_path.exists() else []
        issues = validate_episode_bundle(episode, claims, evidence, changes)
        report = summarise_validation(issues)
        report["episode_id"] = episode.get("episode_id", case_path.name)
        report["counts"]["claims"] = len(claims)
        report["counts"]["evidence"] = len(evidence)
        report["counts"]["changes"] = len(changes)
        results.append(report)

    return {
        "audit_version": "1.0",
        "episodes_root": str(episodes_root),
        "episode_count": len(results),
        "valid_episode_count": sum(1 for item in results if item["valid"]),
        "error_count": sum(item["counts"].get("error", 0) for item in results),
        "warning_count": sum(item["counts"].get("warning", 0) for item in results),
        "episodes": results,
        "scope_note": "Referential-integrity audit only; source adequacy and semantic entailment require human review.",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", type=Path, default=ROOT)
    parser.add_argument("--output", type=Path, default=ROOT / "results" / "corpus_audit.json")
    args = parser.parse_args()
    result = audit(args.project.resolve())
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    md = ["# Corpus referential-integrity audit", "", f"- Episodes: {result['episode_count']}",
          f"- Valid bundles: {result['valid_episode_count']}", f"- Errors: {result['error_count']}",
          f"- Warnings: {result['warning_count']}", "", result["scope_note"], "", "## Per episode", "",
          "| Episode | Valid | Claims | Evidence | Changes | Errors | Warnings |", "|---|---:|---:|---:|---:|---:|---:|"]
    for item in result["episodes"]:
        c = item["counts"]
        md.append(f"| {item['episode_id']} | {'yes' if item['valid'] else 'no'} | {c.get('claims',0)} | {c.get('evidence',0)} | {c.get('changes',0)} | {c.get('error',0)} | {c.get('warning',0)} |")
        for issue in item["issues"]:
            md.append(f"  - **{issue['severity']} / {issue['code']} ({issue['record_id']}):** {issue['message']}")
    md.extend(["", "A valid bundle means internal IDs and references are consistent. It does **not** mean every cited source fully entails its linked claim.", ""])
    (args.output.parent / "corpus_audit.md").write_text("\n".join(md), encoding="utf-8")
    print(json.dumps({k: result[k] for k in ("episode_count", "valid_episode_count", "error_count", "warning_count")}, indent=2))
    return 0 if result["error_count"] == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
