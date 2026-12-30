#!/usr/bin/env python3
"""Phase 1.5: rank HTTP Core PR candidates using bounded, evidence-preserving Git diffs.

This script does NOT decide whether a specification change is normative. It generates
retrieval signals and review packets for human screening.
"""
from __future__ import annotations

import argparse
import csv
import json
import random
import re
import subprocess
import sys
import time
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

VERSION = "1.0.0"
DEFAULT_INPUT = Path("data/processed/http_core/corpus_discovery/phase1/pr_episode_candidates.csv")
DEFAULT_REPO = Path("data/raw/github/http-core/repo")
DEFAULT_OUTPUT = Path("data/processed/http_core/corpus_discovery/phase1_5")

# Uppercase BCP 14 terms are retrieval signals, not a normative-change classifier.
MODAL_RE = re.compile(
    r"(?<![A-Z0-9_])(?:MUST\s+NOT|SHOULD\s+NOT|SHALL\s+NOT|NOT\s+RECOMMENDED|"
    r"MUST|SHOULD|SHALL|REQUIRED|RECOMMENDED|MAY|OPTIONAL)(?![A-Z0-9_])"
)
SCOPE_RE = re.compile(
    r"(?i)(?<![A-Za-z0-9_])(?:only|unless|except|if|when|where|any|all|each|every|"
    r"client|server|proxy|intermediary|origin|recipient|target|resource|request|"
    r"response|body|payload|representation|cache|method)(?![A-Za-z0-9_])"
)
CONDITION_RE = re.compile(r"(?i)(?<![A-Za-z0-9_])(?:only|unless|except|if|when|where)(?![A-Za-z0-9_])")
ACTOR_SCOPE_RE = re.compile(r"(?i)(?<![A-Za-z0-9_])(?:client|server|proxy|intermediary|origin|recipient|target|resource)(?![A-Za-z0-9_])")
SUBJECT_RELEVANCE_RE = re.compile(
    r"(?i)\b(normative|requirement|semantics?|method|body|payload|prohibit|allow|"
    r"safe|idempotent|content|field|request|response|cache|target|conditional|status|"
    r"representation|interoperab|security|smuggling|message|header)\b"
)
EDITORIAL_RE = re.compile(r"(?i)\b(typo|spelling|whitespace|reformat|formatting|editorial only|nit only)\b")


def read_csv(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        raise FileNotFoundError(f"Candidate CSV not found: {path}")
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def write_csv(path: Path, rows: list[dict[str, Any]], fieldnames: list[str] | None = None) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if fieldnames is None:
        fieldnames = list(rows[0].keys()) if rows else []
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        for row in rows:
            writer.writerow({key: serialize_cell(row.get(key, "")) for key in fieldnames})


def serialize_cell(value: Any) -> Any:
    if isinstance(value, (list, tuple, set)):
        return ";".join(str(item) for item in value)
    if isinstance(value, dict):
        return json.dumps(value, ensure_ascii=False)
    return value


def split_paths(value: str | None) -> list[str]:
    if not value:
        return []
    # The discovery output uses semicolon-delimited Git paths.
    return [part.strip() for part in value.split(";") if part.strip()]


def git_text(repo: Path, args: list[str], timeout: int = 45) -> tuple[str, str]:
    """Run a bounded-output Git command; stderr is captured separately."""
    command = ["git", "-C", str(repo), *args]
    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout,
            check=False,
        )
        if result.returncode != 0:
            return result.stdout, result.stderr.strip() or f"git exited {result.returncode}"
        return result.stdout, ""
    except subprocess.TimeoutExpired:
        return "", f"timeout after {timeout}s"
    except FileNotFoundError:
        return "", "git executable not found"


