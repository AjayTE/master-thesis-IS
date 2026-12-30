"""Acquire raw HTTP Core GitHub records for the pilot.

Usage from repository root:
    python -m src.ingestion.github_http_core

Optional environment variable:
    GITHUB_TOKEN  Personal access token with read access to public repository data.

The downloader preserves raw JSON response bodies and writes sidecar metadata.
It performs serial requests, resumes from completed local files, and handles
GitHub primary/secondary rate limits using response headers and conservative
backoff. It does not parse or infer research relationships.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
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
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    temporary.replace(path)


def response_metadata(response: requests.Response) -> dict[str, Any]:
    keys = (
        "ETag", "Last-Modified", "X-RateLimit-Limit", "X-RateLimit-Remaining",
        "X-RateLimit-Reset", "X-RateLimit-Resource", "X-GitHub-Request-Id",
        "Retry-After", "Link"
    )
    return {
        "requested_url": response.url,
        "fetched_at_utc": utc_now(),
        "status_code": response.status_code,
        "response_headers": {key: response.headers.get(key) for key in keys},
    }


class GitHubClient:
    def __init__(
        self,
        token: str | None = None,
        timeout: int = 45,
        max_retries: int = 2,
        max_wait_seconds: int = 180,
        force: bool = False,
    ) -> None:
        self.timeout = timeout
        self.max_retries = max_retries
        self.max_wait_seconds = max_wait_seconds
        self.force = force
        self.session = requests.Session()
        self.session.headers.update({
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": API_VERSION,
            "User-Agent": "from-discussion-to-draft-research/0.3",
        })
        if token:
            self.session.headers["Authorization"] = f"Bearer {token}"

        # All API calls are made serially. Retry only transient transport errors
        # automatically; rate-limit handling is explicit below.
        retry = Retry(
            total=2,
            connect=2,
            read=1,
            status=0,
            allowed_methods=frozenset({"GET"}),
            backoff_factor=0.5,
        )
        adapter = HTTPAdapter(max_retries=retry, pool_connections=1, pool_maxsize=1)
        self.session.mount("https://", adapter)

    @staticmethod
    def _is_rate_limited(response: requests.Response) -> bool:
        if response.status_code == 429:
            return True
        if response.status_code != 403:
            return False
        if response.headers.get("X-RateLimit-Remaining") == "0":
            return True
        body = response.text.lower()
        return any(marker in body for marker in (
            "secondary rate limit",
            "rate limit exceeded",
            "temporarily being throttled",
            "abuse detection",
        ))

    @staticmethod
    def _parse_retry_after(value: str) -> float | None:
        try:
            return max(1.0, float(value))
        except (TypeError, ValueError):
            pass
        try:
            retry_at = parsedate_to_datetime(value)
            if retry_at.tzinfo is None:
                retry_at = retry_at.replace(tzinfo=timezone.utc)
            return max(1.0, (retry_at - datetime.now(timezone.utc)).total_seconds())
        except (TypeError, ValueError, OverflowError):
            return None

    def _rate_limit_wait(self, response: requests.Response, attempt: int) -> float:
        retry_after = response.headers.get("Retry-After")
        if retry_after:
            parsed = self._parse_retry_after(retry_after)
            if parsed is not None:
                return parsed

        remaining = response.headers.get("X-RateLimit-Remaining")
        reset = response.headers.get("X-RateLimit-Reset")
        if remaining == "0" and reset:
            try:
                return max(1.0, float(reset) - time.time() + 1.0)
            except (TypeError, ValueError):
                pass

        # GitHub's documented guidance is to wait at least one minute when a
        # secondary limit is returned without Retry-After/reset information.
        return 60.0 * (2 ** attempt)

    @staticmethod
    def _rate_limit_diagnostics(response: requests.Response) -> str:
        names = ("Retry-After", "X-RateLimit-Remaining", "X-RateLimit-Reset", "X-RateLimit-Resource")
        parts = [f"{name}={response.headers.get(name)!r}" for name in names if response.headers.get(name) is not None]
        return "; ".join(parts) if parts else "GitHub did not provide rate-limit timing headers."

    def get(self, url: str, params: dict[str, Any] | None = None) -> requests.Response:
        last_response: requests.Response | None = None
        for attempt in range(self.max_retries + 1):
            response = self.session.get(url, params=params, timeout=self.timeout)
            last_response = response

            if self._is_rate_limited(response):
                diagnostics = self._rate_limit_diagnostics(response)
                if attempt >= self.max_retries:
                    break
                wait_seconds = self._rate_limit_wait(response, attempt)
                if wait_seconds > self.max_wait_seconds:
                    raise GitHubAPIError(
                        "GitHub rate limit requires a longer wait than this run allows. "
                        f"Suggested wait: {wait_seconds:.0f} seconds. {diagnostics} "
                        "Stop requests for now; retry only after the indicated interval."
                    )
                print(
                    f"GitHub rate limit/throttle ({response.status_code}); "
                    f"waiting {wait_seconds:.0f}s before retry {attempt + 1}/{self.max_retries}. "
                    f"{diagnostics}",
                    file=sys.stderr,
                )
                time.sleep(wait_seconds)
                continue

            if not response.ok:
                excerpt = response.text[:800].replace("\n", " ")
                raise GitHubAPIError(
                    f"GitHub API request failed ({response.status_code}) for {response.url}: {excerpt}"
                )
            return response

        if last_response is not None:
            excerpt = last_response.text[:800].replace("\n", " ")
            diagnostics = self._rate_limit_diagnostics(last_response)
            raise GitHubAPIError(
                f"GitHub API remained rate-limited after {self.max_retries + 1} attempts: "
                f"{last_response.url}: {excerpt} {diagnostics}"
            )
        raise GitHubAPIError(f"GitHub API request failed without a response: {url}")

    def fetch_single(self, endpoint: str, output_file: Path) -> dict[str, Any]:
        if not self.force and output_file.exists():
            try:
                cached = json.loads(output_file.read_text(encoding="utf-8"))
                if isinstance(cached, dict):
                    print(f"[cached] {output_file}")
                    return cached
            except (OSError, json.JSONDecodeError):
                print(f"[cache invalid; refetching] {output_file}", file=sys.stderr)

        url = f"{API_BASE}{endpoint}"
        response = self.get(url)
        output_file.parent.mkdir(parents=True, exist_ok=True)
        temporary = output_file.with_suffix(output_file.suffix + ".tmp")
        temporary.write_bytes(response.content)
        temporary.replace(output_file)
        write_json(output_file.with_suffix(".meta.json"), response_metadata(response))
        payload = response.json()
        if not isinstance(payload, dict):
            raise GitHubAPIError(f"Expected a JSON object from {url}")
        return payload

    def fetch_pages(self, endpoint: str, output_dir: Path) -> DownloadSummary:
        completion_file = output_dir / "endpoint_manifest.json"
        if not self.force and completion_file.exists():
            try:
                cached = json.loads(completion_file.read_text(encoding="utf-8"))
                if cached.get("complete") is True:
                    print(f"[cached] {endpoint}")
                    return DownloadSummary(
                        endpoint=endpoint,
                        pages=int(cached["pages"]),
                        records=int(cached["records"]),
                        files=list(cached["files"]),
                    )
            except (OSError, ValueError, KeyError, TypeError):
                pass

        # Resume older runs that wrote page_*.json but did not yet write an
        # endpoint manifest. A final page shorter than 100 records establishes
        # that the previous pagination run reached the end.
        if not self.force and output_dir.exists():
            legacy_pages = sorted(output_dir.glob("page_*.json"))
            if legacy_pages and all(page.exists() and page.with_suffix(".meta.json").exists() for page in legacy_pages):
                legacy_records = 0
                legacy_valid = True
                for expected_number, page in enumerate(legacy_pages, start=1):
                    if page.name != f"page_{expected_number:03d}.json":
                        legacy_valid = False
                        break
                    try:
                        page_payload = json.loads(page.read_text(encoding="utf-8"))
                    except (OSError, json.JSONDecodeError):
                        legacy_valid = False
                        break
                    if not isinstance(page_payload, list):
                        legacy_valid = False
                        break
                    legacy_records += len(page_payload)
                if legacy_valid and len(page_payload) < 100:
                    legacy_summary = DownloadSummary(
                        endpoint=endpoint,
                        pages=len(legacy_pages),
                        records=legacy_records,
                        files=[str(page) for page in legacy_pages],
                    )
                    write_json(completion_file, {
                        "endpoint": endpoint,
                        "complete": True,
                        "pages": legacy_summary.pages,
                        "records": legacy_summary.records,
                        "files": legacy_summary.files,
                        "completed_at_utc": utc_now(),
                        "resumed_from_legacy_cache": True,
                    })
                    print(f"[cached legacy pages] {endpoint}")
                    return legacy_summary

        url = f"{API_BASE}{endpoint}"
        params: dict[str, Any] | None = {"per_page": 100}
        page_number, record_count = 1, 0
        files: list[str] = []
        while url:
            response = self.get(url, params=params)
            output_dir.mkdir(parents=True, exist_ok=True)
            page_file = output_dir / f"page_{page_number:03d}.json"
            temporary = page_file.with_suffix(page_file.suffix + ".tmp")
            temporary.write_bytes(response.content)
            temporary.replace(page_file)
            write_json(page_file.with_suffix(".meta.json"), response_metadata(response))
            files.append(str(page_file))
            payload = response.json()
            if not isinstance(payload, list):
                raise GitHubAPIError(f"Expected JSON list from paginated endpoint {response.url}")
            record_count += len(payload)
            url = response.links.get("next", {}).get("url", "")
            params = None
            page_number += 1

        summary = DownloadSummary(endpoint, page_number - 1, record_count, files)
        write_json(completion_file, {
            "endpoint": endpoint,
            "complete": True,
            "pages": summary.pages,
            "records": summary.records,
            "files": summary.files,
            "completed_at_utc": utc_now(),
        })
        return summary


def collect_http_core(
    output_dir: Path,
    owner: str = DEFAULT_OWNER,
    repo: str = DEFAULT_REPO,
    issue_numbers: tuple[int, ...] = DEFAULT_ISSUES,
    pull_numbers: tuple[int, ...] = DEFAULT_PULLS,
    max_wait_seconds: int = 180,
    max_retries: int = 2,
    force: bool = False,
) -> dict[str, Any]:
    token = os.environ.get("GITHUB_TOKEN")
    client = GitHubClient(
        token=token,
        max_wait_seconds=max_wait_seconds,
        max_retries=max_retries,
        force=force,
    )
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
            "Completed records and paginated endpoints are reused on reruns unless --force is supplied.",
            "No text cleaning, interpretation, annotation or LLM processing is performed.",
            "Requests are serial; secondary rate limits are handled with a minimum 60-second fallback wait.",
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
    parser.add_argument("--max-wait-seconds", type=int, default=180)
    parser.add_argument("--max-retries", type=int, default=2)
    parser.add_argument("--force", action="store_true", help="Ignore cached files and redownload all records")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    try:
        manifest = collect_http_core(
            args.out,
            args.owner,
            args.repo,
            tuple(args.issues),
            tuple(args.pulls),
            args.max_wait_seconds,
            args.max_retries,
            args.force,
        )
    except (GitHubAPIError, requests.RequestException, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    total = sum(item["records"] for item in manifest["paginated_endpoints"])
    print(f"Downloaded HTTP Core records to: {args.out.resolve()}")
    print(f"Paginated records downloaded or reused: {total}")
    print(f"Manifest: {(args.out / 'manifest.json').resolve()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
