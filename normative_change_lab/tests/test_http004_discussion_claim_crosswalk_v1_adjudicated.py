import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "corpus" / "experiments" / "proposition_reference_audit_v1"
CROSSWALK = AUDIT / "HTTP-004_discussion_claim_crosswalk_v1_adjudicated.jsonl"
DECISIONS = AUDIT / "HTTP-004_discussion_claim_decisions_v1.jsonl"
GOLD = ROOT / "corpus" / "annotations" / "adjudicated_propositions_v4.jsonl"


def read_jsonl(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def test_crosswalk_retains_twenty_rows_and_only_ratifies_first_two_batches():
    rows = read_jsonl(CROSSWALK)
    assert len(rows) == 20
    assert [x["annotation_id"] for x in rows] == [f"DM-{i:03d}" for i in range(1, 21)]
    assert sum(x["adjudication_status"] == "researcher_ratified" for x in rows) == 10
    assert all(x["adjudication_status"] == "pending_researcher_ratification" for x in rows[10:])


def test_dm002_is_revised_to_c08_only_and_not_c01():
    rows = {x["annotation_id"]: x for x in read_jsonl(CROSSWALK)}
    dm002 = rows["DM-002"]
    assert [x["claim_id"] for x in dm002["adjudicated_claim_links"]] == ["HTTP-004-C08"]
    assert dm002["decision_id"] == "HTTP-004-DM-002-DEC-01"


def test_first_batch_ratified_links_are_as_recorded():
    rows = {x["annotation_id"]: x for x in read_jsonl(CROSSWALK)}
    expected = {
        "DM-001": ["HTTP-004-C01"],
        "DM-003": ["HTTP-004-C01", "HTTP-004-C08"],
        "DM-004": ["HTTP-004-C08"],
        "DM-005": ["HTTP-004-C08"],
    }
    for annotation_id, claim_ids in expected.items():
        assert [x["claim_id"] for x in rows[annotation_id]["adjudicated_claim_links"]] == claim_ids
        assert rows[annotation_id]["adjudication_status"] == "researcher_ratified"


def test_second_batch_all_ratified_to_c08_without_focal_propositions():
    rows = {x["annotation_id"]: x for x in read_jsonl(CROSSWALK)}
    for number in range(6, 11):
        row = rows[f"DM-{number:03d}"]
        assert [x["claim_id"] for x in row["adjudicated_claim_links"]] == ["HTTP-004-C08"]
        assert row["adjudication_status"] == "researcher_ratified"
        assert row["adjudicated_focal_proposition_ids"] == []


def test_decision_ledger_contains_ten_ratified_rows():
    decisions = read_jsonl(DECISIONS)
    assert len(decisions) == 10
    assert all(x["status"] == "researcher_ratified" for x in decisions)
    assert {x["annotation_id"] for x in decisions} == {f"DM-{i:03d}" for i in range(1, 11)}


def test_evidence_bundle_membership_and_missing_link_counts_are_preserved():
    rows = read_jsonl(CROSSWALK)
    counts = {}
    for row in rows:
        status = row["episode_evidence_trace"]["status"]
        counts[status] = counts.get(status, 0) + 1
    assert counts == {
        "same_issue_opening_source_match": 1,
        "named_member_of_aggregate_discussion_bundle": 15,
        "no_exact_individual_episode_evidence_link": 4,
    }
    dm006 = next(x for x in rows if x["annotation_id"] == "DM-006")
    assert dm006["episode_evidence_trace"]["status"] == "no_exact_individual_episode_evidence_link"


def test_proposition_span_gold_is_unchanged():
    gold = read_jsonl(GOLD)
    assert len(gold) == 46
    assert sum(x["episode_id"] == "HTTP-004" for x in gold) == 7