def git_diff_filtered(
    repo: Path,
    first_parent: str,
    merge_sha: str,
    paths: list[str],
    max_bytes: int = 1_500_000,
    timeout: int = 45,
) -> tuple[str, str]:
    """Stream only changed hunks matching our broad retrieval regex, with hard caps."""
    if not paths:
        return "", "no_spec_paths"
    pattern = (
        r"(MUST[[:space:]]+NOT|SHOULD[[:space:]]+NOT|SHALL[[:space:]]+NOT|"
        r"NOT[[:space:]]+RECOMMENDED|MUST|SHOULD|SHALL|REQUIRED|RECOMMENDED|MAY|OPTIONAL|"
        r"only|unless|except|when|where|client|server|intermediary|target|resource|"
        r"request|response|payload|body|representation|cache)"
    )
    command = [
        "git", "-C", str(repo), "diff", "--no-ext-diff", "--no-renames",
        "--no-color", "--unified=0", "-G", pattern,
        first_parent, merge_sha, "--", *paths,
    ]
    try:
        proc = subprocess.Popen(
            command,
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
    except FileNotFoundError:
        return "", "git executable not found"

    lines: list[str] = []
    total = 0
    start = time.monotonic()
    status = ""
    assert proc.stdout is not None
    try:
        for line in proc.stdout:
            encoded = len(line.encode("utf-8", errors="replace"))
            if total + encoded > max_bytes:
                status = f"truncated_at_{max_bytes}_bytes"
                proc.kill()
                break
            lines.append(line)
            total += encoded
            if time.monotonic() - start > timeout:
                status = f"timeout_after_{timeout}s"
                proc.kill()
                break
        proc.wait(timeout=5)
    except subprocess.TimeoutExpired:
        proc.kill()
        proc.wait()
        status = f"timeout_after_{timeout}s"
    finally:
        proc.stdout.close()
    if proc.returncode not in (0, -9, 1) and not status:
        status = f"git_exit_{proc.returncode}"
    return "".join(lines), status


def parse_numstat(text: str) -> tuple[int, int, int]:
    added = deleted = files = 0
    for line in text.splitlines():
        parts = line.split("\t", 2)
        if len(parts) != 3:
            continue
        try:
            a = int(parts[0]) if parts[0] != "-" else 0
            d = int(parts[1]) if parts[1] != "-" else 0
        except ValueError:
            continue
        added += a
        deleted += d
        files += 1
    return added, deleted, files


def changed_lines(diff_text: str) -> tuple[list[str], list[str]]:
    additions: list[str] = []
    deletions: list[str] = []
    for line in diff_text.splitlines():
        if line.startswith("+++") or line.startswith("---"):
            continue
        if line.startswith("+"):
            additions.append(line[1:].strip())
        elif line.startswith("-"):
            deletions.append(line[1:].strip())
    return additions, deletions


def unique_in_order(values: list[str]) -> list[str]:
    seen: set[str] = set()
    output: list[str] = []
    for value in values:
        if value not in seen:
            seen.add(value)
            output.append(value)
    return output


def modal_terms(lines: list[str]) -> list[str]:
    found: list[str] = []
    for line in lines:
        found.extend(match.group(0).upper().replace("  ", " ") for match in MODAL_RE.finditer(line))
    return unique_in_order(found)


def matched_terms(regex: re.Pattern[str], lines: list[str]) -> list[str]:
    found: list[str] = []
    for line in lines:
        found.extend(match.group(0).lower() for match in regex.finditer(line))
    return unique_in_order(found)


def candidate_features(row: dict[str, str], repo: Path) -> tuple[dict[str, Any], dict[str, Any] | None]:
    candidate_id = row.get("candidate_id", "")
    merge_sha = row.get("merge_commit_sha", "")
    first_parent = row.get("first_parent", "")
    paths = split_paths(row.get("changed_spec_files_net_merge"))
    errors: list[str] = []

    numstat_text, numstat_error = git_text(
        repo,
        ["diff", "--numstat", "--no-ext-diff", "--no-renames", first_parent, merge_sha, "--", *paths],
        timeout=30,
    )
    if numstat_error:
        errors.append(f"numstat:{numstat_error}")
    added_lines, deleted_lines, changed_file_count = parse_numstat(numstat_text)

    diff_text, diff_status = git_diff_filtered(repo, first_parent, merge_sha, paths)
    if diff_status not in ("", "no_spec_paths"):
        errors.append(f"filtered_diff:{diff_status}")
    added_text_lines, deleted_text_lines = changed_lines(diff_text)
    added_modals = modal_terms(added_text_lines)
    removed_modals = modal_terms(deleted_text_lines)
    scope_terms = unique_in_order(
        matched_terms(SCOPE_RE, added_text_lines + deleted_text_lines)
    )
    condition_terms = unique_in_order(
        matched_terms(CONDITION_RE, added_text_lines + deleted_text_lines)
    )
    actor_scope_terms = unique_in_order(
        matched_terms(ACTOR_SCOPE_RE, added_text_lines + deleted_text_lines)
    )

    bcp_flag = str(row.get("possible_bcp14_keyword_change", "")).lower() == "true"
    issue_refs = row.get("issue_refs_candidate", "").strip()
    ancestry_count = int(row.get("spec_commits_in_second_parent_ancestry") or 0)
    subject = row.get("merge_subject", "")
    subject_clues = unique_in_order([m.group(0).lower() for m in SUBJECT_RELEVANCE_RE.finditer(subject)])
    editorial_clues = unique_in_order([m.group(0).lower() for m in EDITORIAL_RE.finditer(subject)])

    net_modal_signal = bool(added_modals or removed_modals)
    score = 0.0
    score_reasons: list[str] = []
    if net_modal_signal:
        score += 8.0
        score_reasons.append("net diff changes uppercase BCP 14 keyword text")
    elif bcp_flag:
        score += 3.0
        score_reasons.append("candidate ancestry contains a BCP 14 keyword-change signal")
    if issue_refs:
        score += 1.0
        score_reasons.append("issue-reference hint available")
    if ancestry_count > 1:
        score += 1.0
        score_reasons.append("multiple specification commits in PR ancestry")
    if any("semantics" in path for path in paths):
        score += 2.0
        score_reasons.append("touches HTTP Semantics specification")
    if any(("cache" in path or "messaging" in path) for path in paths):
        score += 1.0
        score_reasons.append("touches HTTP Caching or Messaging specification")
    if subject_clues:
        score += min(2.0, 0.5 * len(subject_clues))
        score_reasons.append("PR title contains potentially relevant technical terms")
    if condition_terms:
        score += 1.0
        score_reasons.append("changed text includes conditional/scope language")
    if actor_scope_terms:
        score += 0.5
        score_reasons.append("changed text includes actor/target scope language")
    if editorial_clues:
        score -= 2.0
        score_reasons.append("PR title contains an editorial-only clue (not an exclusion)")

    if net_modal_signal:
        evidence_tier = "net_bcp14_text_signal"
    elif bcp_flag:
        evidence_tier = "ancestry_bcp14_signal_not_visible_in_net_diff"
    elif scope_terms or subject_clues:
        evidence_tier = "scope_or_semantic_retrieval_signal"
    else:
        evidence_tier = "metadata_only_signal"

    if score >= 9.0:
        priority = "high"
    elif score >= 5.0:
        priority = "medium"
    else:
        priority = "exploratory"

    pr_number = (row.get("pr_number", "") or "").strip()
    pr_url = f"https://github.com/httpwg/http-core/pull/{pr_number}" if pr_number.isdigit() else ""

    feature = {
        **row,
        "pr_url": pr_url,
        "net_added_lines": added_lines,
        "net_deleted_lines": deleted_lines,
        "net_changed_spec_files": changed_file_count,
        "added_modal_terms": added_modals,
        "removed_modal_terms": removed_modals,
        "scope_terms_in_changed_lines": scope_terms,
        "condition_terms_in_changed_lines": condition_terms,
        "actor_scope_terms_in_changed_lines": actor_scope_terms,
        "subject_relevance_clues": subject_clues,
        "editorial_title_clues": editorial_clues,
        "net_bcp14_text_signal": net_modal_signal,
        "evidence_tier": evidence_tier,
        "triage_score": round(score, 2),
        "review_priority": priority,
        "triage_reasons": score_reasons,
        "diff_status": diff_status or "ok",
        "triage_errors": errors,
    }

    evidence = None
    if added_text_lines or deleted_text_lines or errors:
        evidence = {
            "candidate_id": candidate_id,
            "pr_number": row.get("pr_number", ""),
            "pr_url": pr_url,
            "merge_commit_sha": merge_sha,
            "merge_subject": subject,
            "changed_spec_files": paths,
            "added_modal_terms": added_modals,
            "removed_modal_terms": removed_modals,
            "scope_terms": scope_terms,
            "added_changed_lines": [line[:1200] for line in added_text_lines[:20]],
            "removed_changed_lines": [line[:1200] for line in deleted_text_lines[:20]],
            "diff_status": diff_status or "ok",
            "errors": errors,
            "interpretation_warning": (
                "Retrieval evidence only. Human inspection is required before deciding whether "
                "the change is normative or what its semantic effect is."
            ),
        }
    return feature, evidence


def select_review_batch(rows: list[dict[str, Any]], target_size: int = 60, seed: int = 20261230) -> list[dict[str, Any]]:
    """Create a review batch with high-signal, non-modal/scope, and audit candidates."""
    by_score = sorted(rows, key=lambda r: (float(r["triage_score"]), r["merge_date_author"]), reverse=True)
    strong = [r for r in by_score if r["net_bcp14_text_signal"]]
    ancestry = [r for r in by_score if not r["net_bcp14_text_signal"] and r["possible_bcp14_keyword_change"].lower() == "true"]
    no_modal_scope = [
        r for r in by_score
        if not r["net_bcp14_text_signal"]
        and r["possible_bcp14_keyword_change"].lower() != "true"
        and (r["scope_terms_in_changed_lines"] or r["subject_relevance_clues"])
    ]
    selected: list[dict[str, Any]] = []
    selected_ids: set[str] = set()

    def take(source: list[dict[str, Any]], limit: int, stratum: str) -> None:
        for row in source:
            if len([r for r in selected if r["screening_stratum"] == stratum]) >= limit:
                break
            cid = row["candidate_id"]
            if cid in selected_ids:
                continue
            item = dict(row)
            item["screening_stratum"] = stratum
            selected.append(item)
            selected_ids.add(cid)

    take(strong, min(30, target_size), "net_bcp14_text_signal")
    take(ancestry, min(15, target_size), "ancestry_bcp14_signal")
    take(no_modal_scope, min(10, target_size), "non_keyword_scope_or_semantic_signal")

    remaining = [r for r in rows if r["candidate_id"] not in selected_ids]
    rng = random.Random(seed)
    # Audit sample is stratified by file family and year to avoid a single cluster dominating.
    groups: dict[tuple[str, str], list[dict[str, Any]]] = {}
    for row in remaining:
        files = split_paths(row.get("changed_spec_files_net_merge", ""))
        family = "semantics" if any("semantics" in x for x in files) else (
            "cache" if any("cache" in x for x in files) else "messaging" if any("messaging" in x for x in files) else "other"
        )
        year = (row.get("merge_date_author", "") or "")[:4]
        groups.setdefault((family, year), []).append(row)
    audit_pool: list[dict[str, Any]] = []
    for key in sorted(groups):
        group = groups[key][:]
        rng.shuffle(group)
        if group:
            audit_pool.append(group[0])
    rng.shuffle(audit_pool)
    take(audit_pool, max(0, target_size - len(selected)), "stratified_blind_audit")

    # Top-up if sparse strata did not fill the target.
    if len(selected) < target_size:
        remaining = [r for r in by_score if r["candidate_id"] not in selected_ids]
        take(remaining, target_size - len(selected), "ranked_top_up")
    selected.sort(key=lambda r: (-float(r["triage_score"]), r["candidate_id"]))
    return selected


def validate_repo(repo: Path) -> None:
    if not repo.exists():
        raise FileNotFoundError(f"Repository path not found: {repo}")
    out, err = git_text(repo, ["rev-parse", "--is-inside-work-tree"], timeout=10)
    if err or out.strip() != "true":
        raise RuntimeError(f"Not a Git repository: {repo}. {err}")


def run_triage(repo: Path, input_csv: Path, output_dir: Path, batch_size: int = 60, seed: int = 20261230) -> dict[str, Any]:
    validate_repo(repo)
    candidates = read_csv(input_csv)
    if not candidates:
        raise RuntimeError(f"No candidate rows found in {input_csv}")

    output_dir.mkdir(parents=True, exist_ok=True)
    triaged: list[dict[str, Any]] = []
    evidence_rows: list[dict[str, Any]] = []
    errors: list[dict[str, str]] = []

    print(f"Phase 1.5: triaging {len(candidates)} PR candidates", flush=True)
    print("Using first-parent net diffs and bounded keyword/scope hunks; no full patch archive is created.", flush=True)
    for index, row in enumerate(candidates, 1):
        feature, evidence = candidate_features(row, repo)
        triaged.append(feature)
        if evidence:
            evidence_rows.append(evidence)
        for message in feature["triage_errors"]:
            errors.append({"candidate_id": row.get("candidate_id", ""), "pr_number": row.get("pr_number", ""), "error": message})
        if index % 20 == 0 or index == len(candidates):
            print(f"  [{index}/{len(candidates)}] processed", flush=True)

    triaged.sort(key=lambda r: (-float(r["triage_score"]), r.get("candidate_id", "")))
    review_batch = select_review_batch(triaged, target_size=min(batch_size, len(triaged)), seed=seed)
    selected_ids = {row["candidate_id"] for row in review_batch}
    not_in_batch = [row for row in triaged if row["candidate_id"] not in selected_ids]

    # Keep raw source fields and append derived fields; values in all outputs remain review signals.
    base_fields = list(candidates[0].keys())
    derived_fields = [
        "pr_url", "net_added_lines", "net_deleted_lines", "net_changed_spec_files",
        "added_modal_terms", "removed_modal_terms", "scope_terms_in_changed_lines",
        "condition_terms_in_changed_lines", "actor_scope_terms_in_changed_lines",
        "subject_relevance_clues", "editorial_title_clues", "net_bcp14_text_signal",
        "evidence_tier", "triage_score", "review_priority", "triage_reasons", "diff_status", "triage_errors",
    ]
    write_csv(output_dir / "candidate_triage.csv", triaged, base_fields + derived_fields)
    write_csv(output_dir / "review_batch.csv", review_batch, base_fields + derived_fields + ["screening_stratum"])
    write_csv(output_dir / "not_in_review_batch.csv", not_in_batch, base_fields + derived_fields)
    write_csv(output_dir / "triage_errors.csv", errors, ["candidate_id", "pr_number", "error"])

    with (output_dir / "candidate_evidence.jsonl").open("w", encoding="utf-8") as handle:
        for item in evidence_rows:
            handle.write(json.dumps(item, ensure_ascii=False) + "\n")

    priority_counts = Counter(row["review_priority"] for row in triaged)
    tier_counts = Counter(row["evidence_tier"] for row in triaged)
    signal_count = sum(bool(row["net_bcp14_text_signal"]) for row in triaged)
    ancestry_only_count = sum(row["evidence_tier"] == "ancestry_bcp14_signal_not_visible_in_net_diff" for row in triaged)
    manifest = {
        "project": "HTTP Core corpus discovery",
        "phase": "1.5_candidate_triage",
        "script_version": VERSION,
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "repository_path": str(repo),
        "input_csv": str(input_csv),
        "candidate_count": len(triaged),
        "net_bcp14_text_signal_count": signal_count,
        "ancestry_only_bcp14_signal_count": ancestry_only_count,
        "review_batch_count": len(review_batch),
        "review_batch_seed": seed,
        "review_batch_design": {
            "up_to_30": "net BCP 14 text changes in the first-parent net diff",
            "up_to_15": "ancestry BCP 14 signals not visible in the net diff",
            "up_to_10": "non-keyword scope or semantic retrieval signals",
            "remainder": "stratified blind audit by specification file family and year",
        },
        "priority_counts": dict(priority_counts),
        "evidence_tier_counts": dict(tier_counts),
        "triage_errors": len(errors),
        "critical_caveat": (
            "Scores and evidence tiers are retrieval/screening signals only. They are not human-validated "
            "normative-change classifications and must not be reported as such."
        ),
    }
    (output_dir / "selection_manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")

    report_lines = [
        "# HTTP Core candidate triage — Phase 1.5",
        "",
        f"- Generated: {manifest['generated_at_utc']}",
        f"- Input candidates: {len(triaged)}",
        f"- Net first-parent diffs with uppercase BCP 14 terms changed: {signal_count}",
        f"- Candidates with ancestry-only BCP 14 signal: {ancestry_only_count}",
        f"- Human screening batch: {len(review_batch)}",
        f"- Git/diff errors or truncations: {len(errors)}",
        "",
        "## Review priority counts",
        "",
    ]
    report_lines.extend(f"- `{key}`: {value}" for key, value in sorted(priority_counts.items()))
    report_lines.extend(["", "## Evidence tier counts", ""])
    report_lines.extend(f"- `{key}`: {value}" for key, value in sorted(tier_counts.items()))
    report_lines.extend([
        "",
        "## How the review batch was constructed",
        "",
        "The batch is a screening aid, not the final research sample. It combines candidates with net uppercase BCP 14 text changes, candidates whose PR ancestry has keyword signals that do not appear in the net integration diff, non-keyword scope/semantic text signals, and a deterministic stratified audit sample.",
        "",
        "## Highest-ranked candidates (first 20)",
        "",
        "| Candidate | Date | PR | File(s) | Score | Evidence tier | Subject |",
        "|---|---|---:|---|---:|---|---|",
    ])
    for row in triaged[:20]:
        files = ", ".join(Path(x).name for x in split_paths(row.get("changed_spec_files_net_merge", "")))
        subject = (row.get("merge_subject", "") or "").replace("|", "/")
        report_lines.append(
            f"| {row.get('candidate_id','')} | {(row.get('merge_date_author','') or '')[:10]} | {row.get('pr_number','')} | {files} | {row.get('triage_score','')} | {row.get('evidence_tier','')} | {subject} |"
        )
    report_lines.extend([
        "",
        "## Interpretation cautions",
        "",
        "1. A BCP 14 keyword change is not automatically a normative meaning change.",
        "2. Normative meaning can change without a BCP 14 keyword changing, for example through actor, scope, condition, exception, target or explanatory-text changes.",
        "3. First-parent diffs describe the net result at PR integration; they do not capture every intermediate proposal or review decision.",
        "4. Candidate issue references are hints and require source verification.",
        "5. Scores rank inspection priority only. They are not probabilities, model predictions or final inclusion decisions.",
        "6. Review-batch selection is designed for efficient screening and is not a statistically representative sample of all PRs.",
        "7. Human reviewers must inspect source discussions and specification text before assigning normative-change labels.",
        "",
        "## Output files",
        "",
        "- `candidate_triage.csv` — all candidates with derived retrieval features and scores.",
        "- `review_batch.csv` — deterministic human screening batch.",
        "- `not_in_review_batch.csv` — remaining candidates, not excluded from the corpus.",
        "- `candidate_evidence.jsonl` — bounded changed-line evidence for relevant candidates.",
        "- `selection_manifest.json` — script version, sampling rules and counts.",
        "- `triage_errors.csv` — candidates with Git command errors or bounded-diff truncation.",
        "- `phase1_5_report.md` — summary report.",
    ])
    (output_dir / "phase1_5_report.md").write_text("\n".join(report_lines) + "\n", encoding="utf-8")
    print("\nPhase 1.5 triage complete.", flush=True)
    print(f"Candidates ranked: {len(triaged)}", flush=True)
    print(f"Net BCP 14 text signals: {signal_count}", flush=True)
    print(f"Human screening batch: {len(review_batch)}", flush=True)
    print(f"Errors/truncations to inspect: {len(errors)}", flush=True)
    print(f"Output: {output_dir.resolve()}", flush=True)
    return manifest


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=DEFAULT_REPO, help="Path to local http-core Git clone")
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT, help="Phase 1 pr_episode_candidates.csv")
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT, help="Phase 1.5 output directory")
    parser.add_argument("--batch-size", type=int, default=60, help="Number of candidates in the human review batch (default: 60)")
    parser.add_argument("--seed", type=int, default=20261230, help="Deterministic audit-sample seed")
    args = parser.parse_args(argv)
    try:
        run_triage(args.repo, args.input, args.output, args.batch_size, args.seed)
        return 0
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
