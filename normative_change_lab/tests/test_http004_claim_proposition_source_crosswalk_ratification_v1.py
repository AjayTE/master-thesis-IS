import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "corpus" / "experiments" / "proposition_reference_audit_v1"


def read_jsonl(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def test_batch1_has_five_researcher_ratified_rows_and_eleven_direct_two_contextual():
    rows = read_jsonl(AUDIT / "http004_claim_proposition_source_crosswalk_batch1_adjudicated.jsonl")
    assert len(rows) == 5
    assert {row["claim_id"] for row in rows} == {
        "HTTP-004-C01", "HTTP-004-C02", "HTTP-004-C03", "HTTP-004-C04", "HTTP-004-C05"
    }
    assert all(row["status"] == row["adjudication_status"] == "researcher_ratified" for row in rows)
    assert sum(len(row["adjudicated_proposition_links"]) for row in rows) == 11
    assert sum(len(row["adjudicated_contextual_proposition_links"]) for row in rows) == 2


def test_ratification_preserves_claim_level_treatments():
    rows = {r["claim_id"]: r for r in read_jsonl(AUDIT / "http004_claim_proposition_source_crosswalk_batch1_adjudicated.jsonl")}
    assert len(rows["HTTP-004-C01"]["adjudicated_proposition_links"]) == 2
    assert len(rows["HTTP-004-C01"]["adjudicated_contextual_proposition_links"]) == 1
    assert rows["HTTP-004-C01"]["evidence_ids_without_shared_proposition_pointer"] == ["HTTP-004-E01"]
    assert rows["HTTP-004-C02"]["adjudicated_proposition_links"] == []
    assert rows["HTTP-004-C02"]["adjudicated_contextual_proposition_links"] == []
    assert len(rows["HTTP-004-C03"]["adjudicated_proposition_links"]) == 1
    assert rows["HTTP-004-C04"]["evidence_ids_without_shared_proposition_pointer"] == ["HTTP-004-E01"]
    assert len(rows["HTTP-004-C04"]["adjudicated_proposition_links"]) == 6
    assert len(rows["HTTP-004-C04"]["adjudicated_contextual_proposition_links"]) == 1
    assert len(rows["HTTP-004-C05"]["adjudicated_proposition_links"]) == 2


def test_direct_links_are_accepted_shared_evidence_pointers():
    rows = read_jsonl(AUDIT / "http004_claim_proposition_source_crosswalk_batch1_adjudicated.jsonl")
    for row in rows:
        for link in row["adjudicated_proposition_links"]:
            assert link["adjudication_status"] == "researcher_ratified"
            assert link["relation_semantics"] == "shared_episode_evidence_pointer_not_independent_evidence_claim"
            assert link["evidence_id_overlap"]
            assert set(link["evidence_id_overlap"]).issubset(set(row["episode_evidence_ids"]))


def test_contextual_links_are_ratified_contextual_only_not_direct_evidence():
    rows = {r["claim_id"]: r for r in read_jsonl(AUDIT / "http004_claim_proposition_source_crosswalk_batch1_adjudicated.jsonl")}
    links = [
        link for claim in ("HTTP-004-C01", "HTTP-004-C04")
        for link in rows[claim]["adjudicated_contextual_proposition_links"]
    ]
    assert len(links) == 2
    assert all(link["adjudication_status"] == "researcher_ratified_contextual_only" for link in links)
    assert all(link["evidence_id_overlap"] == [] for link in links)
    assert all(link["context_evidence_ids"] == ["HTTP-004-E01"] for link in links)


def test_status_ledger_keeps_batch2_pending_and_preserves_original_proposal():
    status = {r["claim_id"]: r for r in read_jsonl(AUDIT / "http004_claim_proposition_source_decisions_v2_status.jsonl")}
    proposal = read_jsonl(AUDIT / "http004_claim_proposition_source_crosswalk_v1_proposed.jsonl")
    pending_ledger = {r["claim_id"]: r for r in read_jsonl(AUDIT / "http004_claim_proposition_source_decisions_v1_proposed.jsonl")}
    assert len(status) == 8
    for claim_id in ("HTTP-004-C01", "HTTP-004-C02", "HTTP-004-C03", "HTTP-004-C04", "HTTP-004-C05"):
        assert status[claim_id]["decision"] == "accept_as_proposed"
        assert status[claim_id]["status"] == "researcher_ratified"
        assert status[claim_id]["ratification_text"] == "Yess Agree"
    for claim_id in ("HTTP-004-C06", "HTTP-004-C07", "HTTP-004-C08"):
        assert status[claim_id]["decision"] == "pending"
        assert status[claim_id]["status"] == "pending_researcher_ratification"
    assert all(row["status"] == "pending_researcher_review" for row in proposal)
    assert all(row["decision"] == "pending" for row in pending_ledger)
