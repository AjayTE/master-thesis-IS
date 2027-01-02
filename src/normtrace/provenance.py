"""Conservative linkage between curated evidence locators and collected source records.

A match establishes locator provenance only. It does not establish that the source
supports a claim, that an attribution is correct, or that a meeting/working group
reached consensus.
"""
from __future__ import annotations

import re
from collections import Counter
from typing import Any, Iterable, Mapping, Sequence

_COMMIT_URL = re.compile(r"github\.com/([^/]+)/([^/]+)/commit/([0-9a-f]{7,40})(?:[/?#]|$)", re.I)


def _urls(record: Mapping[str, Any]) -> set[str]:
    values = {record.get("canonical_url")}
    raw = record.get("raw_record")
    if isinstance(raw, Mapping):
        values.add(raw.get("html_url"))
        event = raw.get("raw_event")
        if isinstance(event, Mapping):
            values.add(event.get("html_url"))
    return {value.strip() for value in values if isinstance(value, str) and value.strip()}


def _source_id(record: Mapping[str, Any]) -> str:
    return str(record.get("source_record_id") or "")


def link_evidence_to_sources(
    evidence_records: Sequence[Mapping[str, Any]],
    source_records: Sequence[Mapping[str, Any]],
) -> list[dict[str, Any]]:
    """Link evidence locators to unique source records without inferring entailment.

    Exact canonical URL matches take precedence. Commit URLs with abbreviated
    hexadecimal SHAs may match a unique collected commit SHA prefix (7+ chars).
    Ambiguous and unmatched locators remain explicitly unresolved.
    """
    by_url: dict[str, list[Mapping[str, Any]]] = {}
    commits: list[Mapping[str, Any]] = []
    for source in source_records:
        for url in _urls(source):
            by_url.setdefault(url, []).append(source)
        record_type = source.get("record_type")
        if record_type in {"pr_commit", "commit"}:
            commits.append(source)

    links: list[dict[str, Any]] = []
    for evidence in evidence_records:
        evidence_id = str(evidence.get("evidence_id") or "")
        url = evidence.get("url")
        exact = by_url.get(url, []) if isinstance(url, str) else []
        candidates: list[Mapping[str, Any]] = exact
        method = "exact_url"

        if not candidates and isinstance(url, str):
            match = _COMMIT_URL.search(url)
            if match:
                owner, repository, prefix = match.group(1).lower(), match.group(2).lower(), match.group(3).lower()
                candidates = [
                    source for source in commits
                    if str(source.get("record_id") or "").lower().startswith(prefix)
                    and str(source.get("repository") or f"{owner}/{repository}").lower() == f"{owner}/{repository}"
                ]
                method = "unique_commit_sha_prefix"

        unique = {_source_id(candidate): candidate for candidate in candidates if _source_id(candidate)}
        candidate_records = list(unique.values())
        if len(candidate_records) == 1:
            source = candidate_records[0]
            status = "matched"
            selected_id = _source_id(source)
            selected_type = source.get("record_type")
            selected_url = source.get("canonical_url")
            selected_method = method
        elif len(candidate_records) > 1:
            status = "ambiguous"
            selected_id = None
            selected_type = None
            selected_url = None
            selected_method = "ambiguous_candidates"
        else:
            status = "unmatched"
            selected_id = None
            selected_type = None
            selected_url = None
            selected_method = "no_source_match"

        links.append({
            "episode_id": evidence.get("episode_id"),
            "evidence_id": evidence_id,
            "evidence_url": url,
            "evidence_status": evidence.get("evidence_status"),
            "claim_relations": ([{"claim_id": claim_id, "relation": "supports"}
                for claim_id in evidence.get("supports_claim_ids", [])]
                + [{"claim_id": claim_id, "relation": "contradicts"}
                for claim_id in evidence.get("contradicts_claim_ids", [])]),
            "linked_claim_ids": list(evidence.get("supports_claim_ids", []))
                + list(evidence.get("contradicts_claim_ids", [])),
            "match_status": status,
            "match_method": selected_method,
            "source_record_id": selected_id,
            "source_record_type": selected_type,
            "source_record_url": selected_url,
            "candidate_source_record_ids": sorted(_source_id(item) for item in candidate_records),
            "candidate_count": len(candidate_records),
            "interpretation_note": (
                "Locator linkage only; it does not validate semantic support, contradiction, attribution, "
                "or consensus; those remain separate evaluation judgements."
            ),
        })
    return links


def summarise_source_links(links: Iterable[Mapping[str, Any]]) -> dict[str, Any]:
    rows = list(links)
    status_counts = Counter(str(row.get("match_status", "unknown")) for row in rows)
    method_counts = Counter(str(row.get("match_method", "unknown")) for row in rows)
    return {
        "evidence_count": len(rows),
        "matched_count": status_counts.get("matched", 0),
        "ambiguous_count": status_counts.get("ambiguous", 0),
        "unmatched_count": status_counts.get("unmatched", 0),
        "match_methods": dict(sorted(method_counts.items())),
        "by_evidence_status": {
            status: dict(sorted(Counter(
                str(row.get("match_status", "unknown"))
                for row in rows if row.get("evidence_status") == status
            ).items()))
            for status in sorted({str(row.get("evidence_status", "unknown")) for row in rows})
        },
        "scope_note": (
            "A matched source locator does not validate the evidence interpretation "
            "or any evidence-to-claim relation."
        ),
    }
