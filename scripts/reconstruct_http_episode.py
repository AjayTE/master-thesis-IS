#!/usr/bin/env python3
"""Reconstruct a local Git history dossier for HTTP Core issue episode 001.

This script is deliberately read-only with respect to the cloned Git repository.
It writes a reproducible dossier under data/processed/ and does not call GitHub's API.

Run from the project root:
    python scripts/reconstruct_http_episode.py

Optional:
    python scripts/reconstruct_http_episode.py --repo data/raw/github/http-core/repo
    python scripts/reconstruct_http_episode.py --out data/processed/http_core/episode_001/git_dossier
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import subprocess
import sys
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Iterable

DEFAULT_REPO = Path("data/raw/github/http-core/repo")
DEFAULT_OUT = Path("data/processed/http_core/episode_001/git_dossier")
TARGET_FILE = "draft-ietf-httpbis-semantics-latest.xml"
SINCE = "2019-09-01"
BEFORE = "2020-02-11"

# Commits independently identified during the manual investigation. These are
# seeds, not the complete history: the script also discovers matching commits
# from the local repository history.
KNOWN_COMMIT_PREFIXES = {
    "11a5c88a": "Initial GET SHOULD NOT proposal",
    "b88a2bdd": "Initial DELETE Content-Type proposal",
    "e5fbb43d": "Change notes and issue reference",
    "2ec16df9": "GET wording revised; DELETE wording aligned",
    "3685a0bd": "Change note added during PR development",
    "b537743e": "DELETE recommendation removed from PR #250",
    "e8efc4d5": "Further GET wording refinement",
    "f34f6774": "Merge PR #250 (GET branch)",
    "bfc79b8d": "Substantive DELETE change for issue #258",
    "45a9f59a": "Merge PR #300 (DELETE branch)",
}

RELEVANCE_TERMS = (
    "#202", "#258", "#300", "mnot-202", "mnot-258",
    "get body", "delete body", "request body", "request bodies",
    "draft 06", "draft 07",
)


@dataclass
class CommitRecord:
    full_hash: str
    short_hash: str
    parents: list[str]
    author: str
    author_email: str
    authored_at: str
    committed_at: str
    subject: str
    changed_files: list[str]
    target_file_changed: bool
    relevance_reason: str
    commit_type: str = "unclassified"
    patch_file: str | None = None
    patch_bytes: int = 0

def classify_commit(subject: str, parents: list[str]) -> str:
    """Classify commits by their role in the repository history."""
    subject_lower = subject.strip().lower()

    if len(parents) >= 2:
        if subject_lower.startswith("merge pull request #"):
            return "pr_integration_merge"
        if subject_lower.startswith("merge branch"):
            return "upstream_sync_merge"
        return "other_merge"

    if subject_lower.startswith("draft "):
        return "draft_snapshot"

    if "change note" in subject_lower or "change notes" in subject_lower:
        return "documentation_change"

    return "content_change"

def run_git(repo: Path, args: list[str], *, check: bool = True) -> str:
    """Run Git without a shell, avoiding Windows CMD escaping problems."""
    command = ["git", "-C", str(repo), *args]
    try:
        result = subprocess.run(
            command,
            check=False,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
    except FileNotFoundError as exc:
        raise RuntimeError("Git was not found. Install Git and ensure it is on PATH.") from exc

    if check and result.returncode != 0:
        detail = (result.stderr or result.stdout).strip()
        raise RuntimeError(f"Git command failed ({result.returncode}): {' '.join(command)}\n{detail}")
    return result.stdout


def is_git_repository(repo: Path) -> bool:
    return repo.exists() and repo.is_dir() and (repo / ".git").exists()


def parse_log_records(text: str) -> list[dict[str, str]]:
    records: list[dict[str, str]] = []
    for line in text.splitlines():
        if not line.strip():
            continue
        fields = line.split("\x1f")
        if len(fields) != 7:
            continue
        full_hash, parents, author, email, authored_at, committed_at, subject = fields
        records.append({
            "full_hash": full_hash,
            "parents": parents,
            "author": author,
            "author_email": email,
            "authored_at": authored_at,
            "committed_at": committed_at,
            "subject": subject,
        })
    return records


def get_commit_log(repo: Path) -> list[dict[str, str]]:
    fmt = "%H%x1f%P%x1f%an%x1f%ae%x1f%aI%x1f%cI%x1f%s"
    output = run_git(
        repo,
        [
            "log", "--all", f"--since={SINCE}", f"--before={BEFORE}",
            "--date=iso-strict", f"--format={fmt}", "--", TARGET_FILE,
        ],
    )
    return parse_log_records(output)


def resolve_prefix(repo: Path, prefix: str) -> str | None:
    output = run_git(repo, ["rev-parse", "--verify", f"{prefix}^{{commit}}"], check=False).strip()
    return output if output else None


def changed_files(repo: Path, commit_hash: str) -> list[str]:
    output = run_git(
        repo,
        ["diff-tree", "--root", "--no-commit-id", "--name-only", "-r", "-m", commit_hash],
    )
    return sorted({line.strip() for line in output.splitlines() if line.strip()})


def get_patch(repo: Path, commit_hash: str, parents: list[str]) -> str:
    """Return the target-file patch. For merges, compare first parent to merge."""
    if len(parents) >= 2:
        return run_git(repo, ["diff", "--no-ext-diff", "--no-renames", "--unified=5", parents[0], commit_hash, "--", TARGET_FILE])
    return run_git(repo, ["show", "--format=", "--no-ext-diff", "--no-renames", "--unified=5", commit_hash, "--", TARGET_FILE])


def safe_slug(value: str, max_len: int = 65) -> str:
    slug = re.sub(r"[^A-Za-z0-9._-]+", "_", value).strip("._-")
    return (slug or "commit")[:max_len]


def discover_records(repo: Path) -> tuple[list[CommitRecord], list[dict[str, str]], list[str]]:
    path_records = get_commit_log(repo)
    by_hash = {record["full_hash"]: record for record in path_records}

    selected: dict[str, tuple[dict[str, str], str]] = {}
    for prefix, reason in KNOWN_COMMIT_PREFIXES.items():
        full_hash = resolve_prefix(repo, prefix)
        if full_hash:
            record = by_hash.get(full_hash)
            if record is None:
                # The commit may exist but not be in the target-path date scan.
                meta_fmt = "%H%x1f%P%x1f%an%x1f%ae%x1f%aI%x1f%cI%x1f%s"
                raw = run_git(repo, ["show", "-s", f"--format={meta_fmt}", full_hash]).strip()
                parsed = parse_log_records(raw)
                if parsed:
                    record = parsed[0]
            if record:
                selected[full_hash] = (record, f"known commit: {reason}")

    for record in path_records:
        subject_lower = record["subject"].lower()
        matched = [term for term in RELEVANCE_TERMS if term in subject_lower]
        if matched:
            selected[record["full_hash"]] = (
                record,
                "subject match: " + ", ".join(matched),
            )

    commit_records: list[CommitRecord] = []
    missing: list[str] = []
    for prefix in KNOWN_COMMIT_PREFIXES:
        if not resolve_prefix(repo, prefix):
            missing.append(prefix)

    for full_hash, (record, reason) in selected.items():
        parents = record["parents"].split() if record["parents"] else []
        files = changed_files(repo, full_hash)
        patch = get_patch(repo, full_hash, parents)
        patch_name = f"{full_hash[:12]}_{safe_slug(record['subject'])}.patch" if patch else None
        patch_bytes = len(patch.encode("utf-8")) if patch else 0
        commit_records.append(CommitRecord(
            full_hash=full_hash,
            short_hash=full_hash[:8],
            parents=parents,
            author=record["author"],
            author_email=record["author_email"],
            authored_at=record["authored_at"],
            committed_at=record["committed_at"],
            subject=record["subject"],
            changed_files=files,
            target_file_changed=TARGET_FILE in files or bool(patch),
            relevance_reason=reason,
	    commit_type=classify_commit(record["subject"], parents),
            patch_file=patch_name,
            patch_bytes=patch_bytes,
        ))

    commit_records.sort(key=lambda item: (item.authored_at, item.full_hash))
    return commit_records, path_records, missing


def write_outputs(repo: Path, out_dir: Path) -> dict[str, object]:
    if not is_git_repository(repo):
        raise RuntimeError(
            f"Repository not found at: {repo}\n"
            "Run the git clone command first, or pass --repo with the correct path."
        )

    out_dir.mkdir(parents=True, exist_ok=True)
    patches_dir = out_dir / "patches"
    patches_dir.mkdir(parents=True, exist_ok=True)

    commit_records, path_records, missing = discover_records(repo)
    for record in commit_records:
        if record.patch_file:
            patch = get_patch(repo, record.full_hash, record.parents)
            (patches_dir / record.patch_file).write_text(patch, encoding="utf-8")

    records_json = [asdict(record) for record in commit_records]
    inventory = {
        "project": "From Discussion to Draft",
        "episode_id": "HTTP-EPISODE-001",
        "case_study": "HTTP Core issue #202 and split issue #258",
        "repository_path": str(repo.resolve()),
        "repository_head": run_git(repo, ["rev-parse", "HEAD"]).strip(),
        "target_file": TARGET_FILE,
        "date_window": {"since": SINCE, "before_exclusive": BEFORE},
        "generated_at_utc": datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z"),
        "commit_count_touching_target_file_in_window": len(path_records),
        "selected_commit_count": len(commit_records),
        "known_commit_prefixes_not_found": missing,
        "commits": records_json,
        "notes": [
            "This dossier is derived from the local Git clone; it does not call GitHub APIs.",
            "Author dates and committer dates are retained separately.",
            "Merge commits are compared against their first parent when a target-file patch is generated.",
            "A commit or textual diff is not, by itself, proof of issue resolution or consensus.",
            "The repository history does not contain GitHub issue comments or PR review comments; acquire those separately if needed.",
        ],
    }

    (out_dir / "commit_inventory.json").write_text(
        json.dumps(inventory, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )

    csv_path = out_dir / "commit_inventory.csv"
    with csv_path.open("w", newline="", encoding="utf-8-sig") as handle:
        writer = csv.DictWriter(handle, fieldnames=[
            "short_hash", "full_hash", "authored_at", "committed_at", "author",
            "subject", "commit_type", "parents", "target_file_changed", "changed_files",
            "relevance_reason", "patch_file", "patch_bytes",
        ])
        writer.writeheader()
        for record in commit_records:
            row = asdict(record)
            row["parents"] = " ".join(record.parents)
            row["changed_files"] = " | ".join(record.changed_files)
            writer.writerow({key: row.get(key) for key in writer.fieldnames})

    report_lines = [
        "# HTTP-EPISODE-001 — Local Git reconstruction dossier",
        "",
        f"- Repository: `{repo.resolve()}`",
        f"- HEAD: `{inventory['repository_head']}`",
        f"- Target file: `{TARGET_FILE}`",
        f"- Date window: {SINCE} to before {BEFORE}",
        f"- Commits touching target file in window: {len(path_records)}",
        f"- Selected commits: {len(commit_records)}",
        "",
        "> This report is generated from the local Git repository. It does not include GitHub issue comments, PR review comments, or mailing-list messages.",
        "> Commit dates are repository metadata; they should not be conflated with issue creation dates or PR merge timestamps.",
        "",
        "## Selected commit chronology",
        "",
        "| Author date | Commit | Author | Subject | Target XML patch |",
        "|---|---|---|---|---|",
    ]
    for record in commit_records:
        patch_label = record.patch_file if record.patch_file else "No target-file patch"
        subject = record.subject.replace("|", "\\|")
        author = record.author.replace("|", "\\|")
        report_lines.append(
            f"| {record.authored_at} | `{record.short_hash}` | {author} | {subject} | {patch_label} |"
        )

    report_lines.extend([
        "",
        "## Known commit checks",
        "",
    ])
    for prefix, description in KNOWN_COMMIT_PREFIXES.items():
        found = next((r for r in commit_records if r.short_hash.startswith(prefix)), None)
        status = f"FOUND — `{found.full_hash}`" if found else "NOT FOUND in selected records"
        report_lines.append(f"- `{prefix}` — {description}: {status}")

    report_lines.extend([
        "",
        "## Missing known commit prefixes",
        "",
        ", ".join(missing) if missing else "None",
        "",
        "## Interpretation cautions",
        "",
        "1. A commit message that mentions an issue is explicit documentary evidence of a reference, but not a complete account of the technical discussion.",
        "2. A textual diff shows what changed, not necessarily why the change was accepted.",
        "3. Issue closure, PR merge and publication are distinct events.",
        "4. The full episode still requires issue comments, PR reviews, meeting minutes and draft snapshots to be joined and checked.",
        "",
        "## Output files",
        "",
        "- `commit_inventory.json`: structured commit metadata and repository details.",
        "- `commit_inventory.csv`: spreadsheet-friendly chronology.",
        "- `patches/`: target-file diffs for selected commits.",
        "- `reconstruction_report.md`: this human-readable report.",
        "",
    ])
    (out_dir / "reconstruction_report.md").write_text("\n".join(report_lines), encoding="utf-8")

    return {
        "out_dir": str(out_dir.resolve()),
        "path_commit_count": len(path_records),
        "selected_commit_count": len(commit_records),
        "patch_count": sum(1 for record in commit_records if record.patch_file),
        "missing_known_prefixes": missing,
        "files": ["commit_inventory.json", "commit_inventory.csv", "reconstruction_report.md", "patches/"],
    }


def parse_args(argv: Iterable[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=DEFAULT_REPO, help="Path to the cloned http-core Git repository")
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT, help="Output directory for the reconstruction dossier")
    return parser.parse_args(argv)


def main(argv: Iterable[str] | None = None) -> int:
    args = parse_args(argv)
    try:
        summary = write_outputs(args.repo, args.out)
    except RuntimeError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    print("HTTP Core issue-episode Git dossier created.")
    print(f"Repository commits touching target XML in period: {summary['path_commit_count']}")
    print(f"Selected relevant commits: {summary['selected_commit_count']}")
    print(f"Patch files written: {summary['patch_count']}")
    if summary["missing_known_prefixes"]:
        print("Known commit prefixes not found: " + ", ".join(summary["missing_known_prefixes"]))
    print(f"Output: {summary['out_dir']}")
    print("Open reconstruction_report.md to inspect the chronology.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
