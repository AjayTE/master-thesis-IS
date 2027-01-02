"""Load and export normalised episode bundles as flat research tables."""
from __future__ import annotations

import csv
import json
from pathlib import Path
from typing import Any

from .io import read_jsonl


def load_episode_bundles(episodes_root: str | Path) -> list[dict[str, Any]]:
    """Load episode.json/claims.json/evidence.jsonl/changes.json bundles.

    Legacy files directly under ``episodes_root`` are intentionally ignored;
    only directories with episode.json are treated as structured bundles.
    """
    root = Path(episodes_root)
    bundles: list[dict[str, Any]] = []
    if not root.exists():
        raise FileNotFoundError(f"Episode directory does not exist: {root}")
    for folder in sorted(p for p in root.iterdir() if p.is_dir()):
        metadata_path = folder / "episode.json"
        if not metadata_path.exists():
            continue
        metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
        claims_path = folder / "claims.json"
        changes_path = folder / "changes.json"
        evidence_path = folder / "evidence.jsonl"
        claims = json.loads(claims_path.read_text(encoding="utf-8")) if claims_path.exists() else []
        changes = json.loads(changes_path.read_text(encoding="utf-8")) if changes_path.exists() else []
        evidence = read_jsonl(evidence_path) if evidence_path.exists() else []
        bundles.append({"episode": metadata, "claims": claims, "evidence": evidence, "changes": changes})
    return bundles


def _write_jsonl(path: Path, records: list[dict[str, Any]]) -> None:
    with path.open("w", encoding="utf-8", newline="\n") as handle:
        for record in records:
            handle.write(json.dumps(record, ensure_ascii=False, sort_keys=True) + "\n")


def _write_csv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        for row in rows:
            writer.writerow({k: json.dumps(v, ensure_ascii=False) if isinstance(v, (list, dict)) else v
                             for k, v in row.items()})


def export_corpus(project_root: str | Path, output_root: str | Path | None = None) -> dict[str, int]:
    """Export all structured episode bundles into unified JSONL/CSV tables."""
    project = Path(project_root)
    output = Path(output_root) if output_root else project / "data_export"
    output.mkdir(parents=True, exist_ok=True)
    bundles = load_episode_bundles(project / "corpus" / "episodes")

    episodes: list[dict[str, Any]] = []
    claims: list[dict[str, Any]] = []
    evidence: list[dict[str, Any]] = []
    changes: list[dict[str, Any]] = []
    seen: dict[str, set[str]] = {"episode": set(), "claim": set(), "evidence": set(), "change": set()}

    for bundle in bundles:
        episode = bundle["episode"]
        episode_id = episode.get("episode_id")
        if not episode_id or episode_id in seen["episode"]:
            raise ValueError(f"Missing or duplicate episode_id: {episode_id!r}")
        seen["episode"].add(episode_id)
        episode_row = dict(episode)
        episode_row["claim_count"] = len(bundle["claims"])
        episode_row["evidence_count"] = len(bundle["evidence"])
        episode_row["change_count"] = len(bundle["changes"])
        episodes.append(episode_row)

        for kind, records in (("claim", bundle["claims"]), ("evidence", bundle["evidence"]), ("change", bundle["changes"])):
            key = {"claim": "claim_id", "evidence": "evidence_id", "change": "change_id"}[kind]
            for record in records:
                rid = record.get(key)
                if not rid or rid in seen[kind]:
                    raise ValueError(f"Missing or duplicate {kind} ID: {rid!r}")
                seen[kind].add(rid)
                if record.get("episode_id") != episode_id:
                    raise ValueError(f"{kind} {rid} has episode_id {record.get('episode_id')!r}; expected {episode_id!r}")
                if kind == "claim": claims.append(record)
                elif kind == "evidence": evidence.append(record)
                else: changes.append(record)

    _write_jsonl(output / "episodes.jsonl", episodes)
    _write_jsonl(output / "claims.jsonl", claims)
    _write_jsonl(output / "evidence.jsonl", evidence)
    _write_jsonl(output / "changes.jsonl", changes)
    _write_csv(output / "episodes.csv", episodes,
               ["episode_id", "title", "topic", "candidate_stratum", "screening_status",
                "evidence_coverage", "provenance", "claim_count", "evidence_count", "change_count"])
    _write_csv(output / "claims.csv", claims,
               sorted({k for row in claims for k in row}))
    _write_csv(output / "evidence.csv", evidence,
               sorted({k for row in evidence for k in row}))
    _write_csv(output / "changes.csv", changes,
               sorted({k for row in changes for k in row}))
    return {"episodes": len(episodes), "claims": len(claims), "evidence": len(evidence),
            "changes": len(changes), "output_files": 8}
