"""Acquire raw HTTP Core GitHub records for the pilot.

Usage from repository root:
    python -m src.ingestion.github_http_core

Optional environment variable:
    GITHUB_TOKEN  Personal access token with public read access.

The downloader preserves raw JSON response bodies and writes sidecar metadata.
It uses bounded retries for 429 and rate-limit 403 responses; it does not parse
or infer research relationships.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

API_BASE = "https://api.github.com"
API_VERSION = "2022-11-28"
DEFAULT_OWNER = "httpwg"
DEFAULT_REPO = "http-core"
DEFAULT_ISSUES = (202, 258)
DEFAULT_PULLS = (250, 300)


class GitHubAPIError(RuntimeError):
    """Raised when GitHub returns an unsuccessful API response."""


@dataclass
class DownloadSummary:
    endpoint: str
    pages: int
    records: int
    files: list[str]


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def write_json(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def response_metadata(response: requests.Response) -> dict[str, Any]:
    keys = (
        "ETag", "Last-Modified", "X-RateLimit-Limit", "X-RateLimit-Remaining",
        "X-RateLimit-Reset", "X-GitHub-Request-Id", "Retry-After"
    )
    return {
        "requested_url": response.url,
        "fetched_at_utc": utc_now(),
        "status_code": response.status_code,
        "response_headers": {key: response.headers.get(key) for key in keys},
    }


class GitHubClient:
    def __init__(self, token: str | None = None, timeout: int = 45,
                 max_retries: int = 5, max_wait_seconds: int = 90) -> None:
        self.timeout = timeout
        self.max_retries = max_retries
        self.max_wait_seconds = max_wait_seconds
        self.session = requests.Session()
        self.session.headers.update({
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": API_VERSION,
            "User-Agent": "from-discussion-to-draft-research/0.2",
        })
        if token:
            self.session.headers["Authorization"] = f"Bearer {token}"
        # Retry only transient transport errors automatically. Rate-limit retries
        # are handled explicitly below so that Retry-After/reset headers are used.
        retry = Retry(total=3, connect=3, read=2, status=0,
                      allowed_methods=frozenset({"GET"}), backoff_factor=0.5)
        adapter = HTTPAdapter(max_retries=retry, pool_connections=4, pool_maxsize=4)
        self.session.mount("https://", adapter)

    def _rate_limit_wait(self, response: requests.Response, attempt: int) -> float:
        retry_after = response.headers.get("Retry-After")
        if retry_after:
            try:
                return max(1.0, float(retry_after))
            except ValueError:
                pass
        remaining = response.headers.get("X-RateLimit-Remaining")
        reset = response.headers.get("X-RateLimit-Reset")
        if remaining == "0" and reset:
            try:
                return max(1.0, float(reset) - time.time() + 1.0)
            except ValueError:
                pass
        # Secondary/abuse limits sometimes provide no Retry-After header.
        return min(2 ** attempt, 30)

    def get(self, url: str, params: dict[str, Any] | None = None) -> requests.Response:
        last_response: requests.Response | None = None
        for attempt in range(self.max_retries + 1):
            response = self.session.get(url, params=params, timeout=self.timeout)
            last_response = response
            rate_limited = response.status_code == 429 or (
                response.status_code == 403 and response.headers.get("X-RateLimit-Remaining") == "0"
            )
            if rate_limited:
                if attempt >= self.max_retries:
                    break
                wait_seconds = self._rate_limit_wait(response, attempt)
                if wait_seconds > self.max_wait_seconds:
                    reset = response.headers.get("X-RateLimit-Reset", "not supplied")
                    raise GitHubAPIError(
                        "GitHub rate limit requires a longer wait than this run allows. "
                        f"Suggested wait: {wait_seconds:.0f} seconds; reset epoch: {reset}. "
                        "Wait before retrying or set GITHUB_TOKEN to increase the API quota."
                    )
                print(f"GitHub rate limit/throttle ({response.status_code}); waiting {wait_seconds:.0f}s before retry {attempt + 1}/{self.max_retries}.", file=sys.stderr)
                time.sleep(wait_seconds)
                continue
            if not response.ok:
                excerpt = response.text[:800].replace("\n", " ")
                raise GitHubAPIError(f"GitHub API request failed ({response.status_code}) for {response.url}: {excerpt}")
            return response
        if last_response is not None:
            excerpt = last_response.text[:800].replace("\n", " ")
            raise GitHubAPIError(
                f"GitHub API remained rate-limited after {self.max_retries + 1} attempts: "
                f"{last_response.url}: {excerpt}"
            )
        raise GitHubAPIError(f"GitHub API request failed without a response: {url}")

    def fetch_single(self, endpoint: str, output_file: Path) -> dict[str, Any]:
        url = f"{API_BASE}{endpoint}"
        response = self.get(url)
        output_file.parent.mkdir(parents=True, exist_ok=True)
        output_file.write_bytes(response.content)
        write_json(output_file.with_suffix(".meta.json"), response_metadata(response))
        payload = response.json()
        if not isinstance(payload, dict):
            raise GitHubAPIError(f"Expected a JSON object from {url}")
        return payload

    def fetch_pages(self, endpoint: str, output_dir: Path) -> DownloadSummary:
        url = f"{API_BASE}{endpoint}"
        params: dict[str, Any] | None = {"per_page": 100}
        page_number, record_count = 1, 0
        files: list[str] = []
        while url:
            response = self.get(url, params=params)
            output_dir.mkdir(parents=True, exist_ok=True)
            page_file = output_dir / f"page_{page_number:03d}.json"
            page_file.write_bytes(response.content)
            write_json(page_file.with_suffix(".meta.json"), response_metadata(response))
            files.append(str(page_file))
            payload = response.json()
            if not isinstance(payload, list):
                raise GitHubAPIError(f"Expected JSON list from paginated endpoint {response.url}")
            record_count += len(payload)
            url = response.links.get("next", {}).get("url", "")
            params = None
            page_number += 1
        return DownloadSummary(endpoint, page_number - 1, record_count, files)


def collect_http_core(output_dir: Path, owner: str = DEFAULT_OWNER, repo: str = DEFAULT_REPO,
                      issue_numbers: tuple[int, ...] = DEFAULT_ISSUES,
                      pull_numbers: tuple[int, ...] = DEFAULT_PULLS,
                      max_wait_seconds: int = 90) -> dict[str, Any]:
    token = os.environ.get("GITHUB_TOKEN")
    client = GitHubClient(token=token, max_wait_seconds=max_wait_seconds)
    api_root = f"/repos/{owner}/{repo}"
    summaries: list[dict[str, Any]] = []
    single_records: list[str] = []

    repo_file = output_dir / "repository.json"
    client.fetch_single(api_root, repo_file)
    single_records.append(str(repo_file))

    for number in issue_numbers:
        issue_dir = output_dir / "issues" / str(number)
        issue_file = issue_dir / "issue.json"
        client.fetch_single(f"{api_root}/issues/{number}", issue_file)
        single_records.append(str(issue_file))
        for label in ("comments", "events", "timeline"):
            endpoint = f"{api_root}/issues/{number}/{label}"
            summaries.append(asdict(client.fetch_pages(endpoint, issue_dir / label)))

    for number in pull_numbers:
        pr_dir = output_dir / "pull_requests" / str(number)
        pr_file = pr_dir / "pull_request.json"
        client.fetch_single(f"{api_root}/pulls/{number}", pr_file)
        single_records.append(str(pr_file))
        endpoints = (
            ("commits", f"{api_root}/pulls/{number}/commits"),
            ("files", f"{api_root}/pulls/{number}/files"),
            ("reviews", f"{api_root}/pulls/{number}/reviews"),
            ("review_comments", f"{api_root}/pulls/{number}/comments"),
            ("issue_comments", f"{api_root}/issues/{number}/comments"),
            ("issue_events", f"{api_root}/issues/{number}/events"),
        )
        for label, endpoint in endpoints:
            summaries.append(asdict(client.fetch_pages(endpoint, pr_dir / label)))

    manifest = {
        "project": "From Discussion to Draft",
        "dataset": "HTTP Core initial pilot",
        "repository": f"{owner}/{repo}",
        "api_base": API_BASE,
        "api_version": API_VERSION,
        "fetched_at_utc": utc_now(),
        "authentication_used": bool(token),
        "issue_numbers": list(issue_numbers),
        "pull_request_numbers": list(pull_numbers),
        "single_record_files": single_records,
        "paginated_endpoints": summaries,
        "notes": [
            "Raw GitHub API response bodies are stored unchanged as JSON.",
            "Adjacent .meta.json files record request URL, retrieval time and selected headers.",
            "No text cleaning, interpretation, annotation or LLM processing is performed.",
            "The script uses bounded retry/backoff for HTTP 429 and primary rate-limit 403 responses.",
        ],
    }
    write_json(output_dir / "manifest.json", manifest)
    return manifest


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=Path("data/raw/github/http-core"))
    parser.add_argument("--owner", default=DEFAULT_OWNER)
    parser.add_argument("--repo", default=DEFAULT_REPO)
    parser.add_argument("--issues", nargs="+", type=int, default=list(DEFAULT_ISSUES))
    parser.add_argument("--pulls", nargs="+", type=int, default=list(DEFAULT_PULLS))
    parser.add_argument("--max-wait-seconds", type=int, default=90)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    try:
        manifest = collect_http_core(args.out, args.owner, args.repo, tuple(args.issues), tuple(args.pulls), args.max_wait_seconds)
    except (GitHubAPIError, requests.RequestException, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    total = sum(item["records"] for item in manifest["paginated_endpoints"])
    print(f"Downloaded HTTP Core records to: {args.out.resolve()}")
    print(f"Paginated records downloaded: {total}")
    print(f"Manifest: {(args.out / 'manifest.json').resolve()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
