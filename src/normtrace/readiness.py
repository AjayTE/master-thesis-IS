"""Corpus readiness profiling without collapsing provenance or epistemic status."""
from __future__ import annotations

from collections import Counter
from pathlib import Path
from typing import Any, Mapping, Sequence

from .corpus import load_episode_bundles
from .evidence_graph import validate_episode_bundle, summarise_validation


def _counts(rows: Sequence[Mapping[str, Any]], field: str) -> dict[str, int]:
    return dict(sorted(Counter(str(row.get(field) or "missing") for row in rows).items()))


def profile_corpus(project_root: str | Path) -> dict[str, Any]:
    """Profile all canonical episode bundles and expose verification flags.

    This is a coverage/readiness inventory, not a quality score or a semantic
    validation. Flags are derived from recorded provenance/status metadata only.
    """
    root = Path(project_root)
    bundles = load_episode_bundles(root / "corpus" / "episodes")
    if not bundles:
        raise ValueError(f"No structured episode bundles found under {root / 'corpus' / 'episodes'}")

    episode_rows: list[dict[str, Any]] = []
    total_claims = total_evidence = total_changes = 0
    total_inherited_evidence = total_inherited_claims = 0
    total_claims_without_evidence = total_evidence_without_claim_links = 0
    total_changes_without_evidence = total_validation_errors = total_validation_warnings = 0
    all_evidence: list[Mapping[str, Any]] = []
    all_claims: list[Mapping[str, Any]] = []
    all_changes: list[Mapping[str, Any]] = []

    for bundle in bundles:
        episode = bundle["episode"]
        claims = bundle["claims"]
        evidence = bundle["evidence"]
        changes = bundle["changes"]
        episode_id = str(episode.get("episode_id") or "unknown")
        total_claims += len(claims)
        total_evidence += len(evidence)
        total_changes += len(changes)
        all_claims.extend(claims)
        all_evidence.extend(evidence)
        all_changes.extend(changes)

        inherited_evidence = sum(
            1 for row in evidence
            if "inherited" in str(row.get("evidence_status") or "").lower()
        )
        inherited_claims = sum(
            1 for row in claims
            if "inherited" in str(row.get("status") or "").lower()
        )
        claims_without_evidence = sum(1 for row in claims if not row.get("evidence_ids"))
        evidence_without_claim_links = sum(
            1 for row in evidence
            if not row.get("supports_claim_ids") and not row.get("contradicts_claim_ids")
        )
        changes_without_evidence = sum(1 for row in changes if not row.get("evidence_ids"))

        validation = summarise_validation(
            validate_episode_bundle(episode, claims, evidence, changes)
        )
        total_inherited_evidence += inherited_evidence
        total_inherited_claims += inherited_claims
        total_claims_without_evidence += claims_without_evidence
        total_evidence_without_claim_links += evidence_without_claim_links
        total_changes_without_evidence += changes_without_evidence
        total_validation_errors += validation["counts"].get("error", 0)
        total_validation_warnings += validation["counts"].get("warning", 0)

        statuses = [str(row.get("status") or "") for row in changes]
        coverage = str(episode.get("evidence_coverage") or "")
        screening = str(episode.get("screening_status") or "")
        status_text = " ".join(statuses).lower() + " " + coverage.lower()
        flags: list[str] = []
        if inherited_evidence:
            flags.append("inherited_evidence_requires_reverification")
        if inherited_claims:
            flags.append("inherited_claim_reconstruction_requires_reverification")
        if "pending" in status_text or "unresolved" in status_text or "inherited" in status_text:
            flags.append("document_lineage_or_source_resolution_pending")
        if "boundary" in screening.lower():
            flags.append("boundary_case_requires_inclusion_adjudication")
        if not episode.get("related_issue_ids"):
            flags.append("issue_reference_not_recorded")
        if not validation["valid"]:
            flags.append("structural_integrity_errors")

        episode_rows.append({
            "episode_id": episode_id,
            "title": episode.get("title"),
            "related_issue_ids": episode.get("related_issue_ids", []),
            "candidate_prs": episode.get("candidate_prs", []),
            "screening_status": screening,
            "evidence_coverage": coverage,
            "claim_count": len(claims),
            "evidence_count": len(evidence),
            "change_count": len(changes),
            "claim_status_counts": _counts(claims, "status"),
            "claim_type_counts": _counts(claims, "claim_type"),
            "evidence_status_counts": _counts(evidence, "evidence_status"),
            "evidence_source_type_counts": _counts(evidence, "source_type"),
            "change_status_counts": _counts(changes, "status"),
            "inherited_evidence_count": inherited_evidence,
            "inherited_claim_count": inherited_claims,
            "claims_without_evidence_count": claims_without_evidence,
            "evidence_without_claim_links_count": evidence_without_claim_links,
            "changes_without_evidence_count": changes_without_evidence,
            "structural_validation": validation,
            "readiness_flags": flags,
        })

    evidence_status_counts = _counts(all_evidence, "evidence_status")
    source_type_counts = _counts(all_evidence, "source_type")
    claim_status_counts = _counts(all_claims, "status")
    change_status_counts = _counts(all_changes, "status")
    summary = {
        "episode_count": len(episode_rows),
        "claim_count": total_claims,
        "evidence_count": total_evidence,
        "change_count": total_changes,
        "inherited_evidence_count": total_inherited_evidence,
        "inherited_claim_count": total_inherited_claims,
        "claims_without_evidence_count": total_claims_without_evidence,
        "evidence_without_claim_links_count": total_evidence_without_claim_links,
        "changes_without_evidence_count": total_changes_without_evidence,
        "structural_error_count": total_validation_errors,
        "structural_warning_count": total_validation_warnings,
        "evidence_status_counts": evidence_status_counts,
        "evidence_source_type_counts": source_type_counts,
        "claim_status_counts": claim_status_counts,
        "change_status_counts": change_status_counts,
    }
    return {
        "report_version": "1.0.0",
        "project_root": str(root),
        "summary": summary,
        "episodes": sorted(episode_rows, key=lambda row: row["episode_id"]),
        "scope_note": (
            "Coverage and status inventory only. Structural validation checks IDs and references; "
            "it does not establish semantic entailment, source completeness, causal lineage, "
            "normative-change correctness, or working-group consensus. Readiness flags expose "
            "recorded verification work; they are not model-derived quality scores."
        ),
    }


