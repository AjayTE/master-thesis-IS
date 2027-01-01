import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "corpus" / "experiments" / "proposition_reference_audit_v1"


def read_jsonl(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def test_batch2_is_fully_ratified_with_five_direct_links_and_no_contextual_links():
    rows = read_jsonl(AUDIT / "http004_claim_proposition_source_crosswalk_batch2_adjudicated.jsonl")
    assert len(rows) == 3
    assert {r["claim_id"] for r in rows} == {"HTTP-004-C06", "HTTP-004-C07", "HTTP-004-C08"}
    assert all(r["status"] == r["adjudication_status"] == "researcher_ratified" for r in rows)
    assert sum(len(r["adjudicated_proposition_links"]) for r in rows) == 5
    assert sum(len(r["adjudicated_contextual_proposition_links"]) for r in rows) == 0
    by_id = {r["claim_id"]: r for r in rows}
    assert len(by_id["HTTP-004-C06"]["adjudicated_proposition_links"]) == 2
    assert len(by_id["HTTP-004-C07"]["adjudicated_proposition_links"]) == 3
    assert by_id["HTTP-004-C08"]["adjudicated_proposition_links"] == []
    assert by_id["HTTP-004-C08"]["adjudicated_contextual_proposition_links"] == []
    assert by_id["HTTP-004-C08"]["evidence_ids_without_shared_proposition_pointer"] == [
        "HTTP-004-E01", "HTTP-004-E09"
    ]


def test_effective_crosswalk_has_eight_ratified_claim_rows_and_expected_link_totals():
    rows = read_jsonl(AUDIT / "http004_claim_proposition_source_crosswalk_v2_adjudicated.jsonl")
    assert len(rows) == 8
    assert {r["claim_id"] for r in rows} == {f"HTTP-004-C{i:02d}" for i in range(1, 9)}
    assert all(r["status"] == r["adjudication_status"] == "researcher_ratified" for r in rows)
    assert sum(len(r["adjudicated_proposition_links"]) for r in rows) == 16
    assert sum(len(r["adjudicated_contextual_proposition_links"]) for r in rows) == 2
    assert {r["claim_id"] for r in rows if r["adjudicated_proposition_links"]} == {
        "HTTP-004-C01", "HTTP-004-C03", "HTTP-004-C04",
        "HTTP-004-C05", "HTTP-004-C06", "HTTP-004-C07"
    }


def test_direct_links_preserve_exact_shared_evidence_pointer_semantics():
    rows = read_jsonl(AUDIT / "http004_claim_proposition_source_crosswalk_v2_adjudicated.jsonl")
    for row in rows:
        for link in row["adjudicated_proposition_links"]:
            assert link["adjudication_status"] == "researcher_ratified"
            assert link["relation_semantics"] == "shared_episode_evidence_pointer_not_independent_evidence_claim"
            assert link["evidence_id_overlap"]
            assert set(link["evidence_id_overlap"]).issubset(set(row["episode_evidence_ids"]))
    direct = [link for row in rows for link in row["adjudicated_proposition_links"]]
    candidate_ids = {
        link["proposition_id"] for link in direct
        if link["source_node_status"] == "source_verified_candidate_not_span_gold"
    }
    assert candidate_ids == {
        "HTTP-004-PROP-RFC9110-URI-8000",
        "HTTP-004-PROP-URI-8000-UPSTREAM-MERGE",
        "HTTP-004-PROP-URI-8000-CHANGE-NOTE",
        "HTTP-004-PROP-URI-8000-FINAL-HEAD",
        "HTTP-004-PROP-URI-8000-PR-MERGE"
    }
    assert all(
        link["source_node_status"] == "researcher_ratified_adjudicated_span"
        for link in direct if link["proposition_id"] in {
            "HTTP-004-PROP-98efc3e3c78113abc489",
            "HTTP-004-PROP-dbd441085404e941f80c",
            "HTTP-004-PROP-e862c18618b42a260fa5"
        }
    )


def test_contextual_links_remain_separate_from_direct_pointers():
    rows = {r["claim_id"]: r for r in read_jsonl(
        AUDIT / "http004_claim_proposition_source_crosswalk_v2_adjudicated.jsonl"
    )}
    links = [
        link for claim_id in ("HTTP-004-C01", "HTTP-004-C04")
        for link in rows[claim_id]["adjudicated_contextual_proposition_links"]
    ]
    assert len(links) == 2
    assert all(link["adjudication_status"] == "researcher_ratified_contextual_only" for link in links)
    assert all(link["relation_semantics"] == "contextual_predecessor_reference_not_shared_episode_evidence_pointer" for link in links)
    assert all(link["evidence_id_overlap"] == [] for link in links)
    assert all(link["context_evidence_ids"] == ["HTTP-004-E01"] for link in links)


def test_decision_ledger_and_manifest_record_complete_ratification():
    decisions = read_jsonl(AUDIT / "http004_claim_proposition_source_decisions_v3_adjudicated.jsonl")
    assert len(decisions) == 8
    assert {r["claim_id"] for r in decisions} == {f"HTTP-004-C{i:02d}" for i in range(1, 9)}
    assert all(r["decision"] == "accept_as_proposed" for r in decisions)
    assert all(r["status"] == "researcher_ratified" for r in decisions)
    manifest = json.loads(
        (AUDIT / "http004_claim_proposition_source_crosswalk_manifest_v3.json").read_text()
    )
    assert manifest["status"] == "researcher_ratified_all_eight_claim_rows"
    assert manifest["counts"]["pending_claim_rows"] == 0
    assert manifest["counts"]["ratified_claim_rows"] == 8
    assert manifest["counts"]["adjudicated_direct_pointer_links"] == 16
    assert manifest["counts"]["adjudicated_contextual_links"] == 2
    assert manifest["batches"]["batch_1"]["status"] == "researcher_ratified"
    assert manifest["batches"]["batch_2"]["status"] == "researcher_ratified"


def test_original_proposal_and_initial_pending_ledger_are_preserved_as_history():
    proposal = read_jsonl(AUDIT / "http004_claim_proposition_source_crosswalk_v1_proposed.jsonl")
    pending = read_jsonl(AUDIT / "http004_claim_proposition_source_decisions_v1_proposed.jsonl")
    assert len(proposal) == len(pending) == 8
    assert all(row["status"] == "pending_researcher_review" for row in proposal)
    assert all(row["decision"] == "pending" for row in pending)
    assert all(row["status"] == "pending_researcher_ratification" for row in pending)
