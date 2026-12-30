"""Validate and materialise auditable claim--evidence--change graphs.

The module uses plain dictionaries/JSONL to keep the project dependency-light.
It is deliberately a provenance layer: it does not infer that a source proves
or refutes a claim merely because a link exists.
"""
from __future__ import annotations

from collections import Counter
from dataclasses import dataclass, asdict
from typing import Any, Iterable, Mapping, Sequence


@dataclass(frozen=True)
class ValidationIssue:
    severity: str
    code: str
    record_id: str
    message: str

    def to_dict(self) -> dict[str, str]:
        return asdict(self)


def _index_unique(records: Sequence[Mapping[str, Any]], key: str, kind: str,
                  issues: list[ValidationIssue]) -> dict[str, Mapping[str, Any]]:
    out: dict[str, Mapping[str, Any]] = {}
    for i, record in enumerate(records):
        rid = str(record.get(key, "")).strip()
        if not rid:
            issues.append(ValidationIssue("error", f"missing_{key}", f"{kind}[{i}]", f"Missing {key}."))
        elif rid in out:
            issues.append(ValidationIssue("error", f"duplicate_{kind}_id", rid, f"Duplicate {kind} identifier {rid}."))
        else:
            out[rid] = record
    return out


def validate_episode_bundle(
    episode: Mapping[str, Any],
    claims: Sequence[Mapping[str, Any]],
    evidence: Sequence[Mapping[str, Any]],
    changes: Sequence[Mapping[str, Any]] = (),
) -> list[ValidationIssue]:
    """Check IDs, episode ownership and evidence/change references."""
    issues: list[ValidationIssue] = []
    episode_id = str(episode.get("episode_id", "")).strip()
    if not episode_id:
        return [ValidationIssue("error", "missing_episode_id", "episode", "Episode needs episode_id.")]

    claim_by_id = _index_unique(claims, "claim_id", "claim", issues)
    evidence_by_id = _index_unique(evidence, "evidence_id", "evidence", issues)
    change_by_id = _index_unique(changes, "change_id", "change", issues)

    for claim_id, claim in claim_by_id.items():
        if claim.get("episode_id") != episode_id:
            issues.append(ValidationIssue("error", "claim_episode_mismatch", claim_id, "Claim belongs to a different episode."))
        for evidence_id in claim.get("evidence_ids", []):
            if evidence_id not in evidence_by_id:
                issues.append(ValidationIssue("error", "missing_claim_evidence", claim_id, f"Unknown evidence_id {evidence_id}."))

    for evidence_id, item in evidence_by_id.items():
        if item.get("episode_id") != episode_id:
            issues.append(ValidationIssue("error", "evidence_episode_mismatch", evidence_id, "Evidence belongs to a different episode."))
        if not item.get("url"):
            issues.append(ValidationIssue("warning", "evidence_without_url", evidence_id, "No stable source URL recorded."))
        if not item.get("evidence_status"):
            issues.append(ValidationIssue("warning", "evidence_status_missing", evidence_id, "Evidence status is not recorded."))
        for claim_id in item.get("supports_claim_ids", []):
            if claim_id not in claim_by_id:
                issues.append(ValidationIssue("error", "missing_supported_claim", evidence_id, f"Unknown claim_id {claim_id}."))
        for claim_id in item.get("contradicts_claim_ids", []):
            if claim_id not in claim_by_id:
                issues.append(ValidationIssue("error", "missing_contradicted_claim", evidence_id, f"Unknown claim_id {claim_id}."))
        overlap = set(item.get("supports_claim_ids", [])) & set(item.get("contradicts_claim_ids", []))
        if overlap:
            issues.append(ValidationIssue("warning", "same_evidence_supports_and_contradicts", evidence_id, f"Review mixed relation for {sorted(overlap)}."))

    for change_id, change in change_by_id.items():
        if change.get("episode_id") != episode_id:
            issues.append(ValidationIssue("error", "change_episode_mismatch", change_id, "Change belongs to a different episode."))
        for field in ("from_claim_id", "to_claim_id"):
            claim_id = change.get(field)
            if claim_id and claim_id not in claim_by_id:
                issues.append(ValidationIssue("error", "missing_change_claim", change_id, f"Unknown {field}: {claim_id}."))
        for evidence_id in change.get("evidence_ids", []):
            if evidence_id not in evidence_by_id:
                issues.append(ValidationIssue("error", "missing_change_evidence", change_id, f"Unknown evidence_id {evidence_id}."))

    # Claims without any evidence and evidence records that point to no claim are
    # review warnings, not fatal errors: contextual sources can be useful without
    # directly proving one proposition.
    for claim_id, claim in claim_by_id.items():
        if not claim.get("evidence_ids"):
            issues.append(ValidationIssue("warning", "claim_without_evidence", claim_id, "Claim has no linked evidence."))
    for evidence_id, item in evidence_by_id.items():
        if not item.get("supports_claim_ids") and not item.get("contradicts_claim_ids"):
            issues.append(ValidationIssue("warning", "evidence_without_claim_link", evidence_id, "Evidence has no explicit claim link."))
    return issues


