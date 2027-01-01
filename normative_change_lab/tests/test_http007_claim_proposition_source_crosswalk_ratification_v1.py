import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "corpus" / "experiments" / "proposition_reference_audit_v1"


def read_jsonl(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def test_batch1_has_five_researcher_ratified_rows_and_four_direct_one_contextual():
    rows = read_jsonl(AUDIT / "http007_claim_proposition_source_crosswalk_batch1_adjudicated.jsonl")
    assert len(rows) == 5
    assert {row["claim_id"] for row in rows} == {
        "HTTP-007-C01", "HTTP-007-C02", "HTTP-007-C03", "HTTP-007-C04", "HTTP-007-C05"
    }
    assert all(row["status"] == row["adjudication_status"] == "researcher_ratified" for row in rows)
    assert sum(len(row["adjudicated_proposition_links"]) for row in rows) == 4
    assert sum(len(row["adjudicated_contextual_proposition_links"]) for row in rows) == 1


def test_batch1_ratification_preserves_claim_level_treatments():
    rows = {r["claim_id"]: r for r in read_jsonl(AUDIT / "http007_claim_proposition_source_crosswalk_batch1_adjudicated.jsonl")}
    assert rows["HTTP-007-C01"]["adjudicated_proposition_links"] == []
    assert len(rows["HTTP-007-C01"]["adjudicated_contextual_proposition_links"]) == 1
    assert rows["HTTP-007-C01"]["evidence_ids_without_shared_proposition_pointer"] == ["HTTP-007-E01"]
    assert len(rows["HTTP-007-C02"]["adjudicated_proposition_links"]) == 1
    assert len(rows["HTTP-007-C03"]["adjudicated_proposition_links"]) == 1
    assert rows["HTTP-007-C04"]["adjudicated_proposition_links"] == []
    assert rows["HTTP-007-C04"]["adjudicated_contextual_proposition_links"] == []
    assert rows["HTTP-007-C04"]["evidence_ids_without_shared_proposition_pointer"] == ["HTTP-007-E04"]
    assert len(rows["HTTP-007-C05"]["adjudicated_proposition_links"]) == 2


def test_direct_links_are_accepted_exact_shared_evidence_pointers():
    rows = read_jsonl(AUDIT / "http007_claim_proposition_source_crosswalk_batch1_adjudicated.jsonl")
    for row in rows:
        for link in row["adjudicated_proposition_links"]:
            assert link["adjudication_status"] == "researcher_ratified"
            assert link["relation_semantics"] == "shared_episode_evidence_pointer_not_independent_evidence_claim"
            assert link["evidence_id_overlap"]
            assert set(link["evidence_id_overlap"]).issubset(set(row["episode_evidence_ids"]))


def test_contextual_link_is_ratified_contextual_only_not_direct_evidence():
    rows = {r["claim_id"]: r for r in read_jsonl(AUDIT / "http007_claim_proposition_source_crosswalk_batch1_adjudicated.jsonl")}
    link = rows["HTTP-007-C01"]["adjudicated_contextual_proposition_links"][0]
    assert link["adjudication_status"] == "researcher_ratified_contextual_only"
    assert link["evidence_id_overlap"] == []
    assert link["context_evidence_ids"] == ["HTTP-007-E01"]


def test_status_ledger_keeps_batch2_pending():
    rows = {r["claim_id"]: r for r in read_jsonl(AUDIT / "http007_claim_proposition_source_decisions_v2_status.jsonl")}
    assert len(rows) == 8
    for claim_id in ("HTTP-007-C01", "HTTP-007-C02", "HTTP-007-C03", "HTTP-007-C04", "HTTP-007-C05"):
        assert rows[claim_id]["decision"] == "accept_as_proposed"
        assert rows[claim_id]["status"] == "researcher_ratified"
    for claim_id in ("HTTP-007-C06", "HTTP-007-C07", "HTTP-007-C08"):
        assert rows[claim_id]["decision"] == "pending"
        assert rows[claim_id]["status"] == "pending_researcher_ratification"
