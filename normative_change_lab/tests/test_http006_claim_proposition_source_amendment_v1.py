import json
from pathlib import Path

BASE = Path(__file__).parents[1] / "corpus" / "experiments" / "proposition_reference_audit_v1"


def read_jsonl(path: Path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def test_amendment_has_only_four_affected_claims_and_46_pointer_additions():
    rows = read_jsonl(BASE / "http006_claim_proposition_source_amendment_v1_proposed.jsonl")
    assert {row["claim_id"] for row in rows} == {
        "HTTP-006-C05", "HTTP-006-C06", "HTTP-006-C07", "HTTP-006-C09"
    }
    assert len(rows) == 4
    counts = {row["claim_id"]: len(row["proposed_direct_link_additions"]) for row in rows}
    assert counts == {
        "HTTP-006-C05": 4,
        "HTTP-006-C06": 26,
        "HTTP-006-C07": 8,
        "HTTP-006-C09": 8,
    }
    assert sum(counts.values()) == 46
    assert all(row["status"] == "pending_researcher_ratification" for row in rows)


def test_each_addition_is_an_exact_shared_evidence_pointer_to_v6_gold():
    rows = read_jsonl(BASE / "http006_claim_proposition_source_amendment_v1_proposed.jsonl")
    candidates = read_jsonl(BASE / "http006_intermediate_proposition_span_candidates_v1_adjudicated.jsonl")
    provenance_path = Path(__file__).parents[1] / "corpus" / "annotations" / "http006_intermediate_span_provenance_v2_adjudicated.jsonl"
    provenance = read_jsonl(provenance_path)
    cand_by_id = {row["proposition_id"]: row for row in candidates}
    prov_by_id = {row["proposition_id"]: row for row in provenance}
    for row in rows:
        for link in row["proposed_direct_link_additions"]:
            candidate = cand_by_id[link["proposition_id"]]
            source = prov_by_id[link["proposition_id"]]
            assert source["adjudication_status"] == "researcher_ratified"
            assert link["evidence_id_overlap"] == [
                evidence_id for evidence_id in candidate["evidence_ids"]
                if evidence_id in row["source_evidence_ids"]
            ]
            assert link["source_record_ids"] == candidate["source_record_ids"]
            assert link["source_span_sha256"] == candidate["surface_sha256"]
            assert link["git_blob_sha1"] == source["git_blob_sha1"]
            assert link["source_document_sha256"] == source["source_document_sha256"]
            assert link["version_id"] == source["version_id"]
            assert link["version_context_id"] == source["version_context_id"]
            assert link["relation_semantics"] == "shared_episode_evidence_pointer_not_independent_evidence_claim"


def test_discussion_only_e08_is_not_added_and_remains_unmapped():
    rows = read_jsonl(BASE / "http006_claim_proposition_source_amendment_v1_proposed.jsonl")
    for row in rows:
        assert all("HTTP-006-E08" not in link["evidence_id_overlap"] for link in row["proposed_direct_link_additions"])
    assert "HTTP-006-E08" in next(r for r in rows if r["claim_id"] == "HTTP-006-C06")["evidence_ids_without_shared_proposition_pointer_after_ratification"]
    assert "HTTP-006-E08" in next(r for r in rows if r["claim_id"] == "HTTP-006-C07")["evidence_ids_without_shared_proposition_pointer_after_ratification"]


def test_pr_base_and_upstream_sync_are_not_collapsed():
    rows = read_jsonl(BASE / "http006_claim_proposition_source_amendment_v1_proposed.jsonl")
    for claim in ("HTTP-006-C06", "HTTP-006-C09"):
        row = next(r for r in rows if r["claim_id"] == claim)
        links = row["proposed_direct_link_additions"]
        e11 = [link for link in links if link["evidence_id_overlap"] == ["HTTP-006-E11"]]
        assert {link["version_role"] for link in e11} == {"pull_request_base", "upstream_sync_commit"}
        assert {link["version_context_id"] for link in e11} == {"HTTP-006-VERSION-009", "HTTP-006-VERSION-010"}
        assert {link["version_id"] for link in e11}.__len__() == 2


def test_old_ratification_layer_is_not_rewritten_by_amendment_proposal():
    decisions = read_jsonl(BASE / "http006_claim_proposition_source_amendment_decisions_v1_proposed.jsonl")
    assert len(decisions) == 4
    assert all(d["decision"] == "pending" for d in decisions)
    assert all(d["status"] == "pending_researcher_ratification" for d in decisions)
