import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "corpus" / "experiments" / "proposition_reference_audit_v1"


def read_jsonl(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def test_batch1_has_five_researcher_ratified_rows_and_fourteen_direct_one_contextual():
    rows = read_jsonl(AUDIT / "http003_claim_proposition_source_crosswalk_batch1_adjudicated.jsonl")
    assert len(rows) == 5
    assert {r["claim_id"] for r in rows} == {
        "HTTP-003-C01", "HTTP-003-C02", "HTTP-003-C03", "HTTP-003-C04", "HTTP-003-C05"
    }
    assert all(r["status"] == r["adjudication_status"] == "researcher_ratified" for r in rows)
    assert sum(len(r["adjudicated_proposition_links"]) for r in rows) == 14
    assert sum(len(r["adjudicated_contextual_proposition_links"]) for r in rows) == 1


def test_batch1_preserves_claim_level_treatments():
    rows = {r["claim_id"]: r for r in read_jsonl(
        AUDIT / "http003_claim_proposition_source_crosswalk_batch1_adjudicated.jsonl"
    )}
    assert len(rows["HTTP-003-C01"]["adjudicated_proposition_links"]) == 2
    assert rows["HTTP-003-C02"]["adjudicated_proposition_links"] == []
    assert len(rows["HTTP-003-C03"]["adjudicated_proposition_links"]) == 1
    assert len(rows["HTTP-003-C04"]["adjudicated_proposition_links"]) == 5
    assert len(rows["HTTP-003-C04"]["adjudicated_contextual_proposition_links"]) == 1
    assert len(rows["HTTP-003-C05"]["adjudicated_proposition_links"]) == 6


def test_contextual_notation_link_is_not_direct_and_does_not_resolve_modal_force():
    rows = {r["claim_id"]: r for r in read_jsonl(
        AUDIT / "http003_claim_proposition_source_crosswalk_batch1_adjudicated.jsonl"
    )}
    link = rows["HTTP-003-C04"]["adjudicated_contextual_proposition_links"][0]
    assert link["proposition_id"] == "HTTP-003-PROP-RFC9111-BCP14-NOTATION"
    assert link["adjudication_status"] == "researcher_ratified_contextual_only"
    assert link["evidence_id_overlap"] == []
    assert link["context_evidence_ids"] == ["HTTP-003-E03"]
    assert "does not resolve" in link["rationale"]


def test_status_ledger_keeps_batch2_pending_and_proposal_immutable():
    status = {r["claim_id"]: r for r in read_jsonl(
        AUDIT / "http003_claim_proposition_source_decisions_v2_status.jsonl"
    )}
    proposal = read_jsonl(AUDIT / "http003_claim_proposition_source_crosswalk_v1_proposed.jsonl")
    pending = read_jsonl(AUDIT / "http003_claim_proposition_source_decisions_v1_proposed.jsonl")
    assert len(status) == 7
    for claim_id in ("HTTP-003-C01", "HTTP-003-C02", "HTTP-003-C03", "HTTP-003-C04", "HTTP-003-C05"):
        assert status[claim_id]["decision"] == "accept_as_proposed"
        assert status[claim_id]["status"] == "researcher_ratified"
        assert status[claim_id]["ratification_text"] == "Yess sounds good"
    for claim_id in ("HTTP-003-C06", "HTTP-003-C07"):
        assert status[claim_id]["decision"] == "pending"
        assert status[claim_id]["status"] == "pending_researcher_ratification"
    assert all(r["status"] == "pending_researcher_review" for r in proposal)
    assert all(r["decision"] == "pending" for r in pending)


def test_partial_manifest_matches_ratification_totals():
    manifest = json.loads(
        (AUDIT / "http003_claim_proposition_source_crosswalk_manifest_v2.json").read_text()
    )
    assert manifest["status"] == "partially_ratified_batch_1_batch_2_pending"
    assert manifest["counts"]["ratified_claim_rows"] == 5
    assert manifest["counts"]["pending_claim_rows"] == 2
    assert manifest["counts"]["adjudicated_direct_pointer_links"] == 14
    assert manifest["counts"]["adjudicated_contextual_links"] == 1
    assert manifest["counts"]["pending_direct_pointer_proposals"] == 3
