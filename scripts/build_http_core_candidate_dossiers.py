#!/usr/bin/env python3
"""Build detailed, reproducible evidence dossiers for a Phase 1.5 review batch.

The script is read-only with respect to the Git repository. It writes outputs to
an independent Phase 1.6 directory under data/processed.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import subprocess
import sys
import zipfile
from collections import Counter
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable

SCRIPT_VERSION = "1.0.1"
FIELD_SEP = "\x1f"

BCP14_TERMS = [
    "MUST NOT", "SHOULD NOT", "NOT RECOMMENDED", "NOT REQUIRED",
    "MUST", "SHOULD", "RECOMMENDED", "REQUIRED", "SHALL NOT",
    "SHALL", "MAY", "OPTIONAL",
]
BCP14_REGEX = re.compile(
    r"(?<![A-Z])(?:MUST NOT|SHOULD NOT|NOT RECOMMENDED|NOT REQUIRED|"
    r"SHALL NOT|RECOMMENDED|REQUIRED|OPTIONAL|MUST|SHOULD|SHALL|MAY)(?![A-Z])"
)
ISSUE_NUMBER_REGEX = re.compile(r"(?<![A-Za-z0-9])#(\d{1,6})\b")
ISSUE_URL_REGEX = re.compile(r"issues/(\d{1,6})\b", re.IGNORECASE)

REQUIRED_COLUMNS = {
    "candidate_id", "pr_number", "merge_commit_sha", "merge_subject",
    "first_parent", "second_parent", "changed_spec_files_net_merge", "pr_url",
}

@dataclass
class GitResult:
    stdout: bytes
    stderr: str
    returncode: int


def run_git(repo: Path, args: list[str], timeout: int = 180) -> GitResult:
    command = ["git", "-C", str(repo), *args]
    try:
        proc = subprocess.run(
            command,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=timeout,
            check=False,
        )
    except subprocess.TimeoutExpired as exc:
        raise RuntimeError(
            f"Git command timed out after {timeout}s: git -C {repo} {' '.join(args)}"
        ) from exc
    except FileNotFoundError as exc:
        raise RuntimeError("Git executable was not found. Install Git and ensure git is on PATH.") from exc
    stderr = proc.stderr.decode("utf-8", errors="replace")
    return GitResult(proc.stdout, stderr, proc.returncode)


def git_text(repo: Path, args: list[str], timeout: int = 180) -> str:
    result = run_git(repo, args, timeout=timeout)
    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip() or f"Git command failed: {' '.join(args)}")
    return result.stdout.decode("utf-8", errors="replace")


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def read_csv(path: Path) -> tuple[list[dict[str, str]], list[str]]:
    if not path.is_file():
        raise FileNotFoundError(f"Review-batch CSV not found: {path}")
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        fields = reader.fieldnames or []
        missing = REQUIRED_COLUMNS - set(fields)
        if missing:
            raise ValueError(f"Review-batch CSV is missing required columns: {', '.join(sorted(missing))}")
        rows = list(reader)
    return rows, fields


def split_files(value: str) -> list[str]:
    files = [part.strip().replace("\\", "/") for part in (value or "").split(";") if part.strip()]
    # Keep only paths that look like XML spec source files. This is a safeguard
    # against malformed input CSV values, not a normative classification.
    return [p for p in files if p.lower().endswith(".xml")]


def split_hashes(value: str) -> list[str]:
    return [part.strip() for part in (value or "").split(";") if part.strip()]


def parse_log_records(text: str) -> list[dict[str, str]]:
    records: list[dict[str, str]] = []
    for line in text.splitlines():
        if not line.strip():
            continue
        parts = line.split(FIELD_SEP, 5)
        if len(parts) != 6:
            continue
        sha, parents, authored, committed, author, subject = parts
        records.append({
            "sha": sha,
            "parents": parents,
            "authored_at": authored,
            "committed_at": committed,
            "author": author,
            "subject": subject,
        })
    return records


def get_ancestry_logs(repo: Path, row: dict[str, str], files: list[str]) -> tuple[list[dict[str, str]], list[dict[str, str]]]:
    second_parent = row["second_parent"].strip()
    first_parent = row["first_parent"].strip()
    if not second_parent or not first_parent:
        return [], []
    fmt = f"%H{FIELD_SEP}%P{FIELD_SEP}%aI{FIELD_SEP}%cI{FIELD_SEP}%an{FIELD_SEP}%s"
    all_text = git_text(repo, ["log", "--topo-order", f"--format={fmt}", second_parent, f"^{first_parent}"])
    all_records = parse_log_records(all_text)
    spec_records: list[dict[str, str]] = []
    if files:
        spec_text = git_text(
            repo,
            ["log", "--full-history", "--topo-order", f"--format={fmt}", second_parent, f"^{first_parent}", "--", *files],
        )
        spec_records = parse_log_records(spec_text)
    return all_records, spec_records


def extract_issue_hints(row: dict[str, str], ancestry: list[dict[str, str]], patch_text: str) -> list[dict[str, str]]:
    hints: dict[str, dict[str, str]] = {}
    def add(number: str, source: str, detail: str = "") -> None:
        if number == str(row.get("pr_number", "")):
            return
        existing = hints.get(number)
        if existing:
            existing["source"] = ";".join(sorted(set(existing["source"].split(";") + [source])))
            if detail and detail not in existing["detail"]:
                existing["detail"] = (existing["detail"] + " | " + detail).strip(" |")
        else:
            hints[number] = {"issue_number": number, "source": source, "detail": detail}
    for number in split_hashes(row.get("issue_refs_candidate", "")):
        add(number, "phase1_5_candidate_hint")
    for rec in ancestry:
        for number in ISSUE_NUMBER_REGEX.findall(rec.get("subject", "")):
            add(number, "ancestry_commit_subject", rec.get("subject", ""))
        for number in ISSUE_URL_REGEX.findall(rec.get("subject", "")):
            add(number, "ancestry_commit_subject_url", rec.get("subject", ""))
    for number in ISSUE_URL_REGEX.findall(patch_text):
        add(number, "net_patch_url")
    return [hints[k] for k in sorted(hints, key=lambda x: int(x))]


def keyword_counts(lines: Iterable[str]) -> dict[str, int]:
    counts: Counter[str] = Counter()
    for line in lines:
        for term in BCP14_REGEX.findall(line):
            counts[term] += 1
    return dict(sorted(counts.items()))


def extract_changed_lines(patch_text: str) -> tuple[list[str], list[str]]:
    added: list[str] = []
    removed: list[str] = []
    for line in patch_text.splitlines():
        if line.startswith("+++") or line.startswith("---"):
            continue
        if line.startswith("+"):
            added.append(line[1:])
        elif line.startswith("-"):
            removed.append(line[1:])
    return added, removed


def extract_patch_sections(patch_text: str) -> list[dict[str, Any]]:
    sections: list[dict[str, Any]] = []
    current_file: str | None = None
    current_hunk: list[str] = []
    current_header: str | None = None

    def flush_hunk() -> None:
        nonlocal current_hunk, current_header
        if current_file and current_header is not None:
            changed = [ln for ln in current_hunk if ln.startswith(("+", "-")) and not ln.startswith(("+++", "---"))]
            sections.append({
                "file": current_file,
                "hunk_header": current_header,
                "patch_lines": list(current_hunk),
                "added_lines": [x[1:] for x in changed if x.startswith("+")],
                "removed_lines": [x[1:] for x in changed if x.startswith("-")],
            })
        current_hunk = []
        current_header = None

    for line in patch_text.splitlines():
        if line.startswith("diff --git "):
            flush_hunk()
            parts = line.split(" b/", 1)
            current_file = parts[1] if len(parts) == 2 else line
        elif line.startswith("@@"):
            flush_hunk()
            current_header = line
        elif current_header is not None:
            current_hunk.append(line)
    flush_hunk()
    return sections


def write_csv(path: Path, rows: list[dict[str, Any]], fieldnames: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        for row in rows:
            writer.writerow({k: row.get(k, "") for k in fieldnames})


def make_dossier_markdown(metadata: dict[str, Any], sections: list[dict[str, Any]], patch_file: str) -> str:
    lines = [
        f"# {metadata['candidate_id']} — PR #{metadata['pr_number']}",
        "",
        "> Screening dossier only. This document does not establish that a normative change occurred.",
        "> Inspect the complete patch and original discussion before making inclusion or change-type decisions.",
        "",
        "## Pull request metadata",
        "",
        f"- PR: [{metadata['pr_url']}]({metadata['pr_url']})",
        f"- Merge commit: `{metadata['merge_commit_sha']}`",
        f"- Merge date (author): `{metadata.get('merge_date_author', '')}`",
        f"- Merge subject: {metadata['merge_subject']}",
        f"- First parent: `{metadata['first_parent']}`",
        f"- Second parent: `{metadata['second_parent']}`",
        f"- Specification files: {', '.join(metadata['spec_files'])}",
        f"- Issue-reference hints: {', '.join(x['issue_number'] for x in metadata['issue_hints']) or 'None detected'}",
        f"- Full net patch: `{patch_file}`",
        f"- Patch size: {metadata['patch_bytes']} bytes",
        f"- Patch SHA-256: `{metadata['patch_sha256']}`",
        "",
        "## Retrieval signals (not semantic labels)",
        "",
        f"- Evidence tier: `{metadata.get('evidence_tier', '')}`",
        f"- Review priority: `{metadata.get('review_priority', '')}`",
        f"- Triage score: `{metadata.get('triage_score', '')}`",
        f"- Candidate BCP 14 signal: `{metadata.get('possible_bcp14_keyword_change', '')}`",
        f"- Added BCP 14 terms in net diff: `{json.dumps(metadata['added_bcp14_terms'], ensure_ascii=False)}`",
        f"- Removed BCP 14 terms in net diff: `{json.dumps(metadata['removed_bcp14_terms'], ensure_ascii=False)}`",
        "",
        "## Ancestry summary",
        "",
        f"- All second-parent ancestry commits: {metadata['all_ancestry_commit_count']}",
        f"- Ancestry commits touching the listed specification files: {metadata['spec_ancestry_commit_count']}",
        "",
        "| Commit | Author date | Author | Subject |",
        "|---|---|---|---|",
    ]
    for rec in metadata["spec_ancestry_commits"]:
        subject = rec["subject"].replace("|", "\\|")
        author = rec["author"].replace("|", "\\|")
        lines.append(f"| `{rec['sha'][:12]}` | {rec['authored_at']} | {author} | {subject} |")
    if not metadata["spec_ancestry_commits"]:
        lines.append("| — | — | — | No specification-file ancestry commits returned |")
    lines += ["", "## Issue-reference hints", "", "These are unverified retrieval hints, not confirmed issue links.", ""]
    if metadata["issue_hints"]:
        lines += ["| Issue | Detected in | Detail |", "|---|---|---|"]
        for hint in metadata["issue_hints"]:
            detail = hint["detail"].replace("|", "\\|")
            lines.append(f"| #{hint['issue_number']} | {hint['source']} | {detail} |")
    else:
        lines.append("No issue-number hints detected.")
    lines += ["", "## Changed XML sections (with surrounding context)", ""]
    if sections:
        for idx, section in enumerate(sections, 1):
            lines.append(f"### Section {idx}: `{section['file']}` — `{section['hunk_header']}`")
            lines.append("")
            lines.append("```diff")
            lines.extend(section["patch_lines"])
            lines.append("```")
            lines.append("")
    else:
        lines.append("No parseable diff hunks were found. Inspect the patch file and triage error report.")
    lines += [
        "## Reviewer decision (complete separately)",
        "",
        "- Include as an eligible episode? `not_reviewed`",
        "- Human-assessed change type: `not_reviewed`",
        "- Is there a substantive normative proposition change? `not_reviewed`",
        "- Is discussion evidence sufficient? `not_reviewed`",
        "- Reviewer rationale: `not_reviewed`",
        "",
        "## Interpretation safeguards",
        "",
        "1. Uppercase BCP 14 keyword changes are retrieval signals, not proof of changed normative meaning.",
        "2. A PR integration diff is the net first-parent change; it does not show all intermediate proposals or review decisions.",
        "3. Issue references are hints and must be opened and verified.",
        "4. A PR merge or approval is not, by itself, proof of working-group consensus.",
        "5. Editorial changes, document snapshots, and registry updates should not be mislabeled as normative changes.",
        "",
    ]
    return "\n".join(lines)


def safe_pr_dir(pr_number: str) -> str:
    return f"PR{re.sub(r'[^0-9A-Za-z_-]', '', str(pr_number))}"


def process_candidate(repo: Path, row: dict[str, str], out_root: Path, evidence_map: dict[str, dict[str, Any]], timeout: int, max_patch_mb: int) -> dict[str, Any]:
    candidate_id = row["candidate_id"]
    pr_dir = out_root / "dossiers" / safe_pr_dir(row["pr_number"])
    pr_dir.mkdir(parents=True, exist_ok=True)
    files = split_files(row.get("changed_spec_files_net_merge", ""))
    if not files:
        raise RuntimeError("No specification XML paths listed in changed_spec_files_net_merge")
    merge_sha = row["merge_commit_sha"].strip()
    first_parent = row["first_parent"].strip()

    patch_result = run_git(
        repo,
        ["diff", "--no-ext-diff", "--no-renames", "--no-color", "--unified=8", first_parent, merge_sha, "--", *files],
        timeout=timeout,
    )
    if patch_result.returncode != 0:
        raise RuntimeError(patch_result.stderr.strip() or "git diff returned a non-zero exit code")
    patch_bytes = patch_result.stdout
    max_bytes = max_patch_mb * 1024 * 1024
    if len(patch_bytes) > max_bytes:
        raise RuntimeError(f"Patch is {len(patch_bytes)} bytes, exceeding safety limit of {max_patch_mb} MB; no patch saved")
    patch_file = "net_merge.patch"
    (pr_dir / patch_file).write_bytes(patch_bytes)
    patch_text = patch_bytes.decode("utf-8", errors="replace")

    ancestry_all, ancestry_spec = get_ancestry_logs(repo, row, files)
    added, removed = extract_changed_lines(patch_text)
    added_terms = keyword_counts(added)
    removed_terms = keyword_counts(removed)
    sections = extract_patch_sections(patch_text)
    issue_hints = extract_issue_hints(row, ancestry_all, patch_text)
    prior_evidence = evidence_map.get(candidate_id, {})

    signal_prefixes = set(split_hashes(row.get("bcp14_signal_commits", "")))
    ancestry_all_with_signal = []
    for rec in ancestry_all:
        rec_copy = dict(rec)
        rec_copy["bcp14_signal_match"] = any(rec["sha"].startswith(p) or p.startswith(rec["sha"]) for p in signal_prefixes)
        ancestry_all_with_signal.append(rec_copy)

    patch_sha = sha256_bytes(patch_bytes)
    metadata: dict[str, Any] = {
        "candidate_id": candidate_id,
        "pr_number": row["pr_number"],
        "pr_url": row["pr_url"],
        "merge_commit_sha": merge_sha,
        "merge_date_author": row.get("merge_date_author", ""),
        "merge_date_committer": row.get("merge_date_committer", ""),
        "merge_subject": row["merge_subject"],
        "first_parent": first_parent,
        "second_parent": row["second_parent"],
        "spec_files": files,
        "patch_file": patch_file,
        "patch_bytes": len(patch_bytes),
        "patch_sha256": patch_sha,
        "patch_hunk_count": len(sections),
        "added_line_count": len(added),
        "removed_line_count": len(removed),
        "added_bcp14_terms": added_terms,
        "removed_bcp14_terms": removed_terms,
        "issue_hints": issue_hints,
        "all_ancestry_commit_count": len(ancestry_all),
        "spec_ancestry_commit_count": len(ancestry_spec),
        "spec_ancestry_commits": ancestry_spec,
        "all_ancestry_commits": ancestry_all_with_signal,
        "possible_bcp14_keyword_change": row.get("possible_bcp14_keyword_change", ""),
        "bcp14_signal_commits": split_hashes(row.get("bcp14_signal_commits", "")),
        "evidence_tier": row.get("evidence_tier", ""),
        "review_priority": row.get("review_priority", ""),
        "triage_score": row.get("triage_score", ""),
        "triage_reasons": row.get("triage_reasons", ""),
        "phase1_5_evidence_record": prior_evidence,
        "phase1_5_candidate_record": row,
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "dossier_script_version": SCRIPT_VERSION,
        "interpretation_warning": "Retrieval and documentary evidence only; human review is required before normative-change classification.",
    }

    (pr_dir / "metadata.json").write_text(json.dumps(metadata, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    section_lines = [f"# Changed XML sections — {candidate_id}", "", f"Full patch: `{patch_file}`", ""]
    if sections:
        for idx, section in enumerate(sections, 1):
            section_lines.extend([
                f"## Section {idx}: `{section['file']}` — `{section['hunk_header']}`",
                "", "```diff", *section["patch_lines"], "```", "",
            ])
    else:
        section_lines.append("No parseable diff hunks were found.")
    (pr_dir / "changed_sections.md").write_text("\n".join(section_lines) + "\n", encoding="utf-8")
    (pr_dir / "README.md").write_text(make_dossier_markdown(metadata, sections, patch_file), encoding="utf-8")
    write_csv(pr_dir / "ancestry_commits_all.csv", ancestry_all_with_signal,
              ["sha", "parents", "authored_at", "committed_at", "author", "subject", "bcp14_signal_match"])
    write_csv(pr_dir / "ancestry_commits_spec_files.csv", ancestry_spec,
              ["sha", "parents", "authored_at", "committed_at", "author", "subject"])

    return {
        "candidate_id": candidate_id,
        "pr_number": row["pr_number"],
        "pr_url": row["pr_url"],
        "merge_commit_sha": merge_sha,
        "merge_date_author": row.get("merge_date_author", ""),
        "merge_subject": row["merge_subject"],
        "changed_spec_files_net_merge": row.get("changed_spec_files_net_merge", ""),
        "issue_refs_candidate": row.get("issue_refs_candidate", ""),
        "possible_bcp14_keyword_change": row.get("possible_bcp14_keyword_change", ""),
        "bcp14_signal_commits": row.get("bcp14_signal_commits", ""),
        "triage_score": row.get("triage_score", ""),
        "triage_reasons": row.get("triage_reasons", ""),
        "screening_stratum": row.get("screening_stratum", ""),
        "dossier_path": str(pr_dir),
        "patch_file": str(pr_dir / patch_file),
        "patch_bytes": len(patch_bytes),
        "patch_sha256": patch_sha,
        "patch_hunk_count": len(sections),
        "added_line_count": len(added),
        "removed_line_count": len(removed),
        "added_bcp14_terms": ";".join(added_terms),
        "removed_bcp14_terms": ";".join(removed_terms),
        "spec_ancestry_commit_count": len(ancestry_spec),
        "all_ancestry_commit_count": len(ancestry_all),
        "issue_hints": ";".join(x["issue_number"] for x in issue_hints),
        "evidence_tier": row.get("evidence_tier", ""),
        "review_priority": row.get("review_priority", ""),
        "diff_status": "ok",
        "error": "",
    }


def load_evidence_map(path: Path | None) -> dict[str, dict[str, Any]]:
    mapping: dict[str, dict[str, Any]] = {}
    if not path or not path.is_file():
        return mapping
    with path.open("r", encoding="utf-8") as handle:
        for line in handle:
            if not line.strip():
                continue
            try:
                item = json.loads(line)
                cid = item.get("candidate_id")
                if cid:
                    mapping[cid] = item
            except json.JSONDecodeError:
                continue
    return mapping


def build_review_template(rows: list[dict[str, str]]) -> list[dict[str, Any]]:
    output = []
    for row in rows:
        output.append({
            "candidate_id": row.get("candidate_id", ""),
            "pr_number": row.get("pr_number", ""),
            "pr_url": row.get("pr_url", ""),
            "review_decision": "not_reviewed",
            "normative_change_present": "not_reviewed",
            "change_type": "not_reviewed",
            "discussion_evidence_sufficient": "not_reviewed",
            "issue_reference_verified": "not_reviewed",
            "reviewer": "",
            "decision_rationale": "",
            "notes": "",
        })
    return output


def write_report(out_root: Path, input_count: int, success: list[dict[str, Any]], errors: list[dict[str, Any]], elapsed: float) -> None:
    total_patch_bytes = sum(int(r.get("patch_bytes", 0)) for r in success)
    lines = [
        "# HTTP Core candidate evidence dossiers — Phase 1.6",
        "",
        f"- Generated at UTC: {datetime.now(timezone.utc).isoformat()}",
        f"- Script version: {SCRIPT_VERSION}",
        f"- Review-batch candidates: {input_count}",
        f"- Dossiers generated successfully: {len(success)}",
        f"- Candidate dossier errors: {len(errors)}",
        f"- Total patch bytes written: {total_patch_bytes}",
        f"- Runtime seconds: {elapsed:.1f}",
        "",
        "## Interpretation safeguards",
        "",
        "1. These dossiers preserve first-parent net integration patches and ancestry metadata.",
        "2. They are evidence packages, not normative-change classifications.",
        "3. A changed BCP 14 term is a retrieval signal, not proof of a change in normative meaning.",
        "4. Issue-number references are unverified hints until checked against the source repository.",
        "5. PR merge/approval must not be equated with formal working-group consensus.",
        "6. A net PR patch may not reveal intermediate revisions or all review discussion.",
        "",
        "## Dossiers generated",
        "",
        "| PR | Candidate | Patch bytes | Hunks | Ancestry XML commits | Issue hints | Status |",
        "|---:|---|---:|---:|---:|---|---|",
    ]
    for r in success:
        lines.append(f"| {r['pr_number']} | `{r['candidate_id']}` | {r['patch_bytes']} | {r['patch_hunk_count']} | {r['spec_ancestry_commit_count']} | {r['issue_hints']} | {r['diff_status']} |")
    if errors:
        lines += ["", "## Errors", "", "| PR | Candidate | Error |", "|---:|---|---|"]
        for err in errors:
            error_text = str(err.get("error", "")).replace("|", "\\|")
            lines.append(f"| {err.get('pr_number','')} | `{err.get('candidate_id','')}` | {error_text} |")
    lines += ["", "## Files", "", "- `dossiers/PR<n>/net_merge.patch` — complete first-parent net XML patch for each successful dossier.", "- `dossiers/PR<n>/changed_sections.md` — changed hunks with surrounding context.", "- `dossiers/PR<n>/ancestry_commits_all.csv` — commits in PR branch ancestry relative to first parent.", "- `dossiers/PR<n>/ancestry_commits_spec_files.csv` — ancestry commits touching listed XML files.", "- `candidate_screening_index.csv` — compact index of generated dossiers.", "- `screening_decisions_template.csv` — blank human-screening decision sheet.", "- `phase1_6_manifest.json` — run metadata and hashes.", "- `phase1_6_errors.csv` — candidates that could not be processed.", ""]
    (out_root / "phase1_6_report.md").write_text("\n".join(lines), encoding="utf-8")


def run(root: Path, repo_arg: Path | None, input_arg: Path | None, output_arg: Path | None,
        evidence_arg: Path | None, timeout: int, max_patch_mb: int, force: bool) -> int:
    repo = (repo_arg or (root / "data/raw/github/http-core/repo")).resolve()
    input_csv = (input_arg or (root / "data/processed/http_core/corpus_discovery/phase1_5/review_batch.csv")).resolve()
    evidence_jsonl = (evidence_arg or (input_csv.parent / "candidate_evidence.jsonl")).resolve()
    out_root = (output_arg or (root / "data/processed/http_core/corpus_discovery/phase1_6")).resolve()

    if not (repo / ".git").exists() and not (repo / "HEAD").exists():
        raise RuntimeError(f"Git repository not found: {repo}")
    if out_root.exists() and any(out_root.iterdir()) and not force:
        raise RuntimeError(f"Output directory is not empty: {out_root}. Use --force to rebuild it, or choose --output.")
    out_root.mkdir(parents=True, exist_ok=True)

    rows, input_fields = read_csv(input_csv)
    evidence_map = load_evidence_map(evidence_jsonl)
    total = len(rows)
    started = datetime.now(timezone.utc)
    successes: list[dict[str, Any]] = []
    errors: list[dict[str, Any]] = []

    print(f"Phase 1.6 candidate dossier generation — {total} candidates")
    print(f"Repository: {repo}")
    print(f"Review batch: {input_csv}")
    print(f"Output: {out_root}")
    for idx, row in enumerate(rows, 1):
        label = f"PR #{row.get('pr_number','?')} ({row.get('candidate_id','')})"
        print(f"[{idx}/{total}] Building {label} ...", flush=True)
        try:
            result = process_candidate(repo, row, out_root, evidence_map, timeout, max_patch_mb)
            successes.append(result)
            print(f"      OK — {result['patch_bytes']:,} patch bytes; {result['patch_hunk_count']} hunks; {result['spec_ancestry_commit_count']} XML ancestry commits", flush=True)
        except Exception as exc:
            errors.append({"candidate_id": row.get("candidate_id", ""), "pr_number": row.get("pr_number", ""), "error": str(exc)})
            print(f"      ERROR — {exc}", flush=True)

    index_fields = [
        "candidate_id", "pr_number", "pr_url", "merge_commit_sha", "merge_date_author", "merge_subject",
        "changed_spec_files_net_merge", "issue_refs_candidate", "possible_bcp14_keyword_change", "bcp14_signal_commits",
        "triage_score", "triage_reasons", "screening_stratum", "dossier_path", "patch_file", "patch_bytes",
        "patch_sha256", "patch_hunk_count", "added_line_count", "removed_line_count", "added_bcp14_terms",
        "removed_bcp14_terms", "spec_ancestry_commit_count", "all_ancestry_commit_count", "issue_hints",
        "evidence_tier", "review_priority", "diff_status", "error",
    ]
    write_csv(out_root / "candidate_screening_index.csv", successes, index_fields)
    write_csv(out_root / "screening_decisions_template.csv", build_review_template(rows), [
        "candidate_id", "pr_number", "pr_url", "review_decision", "normative_change_present", "change_type",
        "discussion_evidence_sufficient", "issue_reference_verified", "reviewer", "decision_rationale", "notes",
    ])
    write_csv(out_root / "phase1_6_errors.csv", errors, ["candidate_id", "pr_number", "error"])

    manifest = {
        "phase": "1.6_candidate_evidence_dossiers",
        "script_version": SCRIPT_VERSION,
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "repository_path": str(repo),
        "input_review_batch": str(input_csv),
        "candidate_evidence_jsonl": str(evidence_jsonl) if evidence_jsonl.exists() else None,
        "candidate_count": total,
        "dossiers_generated": len(successes),
        "candidate_errors": len(errors),
        "max_patch_mb": max_patch_mb,
        "diff_context_lines": 8,
        "read_only_repository": True,
        "output_files": ["candidate_screening_index.csv", "screening_decisions_template.csv", "phase1_6_report.md", "phase1_6_manifest.json", "phase1_6_errors.csv", "phase1_6_review_bundle.zip", "dossiers/"],
        "input_review_batch_sha256": sha256_bytes(input_csv.read_bytes()),
        "candidate_evidence_sha256": sha256_bytes(evidence_jsonl.read_bytes()) if evidence_jsonl.is_file() else None,
        "patch_sha256": {r["candidate_id"]: r["patch_sha256"] for r in successes},
    }
    (out_root / "phase1_6_manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    elapsed = (datetime.now(timezone.utc) - started).total_seconds()
    write_report(out_root, total, successes, errors, elapsed)
    bundle_path = out_root / "phase1_6_review_bundle.zip"
    with zipfile.ZipFile(bundle_path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as archive:
        for path in sorted(out_root.rglob("*")):
            if path.is_file() and path != bundle_path:
                archive.write(path, path.relative_to(out_root))
    print("\nPhase 1.6 dossier generation complete.")
    print(f"Dossiers generated: {len(successes)}/{total}")
    print(f"Errors: {len(errors)}")
    print(f"Output: {out_root}")
    print(f"Review bundle: {bundle_path}")
    print("Open phase1_6_report.md and candidate_screening_index.csv to review the results.")
    return 0 if not errors else 2


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1], help="Project root (default: parent of scripts/)")
    parser.add_argument("--repo", type=Path, help="Override local Git repository path")
    parser.add_argument("--input", type=Path, help="Override Phase 1.5 review_batch.csv")
    parser.add_argument("--evidence", type=Path, help="Override Phase 1.5 candidate_evidence.jsonl")
    parser.add_argument("--output", type=Path, help="Override Phase 1.6 output directory")
    parser.add_argument("--timeout", type=int, default=180, help="Timeout per Git operation in seconds (default: 180)")
    parser.add_argument("--max-patch-mb", type=int, default=25, help="Safety limit for one PR patch (default: 25 MB)")
    parser.add_argument("--force", action="store_true", help="Allow rebuilding a non-empty output directory")
    args = parser.parse_args(argv)
    try:
        return run(args.root.resolve(), args.repo, args.input, args.output, args.evidence,
                   args.timeout, args.max_patch_mb, args.force)
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())
