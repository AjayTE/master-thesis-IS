"""Materialize immutable source snapshots into the raw JSONL expected by NormTrace."""
from __future__ import annotations

import hashlib
import json
from collections import Counter
from pathlib import Path
from typing import Any, Sequence

from .github_ingest import SOURCE_TYPE_MAP


def _read_snapshot(path: Path) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise ValueError(f"Invalid source snapshot JSON at {path}: {exc}") from exc
    if not isinstance(value, dict):
        raise ValueError(f"Source snapshot must be an object: {path}")
    if not isinstance(value.get("manifest"), dict):
        raise ValueError(f"Source snapshot has no manifest object: {path}")
    if not isinstance(value.get("records"), list):
        raise ValueError(f"Source snapshot has no records list: {path}")
    if not value["manifest"].get("episode_id"):
        raise ValueError(f"Source snapshot has no manifest.episode_id: {path}")
    return value


def materialize_source_snapshots(
    snapshot_paths: Sequence[str | Path],
    output_dir: str | Path,
) -> dict[str, Any]:
    """Merge one or more immutable snapshot JSON files into raw JSONL and manifests.

    All snapshots must belong to one episode. Duplicate source records are
    rejected rather than silently deduplicated. Existing outputs are never
    overwritten.
    """
    if not snapshot_paths:
        raise ValueError("At least one --snapshot input is required.")

    paths = [Path(path) for path in snapshot_paths]
    snapshots = [_read_snapshot(path) for path in paths]
    episode_ids = {
        str(snapshot["manifest"]["episode_id"]) for snapshot in snapshots
    }
    if len(episode_ids) != 1:
        raise ValueError(
            f"All source snapshots must belong to one episode; got {sorted(episode_ids)}."
        )
    episode_id = next(iter(episode_ids))

    records: list[dict[str, Any]] = []
    seen: set[tuple[str, str, str]] = set()
    for path, snapshot in zip(paths, snapshots):
        for index, record in enumerate(snapshot["records"]):
            if not isinstance(record, dict):
                raise ValueError(f"Non-object source record in {path} at index {index}.")
            record_type = record.get("record_type")
            record_id = record.get("record_id")
            source = record.get("source")
            if record_type not in SOURCE_TYPE_MAP:
                raise ValueError(
                    f"Unsupported record_type {record_type!r} in {path} at index {index}."
                )
            if record_id is None or not isinstance(source, str) or not source.strip():
                raise ValueError(
                    f"Source record in {path} at index {index} needs record_id and source."
                )
            identity = (str(record_type), str(source), str(record_id))
            if identity in seen:
                raise ValueError(
                    f"Duplicate source record across snapshots: {identity!r}"
                )
            seen.add(identity)
            records.append(record)

    records.sort(
        key=lambda row: (
            str(row.get("created_at") or ""),
            str(row.get("record_type") or ""),
            str(row.get("source") or ""),
            str(row.get("record_id") or ""),
        )
    )

    pr_dossiers: list[dict[str, Any]] = []
    notes: list[str] = []
    issue_ids: set[int] = set()
    pr_ids: set[int] = set()
    for snapshot in snapshots:
        manifest = snapshot["manifest"]
        for note in manifest.get("notes", []):
            if isinstance(note, str) and note not in notes:
                notes.append(note)
        for value in manifest.get("issues", []):
            if isinstance(value, int):
                issue_ids.add(value)
        for value in manifest.get("pull_requests", []):
            if isinstance(value, int):
                pr_ids.add(value)
        dossier = snapshot.get("pull_request_dossier")
        if isinstance(dossier, dict):
            pr_dossiers.append(dossier)

    output = Path(output_dir)
    output.mkdir(parents=True, exist_ok=True)
    names = ("discussion_records.jsonl", "pr_dossiers.json", "collection_manifest.json")
    existing = [name for name in names if (output / name).exists()]
    if existing:
        raise FileExistsError(
            f"Refusing to overwrite existing materialized outputs: {', '.join(existing)}"
        )

    records_path = output / "discussion_records.jsonl"
    with records_path.open("w", encoding="utf-8", newline="\n") as handle:
        for record in records:
            handle.write(
                json.dumps(record, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
                + "\n"
            )

    dossiers_path = output / "pr_dossiers.json"
    dossiers_path.write_text(
        json.dumps(pr_dossiers, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )

    counts = dict(sorted(Counter(row["record_type"] for row in records).items()))
    inputs = []
    for path, snapshot in zip(paths, snapshots):
        raw = path.read_bytes()
        inputs.append({
            "path": str(path),
            "sha256": hashlib.sha256(raw).hexdigest(),
            "record_count": len(snapshot["records"]),
            "collection_id": snapshot["manifest"].get("collection_id"),
        })
    manifest = {
        "materializer_version": "1.0.0",
        "episode_id": episode_id,
        "repository": snapshots[0]["manifest"].get("repository"),
        "snapshot_count": len(snapshots),
        "snapshot_inputs": inputs,
        "issue_ids": sorted(issue_ids),
        "pull_request_ids": sorted(pr_ids),
        "discussion_record_count": len(records),
        "record_type_counts": counts,
        "pull_request_dossier_count": len(pr_dossiers),
        "source_notes": notes,
        "outputs": {
            "discussion_records_jsonl": records_path.name,
            "pr_dossiers_json": dossiers_path.name,
        },
        "interpretation_note": (
            "Materialization merges collected source records only. It does not "
            "deduplicate overlapping issue/comment timeline representations, "
            "create evidence judgements, or infer stance, consensus, causality, "
            "or normative change."
        ),
    }
    manifest_path = output / "collection_manifest.json"
    manifest_path.write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    return manifest