def build_evidence_graph(
    episode: Mapping[str, Any],
    claims: Sequence[Mapping[str, Any]],
    evidence: Sequence[Mapping[str, Any]],
    changes: Sequence[Mapping[str, Any]] = (),
) -> dict[str, Any]:
    """Return a deterministic serialisable graph for inspection/visualisation."""
    nodes: list[dict[str, Any]] = []
    edges: list[dict[str, Any]] = []
    episode_id = str(episode["episode_id"])
    nodes.append({"id": episode_id, "type": "episode", "label": episode.get("title", episode_id)})
    for claim in sorted(claims, key=lambda x: str(x.get("claim_id", ""))):
        cid = str(claim["claim_id"])
        nodes.append({"id": cid, "type": "claim", "label": claim.get("text", cid), "status": claim.get("status")})
        edges.append({"source": episode_id, "target": cid, "type": "contains"})
    for item in sorted(evidence, key=lambda x: str(x.get("evidence_id", ""))):
        eid = str(item["evidence_id"])
        nodes.append({"id": eid, "type": "evidence", "label": item.get("source_id", eid), "source_type": item.get("source_type")})
        edges.append({"source": episode_id, "target": eid, "type": "contains"})
        for cid in item.get("supports_claim_ids", []):
            edges.append({"source": eid, "target": cid, "type": "supports"})
        for cid in item.get("contradicts_claim_ids", []):
            edges.append({"source": eid, "target": cid, "type": "contradicts"})
    for change in sorted(changes, key=lambda x: str(x.get("change_id", ""))):
        change_id = str(change["change_id"])
        nodes.append({"id": change_id, "type": "change", "label": change.get("label", change_id), "dimensions": change.get("dimensions", [])})
        edges.append({"source": episode_id, "target": change_id, "type": "contains"})
        if change.get("from_claim_id"):
            edges.append({"source": change["from_claim_id"], "target": change_id, "type": "from_state"})
        if change.get("to_claim_id"):
            edges.append({"source": change_id, "target": change["to_claim_id"], "type": "to_state"})
        for eid in change.get("evidence_ids", []):
            edges.append({"source": eid, "target": change_id, "type": "evidences_change"})
    return {"episode_id": episode_id, "nodes": nodes, "edges": edges}


def summarise_validation(issues: Iterable[ValidationIssue]) -> dict[str, Any]:
    items = list(issues)
    counts = Counter(issue.severity for issue in items)
    by_code = Counter(issue.code for issue in items)
    return {"valid": counts.get("error", 0) == 0, "counts": dict(counts), "by_code": dict(by_code), "issues": [i.to_dict() for i in items]}
