#!/usr/bin/env python3
"""Discover candidate HTTP Core specification-change episodes from local Git history.

Read-only with respect to the cloned repository. Uses only the Python standard
library. It inventories specification XML changes, identifies PR integration
merges and issue-linked commits, and produces a review queue. It does NOT decide
whether a change is normatively substantive; modal-keyword signals are heuristics.

Run from the thesis project root:
    python scripts/discover_http_core_episodes.py

Optional:
    python scripts/discover_http_core_episodes.py --repo path\to\repo
    python scripts/discover_http_core_episodes.py --output <output-folder>
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import subprocess
import sys
from collections import Counter, defaultdict
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable

SCRIPT_VERSION = "1.1.0"
OWNER = "httpwg"
REPO_NAME = "http-core"
DEFAULT_REPO = Path("data/raw/github/http-core/repo")
DEFAULT_OUTPUT = Path("data/processed/http_core/corpus_discovery/phase1")
TARGET_SPEC_RE = re.compile(r"^draft-ietf-httpbis-.*\.xml$", re.IGNORECASE)
PR_MERGE_RE = re.compile(r"(?i)\bmerge\s+pull\s+request\s+#(\d+)")
PR_URL_RE = re.compile(r"(?i)github\.com/httpwg/http-core/pull/(\d+)")
ISSUE_URL_RE = re.compile(r"(?i)github\.com/httpwg/http-core/issues/(\d+)")
FIXES_RE = re.compile(r"(?i)\b(?:fix(?:es|ed)?|close[sd]?|resolve[sd]?)\s+#(\d+)\b")
ISSUE_WORD_RE = re.compile(r"(?i)\bissue\s+#(\d+)\b")
HASH_REF_RE = re.compile(r"(?<![A-Za-z0-9_])#(\d{1,5})\b")
BCP14_RE = re.compile(r"\b(?:MUST\s+NOT|SHOULD\s+NOT|MUST|SHOULD|MAY|RECOMMENDED|NOT\s+RECOMMENDED|OPTIONAL)\b")
FORMAT_MARKER = "@@HTTP_EPISODE_COMMIT@@"
FIELD_SEP = "\x1f"
BODY_END = "\x1d"


@dataclass
class Commit:
    sha: str
    parents: list[str]
    author: str
    authored_at: str
    committed_at: str
    subject: str
    body: str
    xml_files: list[str]
    is_merge: bool
    commit_type: str
    possible_bcp14_keyword_change: bool = False

    @property
    def spec_xml_files(self) -> list[str]:
        return [p for p in self.xml_files if TARGET_SPEC_RE.match(Path(p).name)]


class GitError(RuntimeError):
    pass


def run_git(repo: Path, args: list[str], *, check: bool = True) -> str:
    command = ["git", "-C", str(repo), *args]
    result = subprocess.run(
        command, capture_output=True, text=True, encoding="utf-8", errors="replace"
    )
    if check and result.returncode != 0:
        raise GitError(
            f"Git command failed ({result.returncode}): {' '.join(command)}\n{result.stderr.strip()}"
        )
    return result.stdout


def is_git_repo(repo: Path) -> bool:
    result = subprocess.run(
        ["git", "-C", str(repo), "rev-parse", "--is-inside-work-tree"],
        capture_output=True, text=True, encoding="utf-8", errors="replace"
    )
    return result.returncode == 0 and result.stdout.strip() == "true"


def parse_issue_refs(text: str) -> list[int]:
    """Return issue-number candidates; generic #N references are deliberately broad.

    Pull-request identifiers are removed before the generic hash-reference pass so
    a merge subject such as "Merge pull request #123" is not misreported as issue #123.
    """
    numbers: set[int] = set()
    for regex in (ISSUE_URL_RE, FIXES_RE, ISSUE_WORD_RE):
        numbers.update(int(x) for x in regex.findall(text))
    without_pr_refs = PR_MERGE_RE.sub("", text)
    without_pr_refs = PR_URL_RE.sub("", without_pr_refs)
    # Generic references are candidate references, not verified issue links.
    numbers.update(int(x) for x in HASH_REF_RE.findall(without_pr_refs))
    return sorted(numbers)


def parse_pr_number(text: str) -> int | None:
    match = PR_MERGE_RE.search(text) or PR_URL_RE.search(text)
    return int(match.group(1)) if match else None


def classify_commit(subject: str, parent_count: int, pr_number: int | None) -> str:
    low = subject.strip().lower()
    if parent_count >= 2 and pr_number is not None:
        return "pr_integration_merge"
    if parent_count >= 2 and ("merge branch" in low or "merge remote-tracking branch" in low):
        return "upstream_sync_merge"
    if parent_count >= 2:
        return "other_merge"
    if re.match(r"(?i)^draft\s+\d+", subject.strip()):
        return "draft_snapshot"
    if "change note" in low or "change notes" in low:
        return "documentation_change"
    return "content_change"


def _parse_log_records(output: str) -> list[dict[str, Any]]:
    records: list[dict[str, Any]] = []
    chunks = output.split(FORMAT_MARKER)
    for chunk in chunks:
        if not chunk.strip():
            continue
        if BODY_END not in chunk:
            continue
        head, paths_text = chunk.split(BODY_END, 1)
        fields = head.split(FIELD_SEP, 6)
        if len(fields) != 7:
            continue
        # First field may contain a newline left by the preceding pretty-format record.
        sha = fields[0].strip().splitlines()[-1].strip()
        parents = fields[1].strip().split()
        author = fields[2].strip()
        authored_at = fields[3].strip()
        committed_at = fields[4].strip()
        subject = fields[5].strip()
        body = fields[6].strip()
        paths = sorted({line.strip() for line in paths_text.splitlines() if line.strip()})
        xml_files = [p for p in paths if p.lower().endswith(".xml")]
        if not sha or not xml_files:
            continue
        records.append({
            "sha": sha,
            "parents": parents,
            "author": author,
            "authored_at": authored_at,
            "committed_at": committed_at,
            "subject": subject,
            "body": body,
            "xml_files": xml_files,
        })
    return records


def scan_xml_commits(repo: Path) -> dict[str, dict[str, Any]]:
    """Inventory XML-changing commits in one Git process.

    ``--diff-merges=first-parent`` makes merge commits comparable to their
    first parent without launching one ``git diff`` subprocess per merge.
    This is substantially faster on repositories with long integration history.
    """
    fmt = (
        f"{FORMAT_MARKER}%H{FIELD_SEP}%P{FIELD_SEP}%an{FIELD_SEP}%aI"
        f"{FIELD_SEP}%cI{FIELD_SEP}%s{FIELD_SEP}%b{BODY_END}"
    )
    output = run_git(
        repo,
        [
            "log", "--all", "--full-history", "--no-renames",
            "--diff-merges=first-parent", f"--format={fmt}",
            "--name-only", "--", "*.xml",
        ],
    )
    parsed = _parse_log_records(output)
    return {r["sha"]: r for r in parsed}


def scan_bcp14_signal_commits(repo: Path) -> set[str]:
    """Find commits whose XML diff changes lines containing BCP 14 keywords.

    Git performs this search internally with ``-G``. We only collect commit
    IDs, not full patches. The result is a retrieval signal, not a normative
    change classification.
    """
    pattern = (
        r"(MUST[[:space:]]+NOT|SHOULD[[:space:]]+NOT|MUST|SHOULD|MAY|"
        r"RECOMMENDED|NOT[[:space:]]+RECOMMENDED|OPTIONAL)"
    )
    output = run_git(
        repo,
        [
            "log", "--all", "--full-history", "--diff-merges=first-parent",
            "--format=%H", "-G", pattern, "--", "draft-ietf-httpbis-*.xml",
        ],
    )
    return {line.strip() for line in output.splitlines() if re.fullmatch(r"[0-9a-fA-F]{40,64}", line.strip())}


def commit_patch(repo: Path, record: dict[str, Any]) -> str:
    parents = record["parents"]
    if parents:
        return run_git(repo, ["diff", "--no-ext-diff", "--no-renames", "--unified=0", parents[0], record["sha"], "--", *record["xml_files"]])
    return run_git(repo, ["show", "--format=", "--no-ext-diff", "--no-renames", "--unified=0", record["sha"], "--", *record["xml_files"]])


def modal_diff_signals(patch: str) -> tuple[list[str], list[str]]:
    added: set[str] = set()
    removed: set[str] = set()
    for line in patch.splitlines():
        if line.startswith("+++") or line.startswith("---"):
            continue
        if line.startswith("+"):
            added.update(BCP14_RE.findall(line[1:]))
        elif line.startswith("-"):
            removed.update(BCP14_RE.findall(line[1:]))
    return sorted(added), sorted(removed)


def build_inventory(repo: Path, bcp14_signal_shas: set[str] | None = None) -> list[Commit]:
    records = scan_xml_commits(repo)
    signals = bcp14_signal_shas or set()
    commits: list[Commit] = []
    for rec in records.values():
        pr_number = parse_pr_number(rec["subject"] + "\n" + rec["body"])
        commits.append(Commit(
            sha=rec["sha"], parents=rec["parents"], author=rec["author"],
            authored_at=rec["authored_at"], committed_at=rec["committed_at"],
            subject=rec["subject"], body=rec["body"], xml_files=rec["xml_files"],
            is_merge=len(rec["parents"]) >= 2,
            commit_type=classify_commit(rec["subject"], len(rec["parents"]), pr_number),
            # A root commit introduces an initial document; it has no prior
            # specification wording against which a normative change can be measured.
            possible_bcp14_keyword_change=(rec["sha"] in signals and bool(rec["parents"])),
        ))
    commits.sort(key=lambda c: (c.authored_at, c.sha))
    return commits


def build_episode_candidates(
    repo: Path, commits: list[Commit]
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """Build review candidates without materializing large patch files.

    Full diffs are intentionally deferred until a candidate episode is
    shortlisted. The census records changed paths, ancestry and keyword-change
    signals only.
    """
    by_sha = {c.sha: c for c in commits}
    pr_candidates: list[dict[str, Any]] = []
    issue_linked: list[dict[str, Any]] = []
    pr_merge_commits = [c for c in commits if c.commit_type == "pr_integration_merge"]

    for merge in pr_merge_commits:
        pr_num = parse_pr_number(merge.subject + "\n" + merge.body)
        parents = merge.parents
        if not pr_num or len(parents) < 2:
            continue
        first_parent, second_parent = parents[0], parents[1]
        branch_hashes = run_git(
            repo, ["rev-list", "--reverse", f"{first_parent}..{second_parent}"]
        ).split()
        branch_commits = [by_sha[h] for h in branch_hashes if h in by_sha]

        issue_refs: set[int] = set(parse_issue_refs(merge.subject + "\n" + merge.body))
        issue_ref_sources: list[str] = []
        for branch_commit in branch_commits:
            refs = parse_issue_refs(branch_commit.subject + "\n" + branch_commit.body)
            if refs:
                issue_refs.update(refs)
                issue_ref_sources.append(branch_commit.sha[:12])

        signal_commits = [c.sha[:12] for c in branch_commits if c.possible_bcp14_keyword_change]
        if merge.possible_bcp14_keyword_change:
            signal_commits.append(merge.sha[:12])
        changed_spec_files = merge.spec_xml_files
        branch_spec_commits = [c for c in branch_commits if c.spec_xml_files]
        pr_candidates.append({
            "candidate_id": f"PR{pr_num}-MERGE-{merge.sha[:8]}",
            "pr_number": pr_num,
            "merge_commit_sha": merge.sha,
            "merge_date_author": merge.authored_at,
            "merge_date_committer": merge.committed_at,
            "merge_subject": merge.subject,
            "first_parent": first_parent,
            "second_parent": second_parent,
            "issue_refs_candidate": ";".join(str(x) for x in sorted(issue_refs)),
            "issue_ref_source_commits": ";".join(issue_ref_sources),
            "changed_spec_files_net_merge": ";".join(changed_spec_files),
            "spec_commits_in_second_parent_ancestry": len(branch_spec_commits),
            "all_second_parent_ancestry_commits": len(branch_hashes),
            "possible_bcp14_keyword_change": bool(signal_commits),
            "bcp14_signal_commits": ";".join(signal_commits),
            "patch_analysis_status": "deferred_until_candidate_shortlisted",
            "candidate_status": "review_required" if changed_spec_files else "no_net_spec_xml_change_review_history",
            "interpretation_warning": (
                "Keyword-change signals are retrieval hints only. Full diffs and semantic interpretation "
                "are deferred until candidate review. First-parent file lists show the net integration change."
            ),
        })

    for commit in commits:
        if not commit.spec_xml_files:
            continue
        refs = parse_issue_refs(commit.subject + "\n" + commit.body)
        if not refs:
            continue
        for issue_num in refs:
            issue_linked.append({
                "issue_number_candidate": issue_num,
                "commit_sha": commit.sha,
                "author_date": commit.authored_at,
                "committer_date": commit.committed_at,
                "author": commit.author,
                "subject": commit.subject,
                "commit_type": commit.commit_type,
                "is_merge": commit.is_merge,
                "related_pr_number_candidate": parse_pr_number(commit.subject + "\n" + commit.body) or "",
                "spec_xml_files": ";".join(commit.spec_xml_files),
                "possible_bcp14_keyword_change": commit.possible_bcp14_keyword_change,
                "patch_analysis_status": "deferred_until_candidate_shortlisted",
                "candidate_link_type": "explicit_or_generic_reference_requires_review",
            })
    issue_linked.sort(key=lambda r: (r["issue_number_candidate"], r["author_date"], r["commit_sha"]))
    pr_candidates.sort(key=lambda r: (r["merge_date_author"], r["pr_number"], r["merge_commit_sha"]))
    return pr_candidates, issue_linked


def write_csv(path: Path, rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if not rows:
        path.write_text("", encoding="utf-8")
        return
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()), extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        json.dump(value, handle, ensure_ascii=False, indent=2)


def build_report(repo: Path, output_dir: Path, commits: list[Commit], pr_rows: list[dict[str, Any]], issue_rows: list[dict[str, Any]]) -> str:
    xml_counts: Counter[str] = Counter()
    date_bounds: dict[str, dict[str, str]] = {}
    for c in commits:
        for p in c.xml_files:
            xml_counts[p] += 1
            update_date_bounds(date_bounds, p, c.authored_at)
    spec_commits = [c for c in commits if c.spec_xml_files]
    commit_types = Counter(c.commit_type for c in spec_commits)
    net_pr_changes = sum(1 for r in pr_rows if r["changed_spec_files_net_merge"])
    bcp14_signal_count = sum(1 for c in spec_commits if c.possible_bcp14_keyword_change)
    current_head = run_git(repo, ["rev-parse", "HEAD"]).strip()
    lines = [
        "# HTTP Core corpus discovery — Phase 1 report", "",
        f"- Repository: `{repo.resolve()}`",
        f"- HEAD: `{current_head}`",
        f"- Generated at UTC: `{datetime.now(timezone.utc).isoformat()}`",
        f"- Discovery script version: `{SCRIPT_VERSION}`", "",
        "## Inventory summary", "",
        f"- Commits affecting any XML file: **{len(commits)}**",
        f"- Commits affecting likely HTTPbis specification XML (`draft-ietf-httpbis-*.xml`): **{len(spec_commits)}**",
        f"- XML paths observed historically: **{len(xml_counts)}**",
        f"- PR integration merge candidates: **{len(pr_rows)}**",
        f"- PR candidates with net specification-XML changes: **{net_pr_changes}**",
        f"- Specification commits with a possible BCP 14 keyword-change signal: **{bcp14_signal_count}**",
        f"- Issue-linked commit references requiring review: **{len(issue_rows)}**", "",
        "## Specification commit types (heuristic)", "",
    ]
    for k, v in sorted(commit_types.items()):
        lines.append(f"- `{k}`: {v}")
    lines += [
        "", "## Interpretation cautions", "",
        "1. This is a local Git-history census, not a complete record of standards deliberation.",
        "2. The `draft-ietf-httpbis-*.xml` filename rule is a discovery heuristic. Review `xml_file_inventory.csv` for other potentially relevant XML source files.",
        "3. PR merge candidates are identified from merge subjects/URLs and first-parent tree differences. Non-merge and squash-merge PRs may require separate discovery from commit references and GitHub metadata.",
        "4. Issue numbers extracted from generic `#N` patterns are candidate references, not verified issue links.",
        "5. BCP 14 keyword-change signals are identified with Git's native -G search. They are retrieval signals only and do not determine whether normative meaning changed.",
        "6. Full textual patches are deliberately not generated during this broad census. They are deferred until an episode is shortlisted, avoiding expensive full diffs for large merge commits.",
        "7. A merge's first-parent file list captures the net tree change at integration, not every intermediate proposal or review decision.",
        "8. Do not equate PR approval/merge, issue closure, a participant's report of meeting sentiment, or formal working-group consensus.",
        "", "## Output files", "",
        "- `xml_commit_inventory.csv` — commits that changed XML files, including likely specification XML.",
        "- `xml_file_inventory.csv` — XML paths and history coverage.",
        "- `pr_episode_candidates.csv` — PR integration merge candidates and issue-reference hints.",
        "- `issue_linked_commit_candidates.csv` — commits with issue-number references in messages.",
        "- `corpus_discovery.json` — machine-readable summary and source inventory.",
        "- `phase1_discovery_report.md` — this report.",
        "", "## Review guidance", "",
        "Start with `pr_episode_candidates.csv`, prioritizing rows with non-empty `changed_spec_files_net_merge`. Then inspect issue references and diffs before declaring an eligible episode. The script does not automatically select the final evaluation sample.",
    ]
    return "\n".join(lines) + "\n"


def datetime_sort_key(value: str) -> float:
    """Return a UTC timestamp for ISO-8601 Git dates, including explicit offsets."""
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
        if parsed.tzinfo is None:
            parsed = parsed.replace(tzinfo=timezone.utc)
        return parsed.astimezone(timezone.utc).timestamp()
    except (TypeError, ValueError, OverflowError):
        return float("inf")


def update_date_bounds(bounds: dict[str, dict[str, str]], path: str, authored_at: str) -> None:
    current = bounds.get(path)
    if current is None:
        bounds[path] = {"first": authored_at, "last": authored_at}
        return
    if datetime_sort_key(authored_at) < datetime_sort_key(current["first"]):
        current["first"] = authored_at
    if datetime_sort_key(authored_at) > datetime_sort_key(current["last"]):
        current["last"] = authored_at


def run_discovery(repo: Path, output_dir: Path) -> dict[str, Any]:
    if not is_git_repo(repo):
        raise RuntimeError(
            f"Git repository not found: {repo.resolve()}\n"
            "Clone httpwg/http-core first or pass --repo with the correct local path."
        )
    output_dir.mkdir(parents=True, exist_ok=True)
    print("[1/4] Scanning XML-changing commits in one Git history pass...", flush=True)
    # First build metadata inventory; the combined log handles merge diffs in
    # first-parent mode without per-merge subprocesses.
    commits = build_inventory(repo)
    print(f"      Found {len(commits)} XML-changing commits.", flush=True)
    print("[2/4] Detecting possible BCP 14 keyword-change commits...", flush=True)
    signal_shas = scan_bcp14_signal_commits(repo)
    for commit in commits:
        commit.possible_bcp14_keyword_change = commit.sha in signal_shas
    print(f"      Found {sum(c.possible_bcp14_keyword_change for c in commits)} keyword-change signals.", flush=True)
    print("[3/4] Building PR ancestry and issue-reference candidates (without full patches)...", flush=True)
    pr_rows, issue_rows = build_episode_candidates(repo, commits)
    print(f"      Found {len(pr_rows)} PR merge candidates and {len(issue_rows)} issue-linked references.", flush=True)

    commit_rows: list[dict[str, Any]] = []
    xml_counts: Counter[str] = Counter()
    date_bounds: dict[str, dict[str, str]] = {}
    for c in commits:
        spec_files = c.spec_xml_files
        for path in c.xml_files:
            xml_counts[path] += 1
            update_date_bounds(date_bounds, path, c.authored_at)
        commit_rows.append({
            "commit_sha": c.sha,
            "short_sha": c.sha[:8],
            "parents": " ".join(c.parents),
            "author": c.author,
            "author_date": c.authored_at,
            "committer_date": c.committed_at,
            "subject": c.subject,
            "commit_type": c.commit_type,
            "is_merge": c.is_merge,
            "pr_number_candidate": parse_pr_number(c.subject + "\n" + c.body) or "",
            "issue_refs_candidate": ";".join(str(x) for x in parse_issue_refs(c.subject + "\n" + c.body)),
            "xml_files": ";".join(c.xml_files),
            "likely_spec_xml_files": ";".join(spec_files),
            "possible_bcp14_keyword_change": c.possible_bcp14_keyword_change,
        })
    file_rows = [
        {"xml_path": p, "touching_commit_count": xml_counts[p],
         "first_author_date_seen": date_bounds[p]["first"], "last_author_date_seen": date_bounds[p]["last"],
         "likely_httpbis_spec_xml": bool(TARGET_SPEC_RE.match(Path(p).name))}
        for p in sorted(xml_counts)
    ]
    manifest = {
        "discovery_id": "HTTP-CORE-CORPUS-DISCOVERY-PHASE1",
        "repository": f"{OWNER}/{REPO_NAME}",
        "repo_path": str(repo.resolve()),
        "head": run_git(repo, ["rev-parse", "HEAD"]).strip(),
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "script_version": SCRIPT_VERSION,
        "commit_count_any_xml": len(commits),
        "commit_count_likely_spec_xml": sum(1 for c in commits if c.spec_xml_files),
        "historical_xml_path_count": len(xml_counts),
        "pr_merge_candidate_count": len(pr_rows),
        "pr_candidates_with_net_spec_xml_change": sum(1 for r in pr_rows if r["changed_spec_files_net_merge"]),
        "possible_bcp14_keyword_change_commit_count": sum(1 for c in commits if c.possible_bcp14_keyword_change),
        "issue_linked_commit_reference_count": len(issue_rows),
        "scope_rule": "basename matches draft-ietf-httpbis-*.xml for likely specification XML; all XML files are inventoried separately",
        "patch_policy": "Full patches deferred until episode candidates are shortlisted; Phase 1 uses first-parent path inventory and Git -G keyword signals.",
        "warning": "Discovery output is a candidate inventory requiring human review; no episode eligibility or normative effect is automatically asserted.",
    }
    print("[4/4] Writing discovery inventories and report...", flush=True)
    write_csv(output_dir / "xml_commit_inventory.csv", commit_rows)
    write_csv(output_dir / "xml_file_inventory.csv", file_rows)
    write_csv(output_dir / "pr_episode_candidates.csv", pr_rows)
    write_csv(output_dir / "issue_linked_commit_candidates.csv", issue_rows)
    write_json(output_dir / "corpus_discovery.json", {
        "manifest": manifest,
        "xml_commit_inventory": commit_rows,
        "xml_file_inventory": file_rows,
        "pr_episode_candidates": pr_rows,
        "issue_linked_commit_candidates": issue_rows,
    })
    (output_dir / "phase1_discovery_report.md").write_text(
        build_report(repo, output_dir, commits, pr_rows, issue_rows), encoding="utf-8"
    )
    return manifest


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=DEFAULT_REPO, help="Path to local http-core Git clone")
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT, help="Output directory for discovery inventory")
    args = parser.parse_args(argv)
    try:
        manifest = run_discovery(args.repo, args.output)
    except (RuntimeError, GitError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    print("HTTP Core corpus discovery complete.")
    print(f"Commits affecting XML: {manifest['commit_count_any_xml']}")
    print(f"Commits affecting likely HTTPbis specification XML: {manifest['commit_count_likely_spec_xml']}")
    print(f"Historical XML paths: {manifest['historical_xml_path_count']}")
    print(f"PR integration merge candidates: {manifest['pr_merge_candidate_count']}")
    print(f"PR candidates with net specification XML changes: {manifest['pr_candidates_with_net_spec_xml_change']}")
    print(f"Issue-linked commit references: {manifest['issue_linked_commit_reference_count']}")
    print(f"Output: {args.output.resolve()}")
    print("Review phase1_discovery_report.md and pr_episode_candidates.csv.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
