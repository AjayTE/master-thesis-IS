"""Loss-preserving ingestion of selected Git document-history patches.

A commit and its patch are documentary events, not automatic normative-change
judgements. The adapter exposes changed lines and BCP 14 surface candidates
(including RFCXML entities) while preserving the original patch hash and
commit metadata.
"""
from __future__ import annotations

import hashlib
import json
import re
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Mapping, Sequence

from .normative import extract_mentions

_DIFF_HEADER = re.compile(r"^diff --git a/(.+) b/(.+)$")
_COMMIT_SHA = re.compile(r"^[0-9a-f]{40}$", re.I)


def _sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _patch_name(value: Any) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError("Commit inventory row must contain patch_file.")
    normalized = value.replace("\\", "/")
    name = Path(normalized).name
    if name in {"", ".", ".."} or name != normalized:
        raise ValueError(f"Unsafe patch_file path in commit inventory: {value!r}")
    return name


def _parse_patch(patch_text: str) -> dict[str, Any]:
    files: list[str] = []
    added: list[str] = []
    removed: list[str] = []
    hunk_count = 0

    for line in patch_text.splitlines():
        if line.startswith("diff --git "):
            match = _DIFF_HEADER.match(line)
            if match:
                files.append(match.group(2))
        elif line.startswith("@@"):
            hunk_count += 1
        elif line.startswith("+++") or line.startswith("---"):
            continue
        elif line.startswith("+"):
            added.append(line[1:])
        elif line.startswith("-"):
            removed.append(line[1:])

    def mentions(lines: Sequence[str], direction: str) -> list[dict[str, Any]]:
        output: list[dict[str, Any]] = []
        for line_index, line in enumerate(lines, start=1):
            for mention in extract_mentions(line):
                output.append({
                    "direction": direction,
                    "changed_line_index": line_index,
                    "surface": mention.surface,
                    "normalized_force": mention.normalized_force,
                    "case_status": mention.case_status,
                    "is_bcp14_surface": mention.is_bcp14_surface,
                    "start": mention.start,
                    "end": mention.end,
                    "line_text": line,
                })
        return output

    added_mentions = mentions(added, "added")
    removed_mentions = mentions(removed, "removed")
    return {
        "changed_files": sorted(set(files)),
        "hunk_count": hunk_count,
        "added_lines": added,
        "removed_lines": removed,
        "added_line_count": len(added),
        "removed_line_count": len(removed),
        "added_normative_mentions": added_mentions,
        "removed_normative_mentions": removed_mentions,
        "has_normative_surface_delta": bool(added_mentions or removed_mentions),
        "interpretation_note": (
            "Diff-level lexical candidates only. A changed BCP 14/RFCXML entity "
            "does not by itself establish a semantic requirement change; XML context, "
            "scope, actor, conditions and adjacent document versions require review."
        ),
    }


