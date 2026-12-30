#!/usr/bin/env python3
"""Collect GitHub discussion records and PR commit ancestry for HTTP-EPISODE-001.

Uses only the Python standard library. The script is intentionally separate from
reconstruct_http_episode.py so the existing Git dossier is not overwritten.

Run from the thesis project root:
    python scripts/collect_http_episode.py

Optional authenticated requests:
    $env:GITHUB_TOKEN = "..."   # PowerShell; do not commit this value
    python scripts/collect_http_episode.py --refresh
"""
from __future__ import annotations

import argparse
import csv
import json
import os
import re
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.parse import urlparse, parse_qs
from urllib.request import Request, urlopen

OWNER = "httpwg"
REPO_NAME = "http-core"
API_ROOT = f"https://api.github.com/repos/{OWNER}/{REPO_NAME}"
ISSUES = (202, 258)
PULLS = (250, 300)
PR_MERGE_SUBJECTS = {
    250: "Merge pull request #250",
    300: "Merge pull request #300",
}
TARGET_FILE = "draft-ietf-httpbis-semantics-latest.xml"
SCRIPT_VERSION = "1.0.0"


class GitHubAPIError(RuntimeError):
    pass


class GitHubClient:
    def __init__(self, cache_dir: Path, refresh: bool = False, max_wait: int = 30):
        self.cache_dir = cache_dir
        self.cache_dir.mkdir(parents=True, exist_ok=True)
        self.refresh = refresh
        self.max_wait = max_wait
        self.token = os.environ.get("GITHUB_TOKEN", "").strip()

    def _cache_path(self, endpoint: str) -> Path:
        safe = re.sub(r"[^A-Za-z0-9._-]+", "_", endpoint.strip("/"))
        return self.cache_dir / f"{safe}.json"

    def _request_page(self, url: str) -> tuple[Any, dict[str, str]]:
        headers = {
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "http-episode-research-collector/1.0",
        }
        if self.token:
            headers["Authorization"] = f"Bearer {self.token}"

        for attempt in range(4):
            req = Request(url, headers=headers)
            try:
                with urlopen(req, timeout=40) as response:
                    payload = json.loads(response.read().decode("utf-8"))
                    return payload, {k.lower(): v for k, v in response.headers.items()}
            except HTTPError as exc:
                retry_after = exc.headers.get("Retry-After")
                remaining = exc.headers.get("X-RateLimit-Remaining")
                reset = exc.headers.get("X-RateLimit-Reset")
                wait = 2 ** attempt
                if retry_after:
                    try:
                        wait = max(wait, int(retry_after))
                    except ValueError:
                        pass
                elif exc.code == 403 and remaining == "0" and reset:
                    try:
                        wait = max(wait, int(reset) - int(time.time()) + 1)
                    except ValueError:
                        pass
                if exc.code in (403, 429) and attempt < 3 and wait <= self.max_wait:
                    print(f"GitHub rate limit/throttle; retrying in {wait}s...", file=sys.stderr)
                    time.sleep(wait)
                    continue
                detail = exc.read().decode("utf-8", errors="replace")[:1200]
                hint = " Set GITHUB_TOKEN in PowerShell and rerun if this is an API rate limit." if exc.code in (403, 429) else ""
                raise GitHubAPIError(f"GitHub API returned HTTP {exc.code} for {url}: {detail}.{hint}") from exc
            except URLError as exc:
                if attempt < 3:
                    time.sleep(2 ** attempt)
                    continue
                raise GitHubAPIError(f"Could not reach GitHub API at {url}: {exc}") from exc
        raise GitHubAPIError(f"Request failed after retries: {url}")

    @staticmethod
    def _next_link(link_header: str | None) -> str | None:
        if not link_header:
            return None
        for part in link_header.split(","):
            match = re.match(r'\s*<([^>]+)>;\s*rel="next"', part)
            if match:
                return match.group(1)
        return None

    def get(self, endpoint: str) -> Any:
        """Fetch one endpoint, following pagination for list responses, with disk caching."""
        cache_path = self._cache_path(endpoint)
        if cache_path.exists() and not self.refresh:
            with cache_path.open("r", encoding="utf-8") as handle:
                return json.load(handle)

        url = f"{API_ROOT}/{endpoint.lstrip('/')}"
        pages: list[Any] = []
        first_payload: Any = None
        page_number = 0
        while url:
            payload, headers = self._request_page(url)
            if page_number == 0:
                first_payload = payload
            if isinstance(payload, list):
                pages.extend(payload)
            else:
                first_payload = payload
                break
            url = self._next_link(headers.get("link"))
            page_number += 1

        result: Any = pages if page_number or isinstance(first_payload, list) else first_payload
        cache_path.parent.mkdir(parents=True, exist_ok=True)
        temp_path = cache_path.with_suffix(".json.tmp")
        with temp_path.open("w", encoding="utf-8") as handle:
            json.dump(result, handle, ensure_ascii=False, indent=2)
        temp_path.replace(cache_path)
        return result


