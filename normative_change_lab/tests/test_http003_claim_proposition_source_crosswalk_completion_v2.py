import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "corpus" / "experiments" / "proposition_reference_audit_v1"


def read_jsonl(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def test_batch2_is_fully_ratified_with_three_direct_and_zero_contextual_links():
    rows = read_jsonl(AUDIT / "http003_claim_proposition_source_crosswalk_batch2_adjudicated.jsonl")
    assert len(rows) == 2
    assert {r["claim_id"] for r in rows} == {"HTTP-003-C06", "HTTP-003-C07"}
    assert all(r["status"] == r["adjudication_status"] == "researcher_ratified" for r in rows)
    assert sum(len(r["adjudicated_proposition_links"]) for r in rows) == 3
    assert sum(len(r["adjudicated_contextual_proposition_links"]) for r in rows) == 0
    by_id = {r["claim_id"]: r for r in rows}
    assert len(by_id["HTTP-003-C06"]["adjudicated_proposition_links"]) == 3
    assert by_id["HTTP-003-C07"]["adjudicated_proposition_links"] == []
    assert by_id["HTTP-003-C07"]["adjudicated_contextual_proposition_links"] == []
    assert by_id["HTTP-003-C07"]["evidence_ids_without_shared_proposition_pointer"] == ["HTTP-003-E10"]


def test_effective_crosswalk_has_seven_ratified_rows_and_expected_link_totals():
    rows = read_jsonl(AUDIT / "http003_claim_proposition_source_crosswalk_v2_adjudicated.jsonl")
    assert len(rows) == 7
    assert {r["claim_id"] for r in rows} == {f"HTTP-003-C{i:02d}" for i in range(1, 8)}
    assert all(r["status"] == r["adjudication_status"] == "researcher_ratified" for r in rows)
    assert sum(len(r["adjudicated_proposition_links"]) for r in rows) == 17
    assert sum(len(r["adjudicated_contextual_proposition_links"]) for r in rows) == 1
    assert {r["claim_id"] for r in rows if r["adjudicated_proposition_links"]} == {
        "HTTP-003-C01", "HTTP-003-C03", "HTTP-003-C04", "HTTP-003-C05", "HTTP-003-C06"
    }


def test_direct_links_keep_documentary_pointer_semantics_and_candidate_status():
    rows = read_jsonl(AUDIT / "http003_claim_proposition_source_crosswalk_v2_adjudicated.jsonl")
    links = [l for r in rows for l in r["adjudicated_proposition_links"]]
    assert all(l["adjudication_status"] == "researcher_ratified" for l in links)
    assert all(l["relation_semantics"] == "shared_episode_evidence_pointer_not_independent_evidence_claim" for l in links)
    assert all(l["evidence_id_overlap"] for l in links)
    candidate = {l["proposition_id"] for l in links if l["source_node_status"] == "source_verified_candidate_not_span_gold"}
    assert candidate == {
        "HTTP-003-PROP-CANDIDATE-CAN-VERSION-004",
        "HTTP-003-PROP-CANDIDATE-CAN-VERSION-005",
        "HTTP-003-PROP-CANDIDATE-MAY-VERSION-006",
        "HTTP-003-PROP-CANDIDATE-CAN-VERSION-009",
        "HTTP-003-PROP-RFC9111-VALIDATION-FAILURE",
    }


def test_contextual_notation_link_remains_contextual_only():
    rows = {r["claim_id"]: r for r in read_jsonl(
        AUDIT / "http003_claim_proposition_source_crosswalk_v2_adjudicated.jsonl"
    )}
    link = rows["HTTP-003-C04"]["adjudicated_contextual_proposition_links"][0]
    assert link["proposition_id"] == "HTTP-003-PROP-RFC9111-BCP14-NOTATION"
    assert link["adjudication_status"] == "researcher_ratified_contextual_only"
    assert link["evidence_id_overlap"] == []
    assert link["context_evidence_ids"] == ["HTTP-003-E03"]


def test_consolidated_decision_ledger_and_manifest_have_zero_pending():
    decisions = read_jsonl(AUDIT / "http003_claim_proposition_source_decisions_v3_adjudicated.jsonl")
    assert len(decisions) == 7
    assert all(r["decision"] == "accept_as_proposed" and r["status"] == "researcher_ratified" for r in decisions)
    manifest = json.loads(
        (AUDIT / "http003_claim_proposition_source_crosswalk_manifest_v3.json").read_text()
    )
    assert manifest["status"] == "researcher_ratified_all_seven_claim_rows"
    assert manifest["counts"]["ratified_claim_rows"] == 7
    assert manifest["counts"]["pending_claim_rows"] == 0
    assert manifest["counts"]["adjudicated_direct_pointer_links"] == 17
    assert manifest["counts"]["adjudicated_contextual_links"] == 1
    assert manifest["batches"]["batch_1"]["status"] == "researcher_ratified"
    assert manifest["batches"]["batch_2"]["status"] == "researcher_ratified"


def test_original_proposal_and_initial_pending_ledger_are_preserved():
    proposal = read_jsonl(AUDIT / "http003_claim_proposition_source_crosswalk_v1_proposed.jsonl")
    pending = read_jsonl(AUDIT / "http003_claim_proposition_source_decisions_v1_proposed.jsonl")
    assert len(proposal) == len(pending) == 7
    assert all(r["status"] == "pending_researcher_review" for r in proposal)
    assert all(r["decision"] == "pending" and r["status"] == "pending_researcher_ratification" for r in pending)
