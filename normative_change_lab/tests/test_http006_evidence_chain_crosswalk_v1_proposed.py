import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "corpus" / "experiments" / "proposition_reference_audit_v1"


def read_jsonl(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def test_http006_discussion_proposal_joins_all_sixteen_units_and_claim_ids():
    rows = read_jsonl(AUDIT / "http006_discussion_claim_crosswalk_v1_proposed.jsonl")
    assert len(rows) == 16
    assert {row["annotation_id"] for row in rows} == {f"DM-{i:03d}" for i in range(1, 17)}
    assert all(row["proposal_status"] == "pending_researcher_ratification" for row in rows)
    valid_claims = {f"HTTP-006-C{i:02d}" for i in range(1, 10)}
    assert all(link["claim_id"] in valid_claims for row in rows for link in row["proposed_claim_links"])


def test_no_claim_rows_are_explicitly_explained_and_no_direct_evidence_is_invented():
    rows = read_jsonl(AUDIT / "http006_discussion_claim_crosswalk_v1_proposed.jsonl")
    for row in rows:
        if not row["proposed_claim_links"]:
            assert row.get("no_claim_alignment_reason")
    no_link = [row for row in rows if row["episode_evidence_trace"]["status"] == "no_exact_individual_episode_evidence_link"]
    assert len(no_link) == 12
    assert all(not row["episode_evidence_trace"]["links"] for row in no_link)


def test_claim_proposition_crosswalk_uses_only_exact_evidence_intersections_for_direct_links():
    rows = read_jsonl(AUDIT / "http006_claim_proposition_source_crosswalk_v1_proposed.jsonl")
    for row in rows:
        claim_evidence = set(row["episode_evidence_ids"])
        for link in row["proposed_proposition_links"]:
            assert link["evidence_id_overlap"]
            assert set(link["evidence_id_overlap"]).issubset(claim_evidence)
            assert link["relation_semantics"] == "shared_episode_evidence_pointer_not_independent_evidence_claim"



def test_http006_adjudicated_crosswalk_records_two_ratified_batches_without_promoting_context_links():
    rows = read_jsonl(AUDIT / "http006_discussion_claim_crosswalk_v1_adjudicated.jsonl")
    assert len(rows) == 16
    assert {row["annotation_id"] for row in rows} == {f"DM-{i:03d}" for i in range(1, 17)}
    assert all(row["adjudication_status"] == "researcher_ratified" for row in rows)
    by_id = {row["annotation_id"]: row for row in rows}
    assert [link["claim_id"] for link in by_id["DM-006"]["adjudicated_claim_links"]] == ["HTTP-006-C06"]
    assert [link["claim_id"] for link in by_id["DM-007"]["adjudicated_claim_links"]] == ["HTTP-006-C06"]
    assert by_id["DM-008"]["adjudicated_claim_links"][0]["claim_id"] == "HTTP-006-C06"
    assert by_id["DM-008"]["adjudicated_claim_links"][0]["proposed_strength"] == "low"
    assert by_id["DM-009"]["adjudicated_claim_links"] == []
    assert by_id["DM-010"]["adjudicated_claim_links"] == []
    assert all(row["adjudicated_proposition_context_ids"] == [] for row in rows)


def test_http006_decision_ledger_has_all_sixteen_units_ratified():
    rows = read_jsonl(AUDIT / "http006_discussion_claim_decisions_v1.jsonl")
    assert len(rows) == 16
    ratified = [row for row in rows if row["status"] == "researcher_ratified"]
    pending = [row for row in rows if row["status"] == "pending_researcher_ratification"]
    assert len(ratified) == 16
    assert pending == []
    for batch_number, start, end in [(1, 1, 5), (2, 6, 10), (3, 11, 15), (4, 16, 16)]:
        batch = {row["annotation_id"]: row for row in ratified if row["review_batch"] == f"batch_{batch_number}"}
        assert set(batch) == {f"DM-{i:03d}" for i in range(start, end + 1)}
        assert all(row["decision"] == "accept_as_proposed" for row in batch.values())



def test_http006_adjudicated_crosswalk_records_three_ratified_batches_and_preserves_dm012_interpretive_caveat():
    rows = read_jsonl(AUDIT / "http006_discussion_claim_crosswalk_v1_adjudicated.jsonl")
    assert len(rows) == 16
    assert {row["annotation_id"] for row in rows} == {f"DM-{i:03d}" for i in range(1, 17)}
    assert all(row["adjudication_status"] == "researcher_ratified" for row in rows)
    by_id = {row["annotation_id"]: row for row in rows}
    expected = {
        "DM-011": ["HTTP-006-C07"],
        "DM-012": ["HTTP-006-C07", "HTTP-006-C09"],
        "DM-013": ["HTTP-006-C06", "HTTP-006-C07"],
        "DM-014": ["HTTP-006-C07"],
        "DM-015": ["HTTP-006-C07"],
    }
    for annotation_id, claim_ids in expected.items():
        assert [link["claim_id"] for link in by_id[annotation_id]["adjudicated_claim_links"]] == claim_ids
    assert by_id["DM-012"]["adjudication_rationale"].find("not evidence of causal adoption") >= 0
    assert by_id["DM-011"]["episode_evidence_trace"]["status"] == "named_member_of_aggregate_review_evidence"
    assert by_id["DM-012"]["episode_evidence_trace"]["status"] == "named_member_of_aggregate_review_evidence"
    assert by_id["DM-013"]["episode_evidence_trace"]["status"] == "named_member_of_aggregate_review_evidence"
    assert all(row["adjudicated_proposition_context_ids"] == [] for row in rows)


def test_http006_decision_ledger_has_fifteen_ratified_and_one_pending_unit():
    rows = read_jsonl(AUDIT / "http006_discussion_claim_decisions_v1.jsonl")
    assert len(rows) == 16
    ratified = [row for row in rows if row["status"] == "researcher_ratified"]
    pending = [row for row in rows if row["status"] == "pending_researcher_ratification"]
    assert len(ratified) == 16
    assert pending == []
    batch3 = {row["annotation_id"]: row for row in ratified if row["review_batch"] == "batch_3"}
    assert set(batch3) == {f"DM-{i:03d}" for i in range(11, 16)}
    assert all(row["decision"] == "accept_as_proposed" for row in batch3.values())



def test_http006_final_ratification_covers_all_discussion_units_and_keeps_proposition_layer_pending():
    adjudicated = read_jsonl(AUDIT / "http006_discussion_claim_crosswalk_v1_adjudicated.jsonl")
    decisions = read_jsonl(AUDIT / "http006_discussion_claim_decisions_v1.jsonl")
    proposed = read_jsonl(AUDIT / "http006_discussion_claim_crosswalk_v1_proposed.jsonl")
    assert len(adjudicated) == 16
    assert len(decisions) == 16
    assert len(proposed) == 16
    assert {row["annotation_id"] for row in adjudicated} == {f"DM-{i:03d}" for i in range(1, 17)}
    assert all(row["adjudication_status"] == "researcher_ratified" for row in adjudicated)
    by_id = {row["annotation_id"]: row for row in adjudicated}
    assert [link["claim_id"] for link in by_id["DM-016"]["adjudicated_claim_links"]] == ["HTTP-006-C07"]
    assert by_id["DM-016"]["episode_evidence_trace"]["status"] == "no_exact_individual_episode_evidence_link"
    assert by_id["DM-016"]["adjudicated_proposition_context_ids"] == []
    assert len([link for row in adjudicated for link in row["adjudicated_claim_links"]]) == 17
    assert all(row["status"] == "researcher_ratified" for row in decisions)
    assert all(row["proposal_status"] == "pending_researcher_ratification" for row in proposed)