def write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        json.dump(value, handle, ensure_ascii=False, indent=2)


def git_output(repo: Path, args: list[str], check: bool = True) -> str:
    command = ["git", "-C", str(repo), *args]
    result = subprocess.run(command, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if check and result.returncode != 0:
        raise RuntimeError(f"Git command failed ({result.returncode}): {' '.join(command)}\n{result.stderr}")
    return result.stdout.strip()


def safe_slug(value: str, max_len: int = 72) -> str:
    value = re.sub(r"[^A-Za-z0-9._-]+", "_", value.strip()).strip("._-")
    return (value or "commit")[:max_len]


def collect_pr_git_history(repo: Path, output_dir: Path) -> list[dict[str, Any]]:
    """Enumerate target-file commits on each merged PR branch, including non-keyword commits."""
    if not (repo / ".git").exists():
        raise RuntimeError(f"Git repository not found: {repo}")

    inventory: list[dict[str, Any]] = []
    for pr_number, subject in PR_MERGE_SUBJECTS.items():
        merge_lines = git_output(
            repo,
            ["log", "--all", "--merges", "--format=%H%x09%s", f"--grep={subject}"],
            check=False,
        ).splitlines()
        if not merge_lines:
            inventory.append({"pr_number": pr_number, "status": "merge_commit_not_found"})
            continue

        # Normally there is one merge commit for a PR. Keep every exact match to avoid
        # silently dropping unusual histories, but de-duplicate commit SHAs below.
        for merge_line in merge_lines:
            merge_hash, merge_subject = merge_line.split("\t", 1)
            parents = git_output(repo, ["show", "-s", "--format=%P", merge_hash]).split()
            if len(parents) < 2:
                continue
            first_parent, second_parent = parents[0], parents[1]
            range_spec = f"{first_parent}..{second_parent}"
            log_text = git_output(
                repo,
                ["log", "--reverse", "--no-merges", "--format=%H%x09%aI%x09%an%x09%s", range_spec, "--", TARGET_FILE],
            )
            branch_commits = []
            for line in log_text.splitlines():
                fields = line.split("\t", 3)
                if len(fields) != 4:
                    continue
                sha, authored_at, author, commit_subject = fields
                patch = git_output(repo, ["show", "--format=", "--no-ext-diff", "--no-renames", "--unified=5", sha, "--", TARGET_FILE])
                patch_path = None
                if patch:
                    pr_dir = output_dir / "pr_commit_patches" / f"PR{pr_number}"
                    pr_dir.mkdir(parents=True, exist_ok=True)
                    patch_file = f"{sha[:12]}_{safe_slug(commit_subject)}.patch"
                    patch_path = pr_dir / patch_file
                    patch_path.write_text(patch, encoding="utf-8")
                branch_commits.append({
                    "pr_number": pr_number,
                    "merge_commit": merge_hash,
                    "merge_subject": merge_subject,
                    "first_parent": first_parent,
                    "second_parent": second_parent,
                    "commit_sha": sha,
                    "authored_at": authored_at,
                    "author": author,
                    "subject": commit_subject,
                    "target_file": TARGET_FILE,
                    "patch_file": str(patch_path.relative_to(output_dir)) if patch_path else None,
                    "patch_bytes": len(patch.encode("utf-8")),
                    "discovery_method": "PR merge second-parent ancestry, filtered to target XML",
                })
            inventory.extend(branch_commits or [{"pr_number": pr_number, "merge_commit": merge_hash, "status": "no_target_xml_commits_in_branch"}])

    # Preserve order while removing any duplicate SHA/PR rows.
    seen: set[tuple[Any, Any]] = set()
    unique: list[dict[str, Any]] = []
    for record in inventory:
        key = (record.get("pr_number"), record.get("commit_sha"))
        if key in seen:
            continue
        seen.add(key)
        unique.append(record)
    return unique


def add_record(records: list[dict[str, Any]], **record: Any) -> None:
    records.append(record)


def flatten_discussions(raw: dict[str, Any]) -> list[dict[str, Any]]:
    records: list[dict[str, Any]] = []
    for issue_number, bundle in raw["issues"].items():
        issue = bundle["issue"]
        add_record(records, record_type="issue", source=f"issue:{issue_number}", record_id=issue.get("id"),
                   created_at=issue.get("created_at"), updated_at=issue.get("updated_at"),
                   author=(issue.get("user") or {}).get("login"), body=issue.get("body"),
                   state=issue.get("state"), title=issue.get("title"), html_url=issue.get("html_url"))
        for comment in bundle.get("comments", []):
            add_record(records, record_type="issue_comment", source=f"issue:{issue_number}", record_id=comment.get("id"),
                       created_at=comment.get("created_at"), updated_at=comment.get("updated_at"),
                       author=(comment.get("user") or {}).get("login"), body=comment.get("body"),
                       html_url=comment.get("html_url"))
        for event in bundle.get("timeline", []):
            add_record(records, record_type="issue_timeline_event", source=f"issue:{issue_number}",
                       record_id=event.get("id"), created_at=event.get("created_at"),
                       author=(event.get("actor") or {}).get("login"), event=event.get("event"),
                       commit_id=event.get("commit_id"), html_url=event.get("html_url"), raw_event=event)

    for pr_number, bundle in raw["pull_requests"].items():
        pr = bundle["pull_request"]
        add_record(records, record_type="pull_request", source=f"pr:{pr_number}", record_id=pr.get("id"),
                   created_at=pr.get("created_at"), updated_at=pr.get("updated_at"),
                   author=(pr.get("user") or {}).get("login"), body=pr.get("body"), title=pr.get("title"),
                   state=pr.get("state"), merged_at=pr.get("merged_at"), html_url=pr.get("html_url"))
        for comment in bundle.get("conversation_comments", []):
            add_record(records, record_type="pr_comment", source=f"pr:{pr_number}", record_id=comment.get("id"),
                       created_at=comment.get("created_at"), updated_at=comment.get("updated_at"),
                       author=(comment.get("user") or {}).get("login"), body=comment.get("body"),
                       html_url=comment.get("html_url"))
        for review in bundle.get("reviews", []):
            add_record(records, record_type="pr_review", source=f"pr:{pr_number}", record_id=review.get("id"),
                       created_at=review.get("submitted_at"), author=(review.get("user") or {}).get("login"),
                       body=review.get("body"), state=review.get("state"), html_url=review.get("html_url"))
        for comment in bundle.get("review_comments", []):
            add_record(records, record_type="pr_review_comment", source=f"pr:{pr_number}", record_id=comment.get("id"),
                       created_at=comment.get("created_at"), updated_at=comment.get("updated_at"),
                       author=(comment.get("user") or {}).get("login"), body=comment.get("body"),
                       path=comment.get("path"), commit_id=comment.get("commit_id"),
                       in_reply_to_id=comment.get("in_reply_to_id"), html_url=comment.get("html_url"))
        for commit in bundle.get("commits", []):
            commit_author = commit.get("author") or {}
            git_author = (commit.get("commit") or {}).get("author") or {}
            add_record(records, record_type="pr_commit", source=f"pr:{pr_number}", record_id=commit.get("sha"),
                       created_at=git_author.get("date"), author=commit_author.get("login") or git_author.get("name"),
                       body=(commit.get("commit") or {}).get("message"), html_url=commit.get("html_url"))
    records.sort(key=lambda item: (item.get("created_at") or "", item.get("record_type") or "", str(item.get("record_id") or "")))
    return records


def collect_discussions(client: GitHubClient, raw_dir: Path) -> dict[str, Any]:
    raw: dict[str, Any] = {"issues": {}, "pull_requests": {}}
    for number in ISSUES:
        raw["issues"][str(number)] = {
            "issue": client.get(f"issues/{number}"),
            "comments": client.get(f"issues/{number}/comments?per_page=100"),
            "timeline": client.get(f"issues/{number}/timeline?per_page=100"),
        }
    for number in PULLS:
        raw["pull_requests"][str(number)] = {
            "pull_request": client.get(f"pulls/{number}"),
            "conversation_comments": client.get(f"issues/{number}/comments?per_page=100"),
            "commits": client.get(f"pulls/{number}/commits?per_page=100"),
            "reviews": client.get(f"pulls/{number}/reviews?per_page=100"),
            "review_comments": client.get(f"pulls/{number}/comments?per_page=100"),
            "files": client.get(f"pulls/{number}/files?per_page=100"),
        }
    write_json(raw_dir / "http_episode_001_discussions_raw.json", raw)
    return raw


def write_flattened(records: list[dict[str, Any]], output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    jsonl_path = output_dir / "discussion_records.jsonl"
    with jsonl_path.open("w", encoding="utf-8") as handle:
        for record in records:
            handle.write(json.dumps(record, ensure_ascii=False) + "\n")
    columns = ["record_type", "source", "record_id", "created_at", "updated_at", "author", "state", "event", "title", "body", "path", "commit_id", "in_reply_to_id", "html_url"]
    with (output_dir / "discussion_records.csv").open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns, extrasaction="ignore")
        writer.writeheader()
        for record in records:
            writer.writerow(record)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    project_root = Path(__file__).resolve().parents[1]
    parser.add_argument("--repo", type=Path, default=project_root / "data/raw/github/http-core/repo", help="Path to the local http-core Git clone")
    parser.add_argument("--raw-dir", type=Path, default=project_root / "data/raw/github/http-core/discussions", help="Directory for raw GitHub API records and cache")
    parser.add_argument("--output-dir", type=Path, default=project_root / "data/processed/http_core/episode_001/complete_collection", help="Directory for normalized records and PR patches")
    parser.add_argument("--refresh", action="store_true", help="Refetch API endpoints instead of using the local cache")
    parser.add_argument("--max-wait", type=int, default=30, help="Maximum automatic wait in seconds when GitHub throttles requests")
    args = parser.parse_args()

    try:
        print("Collecting GitHub issue and pull-request records...")
        client = GitHubClient(args.raw_dir / "api_cache", refresh=args.refresh, max_wait=args.max_wait)
        raw = collect_discussions(client, args.raw_dir)
        flattened = flatten_discussions(raw)
        write_flattened(flattened, args.output_dir)

        print("Reconstructing target-file commits from PR merge ancestry...")
        git_inventory = collect_pr_git_history(args.repo.resolve(), args.output_dir)
        write_json(args.output_dir / "pr_target_file_commits.json", git_inventory)
        if git_inventory:
            csv_fields = sorted({key for row in git_inventory for key in row})
            with (args.output_dir / "pr_target_file_commits.csv").open("w", encoding="utf-8-sig", newline="") as handle:
                writer = csv.DictWriter(handle, fieldnames=csv_fields)
                writer.writeheader()
                writer.writerows(git_inventory)

        manifest = {
            "collection_id": "HTTP-EPISODE-001",
            "repository": f"{OWNER}/{REPO_NAME}",
            "issues": list(ISSUES),
            "pull_requests": list(PULLS),
            "target_file": TARGET_FILE,
            "collected_at_utc": datetime.now(timezone.utc).isoformat(),
            "collector_version": SCRIPT_VERSION,
            "authenticated_api_requests": bool(client.token),
            "discussion_record_count": len(flattened),
            "pr_target_file_commit_rows": len(git_inventory),
            "notes": [
                "Raw API JSON is preserved separately from normalized JSONL/CSV.",
                "Issue timeline events, issue comments, PR conversation comments, reviews, review comments, commits and changed files are collected.",
                "PR target-file commits are discovered from the second-parent ancestry of the local PR merge commit, not commit-message keywords.",
                "This is a source collection, not a human-validated annotation dataset.",
            ],
        }
        write_json(args.output_dir / "collection_manifest.json", manifest)
        print("Collection complete.")
        print(f"Discussion records: {len(flattened)}")
        print(f"PR target-file commit rows: {len(git_inventory)}")
        print(f"Output: {args.output_dir.resolve()}")
        print("Review collection_manifest.json and the raw records before annotation.")
        return 0
    except (GitHubAPIError, RuntimeError, OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
