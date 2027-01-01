import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "corpus" / "experiments" / "proposition_reference_audit_v1"


def read_jsonl(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def test_batch1_claim_proposition_ratification_records_five_decisions():
    adjudicated = read_jsonl(AUDIT / "http006_claim_proposition_source_crosswalk_v1_adjudicated.jsonl")
    decisions = read_jsonl(AUDIT / "http006_claim_proposition_source_decisions_v1.jsonl")
    proposed = read_jsonl(AUDIT / "http006_claim_proposition_source_crosswalk_v1_proposed.jsonl")
    assert len(adjudicated) == 5
    assert {row["claim_id"] for row in adjudicated} == {f"HTTP-006-C{i:02d}" for i in range(1, 6)}
    assert len(decisions) == 9
    assert sum(row["status"] == "researcher_ratified" for row in decisions) == 5
    assert sum(row["status"] == "pending_researcher_ratification" for row in decisions) == 4
    assert len(proposed) == 9
    assert all(row["status"] == "pending_researcher_review" for row in proposed)


def test_c01_c02_are_explicit_no_proposition_matches():
    rows = {row["claim_id"]: row for row in read_jsonl(AUDIT / "http006_claim_proposition_source_crosswalk_v1_adjudicated.jsonl")}
    assert rows["HTTP-006-C01"]["adjudicated_proposition_links"] == []
    assert rows["HTTP-006-C01"]["adjudicated_contextual_proposition_links"] == []
    assert rows["HTTP-006-C02"]["adjudicated_proposition_links"] == []
    assert rows["HTTP-006-C02"]["adjudicated_contextual_proposition_links"] == []


def test_c03_c04_only_have_contextual_published_outcome_links():
    rows = {row["claim_id"]: row for row in read_jsonl(AUDIT / "http006_claim_proposition_source_crosswalk_v1_adjudicated.jsonl")}
    for claim_id in ("HTTP-006-C03", "HTTP-006-C04"):
        row = rows[claim_id]
        assert row["adjudicated_proposition_links"] == []
        assert [x["proposition_id"] for x in row["adjudicated_contextual_proposition_links"]] == ["HTTP-006-PROP-NODATE-RFC9110"]


def test_c05_direct_links_are_shared_e04_pointers_and_validator_caveat_is_preserved():
    rows = {row["claim_id"]: row for row in read_jsonl(AUDIT / "http006_claim_proposition_source_crosswalk_v1_adjudicated.jsonl")}
    row = rows["HTTP-006-C05"]
    assert {x["proposition_id"] for x in row["adjudicated_proposition_links"]} == {
        "HTTP-006-PROP-EVALUATE-V000",
        "HTTP-006-PROP-PROHIBITION-V000",
        "HTTP-006-PROP-RESPONSE-V000",
        "HTTP-006-PROP-VALIDATOR-V000",
    }
    assert all(x["evidence_id_overlap"] == ["HTTP-006-E04"] for x in row["adjudicated_proposition_links"])
    validator = next(x for x in row["adjudicated_proposition_links"] if x["proposition_id"] == "HTTP-006-PROP-VALIDATOR-V000")
    assert "source-trace pointer only" in validator["adjudication_caveat"]
    assert row["evidence_ids_without_shared_proposition_pointer"] == ["HTTP-006-E11"]



def test_batch2_claims_are_ratified_with_all_shared_pointer_and_contextual_links():
    rows = {row["claim_id"]: row for row in read_jsonl(AUDIT / "http006_claim_proposition_source_crosswalk_v1_adjudicated.jsonl")}
    assert set(rows) == {f"HTTP-006-C{i:02d}" for i in range(1, 10)}
    expected_direct = {
        "HTTP-006-C06": 8,
        "HTTP-006-C07": 4,
        "HTTP-006-C08": 1,
        "HTTP-006-C09": 5,
    }
    expected_contextual = {
        "HTTP-006-C06": 0,
        "HTTP-006-C07": 1,
        "HTTP-006-C08": 0,
        "HTTP-006-C09": 0,
    }
    for claim_id, count in expected_direct.items():
        row = rows[claim_id]
        assert row["adjudication_status"] == "researcher_ratified"
        assert len(row["adjudicated_proposition_links"]) == count
        assert len(row["adjudicated_contextual_proposition_links"]) == expected_contextual[claim_id]
        assert all(link["relation_semantics"] == "shared_episode_evidence_pointer_not_independent_evidence_claim" for link in row["adjudicated_proposition_links"])
    assert rows["HTTP-006-C07"]["adjudicated_contextual_proposition_links"][0]["adjudication_status"] == "researcher_ratified_contextual_only"


def test_final_claim_proposition_crosswalk_has_nine_ratified_claims_and_preserves_version_gap():
    rows = read_jsonl(AUDIT / "http006_claim_proposition_source_crosswalk_v1_adjudicated.jsonl")
    decisions = read_jsonl(AUDIT / "http006_claim_proposition_source_decisions_v1.jsonl")
    assert len(rows) == 9
    assert len(decisions) == 9
    assert all(row["adjudication_status"] == "researcher_ratified" for row in rows)
    assert all(row["status"] == "researcher_ratified" for row in decisions)
    assert sum(len(row["adjudicated_proposition_links"]) for row in rows) == 22
    assert sum(len(row["adjudicated_contextual_proposition_links"]) for row in rows) == 3
    c06 = next(row for row in rows if row["claim_id"] == "HTTP-006-C06")
    assert set(c06["evidence_ids_without_shared_proposition_pointer"]) == {
        "HTTP-006-E06", "HTTP-006-E07", "HTTP-006-E08", "HTTP-006-E10", "HTTP-006-E11"
    }
