"""Download original HTTP Semantics draft snapshots and metadata pages."""
from __future__ import annotations
import argparse
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
import requests

ARCHIVE_BASE = "https://www.ietf.org/archive/id"
DATATRACKER_BASE = "https://datatracker.ietf.org/doc"
DEFAULT_DRAFTS = (
    "draft-ietf-httpbis-semantics-05",
    "draft-ietf-httpbis-semantics-06",
    "draft-ietf-httpbis-semantics-07",
)


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def sha256_bytes(content: bytes) -> str:
    return hashlib.sha256(content).hexdigest()


def write_json(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def download_drafts(drafts: tuple[str, ...], output_dir: Path) -> dict[str, Any]:
    session = requests.Session()
    session.headers.update({"User-Agent": "from-discussion-to-draft-research/0.2", "Accept": "text/plain, text/html;q=0.9, */*;q=0.8"})
    output_dir.mkdir(parents=True, exist_ok=True)
    records = []
    for draft_name in drafts:
        if not re.fullmatch(r"draft-[A-Za-z0-9-]+-\d{2}", draft_name):
            raise ValueError(f"Unexpected draft identifier format: {draft_name}")
        source_url = f"{ARCHIVE_BASE}/{draft_name}.txt"
        base, revision = draft_name.rsplit("-", 1)
        datatracker_url = f"{DATATRACKER_BASE}/{base}/{revision}/"
        htmlized_url = f"{DATATRACKER_BASE}/html/{draft_name}"
        response = session.get(source_url, timeout=60)
        response.raise_for_status()
        content = response.content
        output_file = output_dir / f"{draft_name}.txt"
        output_file.write_bytes(content)

        optional_pages = []
        for label, url, suffix in (
            ("datatracker", datatracker_url, ".datatracker.html"),
            ("htmlized", htmlized_url, ".html"),
        ):
            try:
                page = session.get(url, timeout=60)
                status = page.status_code
                error = None if page.ok else page.text[:500]
                if page.ok:
                    (output_dir / f"{draft_name}{suffix}").write_bytes(page.content)
            except requests.RequestException as exc:
                status, error = None, str(exc)
            optional_pages.append({"type": label, "url": url, "status": status, "error": error})

        records.append({
            "draft_name": draft_name, "source_url": source_url,
            "datatracker_url": datatracker_url, "htmlized_url": htmlized_url,
            "fetched_at_utc": utc_now(), "http_status": response.status_code,
            "content_type": response.headers.get("Content-Type"),
            "file": str(output_file), "size_bytes": len(content),
            "sha256": sha256_bytes(content), "optional_pages": optional_pages,
        })
        print(f"Downloaded {draft_name}: {len(content):,} bytes")

    manifest = {"project": "From Discussion to Draft", "dataset": "HTTP Semantics draft snapshots", "fetched_at_utc": utc_now(), "records": records}
    write_json(output_dir / "manifest.json", manifest)
    return manifest


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=Path("data/raw/ietf/http-semantics"))
    parser.add_argument("--drafts", nargs="+", default=list(DEFAULT_DRAFTS))
    args = parser.parse_args()
    try:
        manifest = download_drafts(tuple(args.drafts), args.out)
    except (requests.RequestException, ValueError) as exc:
        print(f"ERROR downloading IETF document: {exc}", file=sys.stderr)
        return 1
    print(f"Downloaded {len(manifest['records'])} draft(s) to: {args.out.resolve()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