def render_markdown(report: Mapping[str, Any]) -> str:
    summary = report["summary"]
    lines = [
        "# Corpus readiness and provenance profile",
        "",
        f"**Report version:** {report['report_version']}",
        "",
        "## Corpus totals",
        "",
        f"- Episodes: {summary['episode_count']}",
        f"- Historical/interpretive claims: {summary['claim_count']}",
        f"- Curated evidence records: {summary['evidence_count']}",
        f"- Recorded change candidates/events: {summary['change_count']}",
        f"- Inherited evidence records: {summary['inherited_evidence_count']}",
        f"- Claims with inherited status: {summary['inherited_claim_count']}",
        f"- Claims without evidence IDs: {summary['claims_without_evidence_count']}",
        f"- Evidence without claim links: {summary['evidence_without_claim_links_count']}",
        f"- Changes without evidence IDs: {summary['changes_without_evidence_count']}",
        f"- Structural validation errors / warnings: {summary['structural_error_count']} / {summary['structural_warning_count']}",
        "",
        "## Episode-level coverage",
        "",
        "| Episode | Claims | Evidence | Changes | Inherited evidence | Screening status | Readiness flags |",
        "|---|---:|---:|---:|---:|---|---|",
    ]
    for row in report["episodes"]:
        issue = ", ".join(str(value) for value in row["related_issue_ids"]) or "not recorded"
        flags = ", ".join(row["readiness_flags"]) or "none recorded"
        lines.append(
            f"| {row['episode_id']} — {row['title']} (issues: {issue}) | "
            f"{row['claim_count']} | {row['evidence_count']} | {row['change_count']} | "
            f"{row['inherited_evidence_count']} | {row['screening_status']} | {flags} |"
        )
    lines.extend(["", "## Evidence provenance status", ""])
    lines.append("| Status | Count |")
    lines.append("|---|---:|")
    for status, count in summary["evidence_status_counts"].items():
        lines.append(f"| {status} | {count} |")
    lines.extend(["", "## Evidence source genres", ""])
    lines.append("| Source type | Count |")
    lines.append("|---|---:|")
    for source_type, count in summary["evidence_source_type_counts"].items():
        lines.append(f"| {source_type} | {count} |")
    lines.extend(["", "## Change-record statuses", ""])
    lines.append("| Status | Count |")
    lines.append("|---|---:|")
    for status, count in summary["change_status_counts"].items():
        lines.append(f"| {status} | {count} |")
    lines.extend(["", "## Interpretation boundary", "", report["scope_note"], ""])
    return "\n".join(lines)