def load_git_history(
    inventory_path: str | Path,
    patch_dir: str | Path | None = None,
    *,
    episode_id: str,
    repository: str = "httpwg/http-core",
) -> list[dict[str, Any]]:
    """Load selected commit metadata and its exact patch files as source records."""
    inventory_file = Path(inventory_path)
    patch_root = Path(patch_dir) if patch_dir is not None else None
    inventory = json.loads(inventory_file.read_text(encoding="utf-8"))
    commits = inventory.get("commits") if isinstance(inventory, Mapping) else None
    if not isinstance(commits, list):
        raise ValueError("Git commit inventory must contain a 'commits' list.")

    rows: list[dict[str, Any]] = []
    seen: set[str] = set()
    for index, commit in enumerate(commits):
        if not isinstance(commit, dict):
            raise ValueError(f"Commit inventory row {index} is not an object.")
        sha = str(commit.get("full_hash") or "").lower()
        if not _COMMIT_SHA.fullmatch(sha):
            raise ValueError(f"Invalid full commit SHA in inventory row {index}: {sha!r}")
        if sha in seen:
            raise ValueError(f"Duplicate full commit SHA in inventory: {sha}")
        seen.add(sha)

        patch_name = _patch_name(commit.get("patch_file") or f"{sha[:8]}.patch")
        embedded_patch = commit.get("patch_text")
        if isinstance(embedded_patch, str):
            patch_text = embedded_patch
            patch_bytes = patch_text.encode("utf-8")
            patch_storage = "embedded_in_inventory"
        elif patch_root is not None:
            patch_path = patch_root / patch_name
            if not patch_path.is_file():
                raise FileNotFoundError(f"Patch file for commit {sha} is missing: {patch_path}")
            patch_bytes = patch_path.read_bytes()
            try:
                patch_text = patch_bytes.decode("utf-8")
            except UnicodeDecodeError as exc:
                raise ValueError(f"Patch file is not valid UTF-8: {patch_path}") from exc
            patch_storage = "external_patch_file"
        else:
            raise ValueError(
                f"Commit {sha} has no embedded patch_text and no patch directory was supplied."
            )

        parsed = _parse_patch(patch_text)
        declared_bytes = commit.get("patch_bytes")
        source_record_id = f"{episode_id}-GIT-{sha[:12]}"
        parents = commit.get("parents") or []
        if not isinstance(parents, list):
            raise ValueError(f"Commit parents must be a list for {sha}")

        rows.append({
            "schema_version": "1.0.0",
            "source_record_id": source_record_id,
            "episode_id": episode_id,
            "repository": repository,
            "source_type": "git_document_change",
            "record_type": "git_commit_patch",
            "commit_sha": sha,
            "short_sha": commit.get("short_hash") or sha[:8],
            "parent_shas": parents,
            "author": commit.get("author"),
            "authored_at": commit.get("authored_at"),
            "committed_at": commit.get("committed_at"),
            "subject": commit.get("subject"),
            "commit_type": commit.get("commit_type"),
            "changed_files_inventory": commit.get("changed_files") or [],
            "target_file": inventory.get("target_file"),
            "patch_file": patch_name,
            "patch_path": patch_name,
            "patch_storage": patch_storage,
            "patch_sha256": _sha256(patch_bytes),
            "patch_bytes_actual": len(patch_bytes),
            "patch_bytes_declared": declared_bytes,
            "patch_size_matches_inventory": declared_bytes is None or declared_bytes == len(patch_bytes),
            **parsed,
        })

    def chronological_key(row: Mapping[str, Any]):
        value = row.get("authored_at")
        try:
            parsed = datetime.fromisoformat(str(value).replace("Z", "+00:00"))
            if parsed.tzinfo is None:
                parsed = parsed.replace(tzinfo=timezone.utc)
            return (parsed.astimezone(timezone.utc), row["commit_sha"])
        except (TypeError, ValueError):
            return (datetime.min.replace(tzinfo=timezone.utc), row["commit_sha"])

    return sorted(rows, key=chronological_key)


def summarise_git_history(rows: Sequence[Mapping[str, Any]]) -> dict[str, Any]:
    commit_types = Counter(str(row.get("commit_type") or "unknown") for row in rows)
    return {
        "commit_count": len(rows),
        "commit_type_counts": dict(sorted(commit_types.items())),
        "patch_count": sum(1 for row in rows if row.get("patch_sha256")),
        "patch_size_mismatch_count": sum(1 for row in rows if not row.get("patch_size_matches_inventory")),
        "commits_with_added_normative_surface": sum(1 for row in rows if row.get("added_normative_mentions")),
        "commits_with_removed_normative_surface": sum(1 for row in rows if row.get("removed_normative_mentions")),
        "added_normative_mention_count": sum(len(row.get("added_normative_mentions", [])) for row in rows),
        "removed_normative_mention_count": sum(len(row.get("removed_normative_mentions", [])) for row in rows),
        "scope_note": (
            "Commit/patch metadata and lexical diff candidates only. Content-change, "
            "documentation-change, merge and snapshot classes are historical role labels, "
            "not normative-change classifications."
        ),
    }
