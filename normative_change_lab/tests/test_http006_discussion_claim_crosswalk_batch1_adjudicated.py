import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "corpus" / "experiments" / "proposition_reference_audit_v1"


def read_jsonl(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def test_http006_batch1_is_researcher_ratified_without_promoting_context_links():
    rows = read_jsonl(BASE / "http006_discussion_claim_crosswalk_v1_adjudicated.jsonl")
    assert [r["annotation_id"] for r in rows] == [f"DM-{i:03d}" for i in range(1, 6)]
    expected = {
        "DM-001": ["HTTP-006-C01"],
        "DM-002": ["HTTP-006-C06", "HTTP-006-C09"],
        "DM-003": ["HTTP-006-C02"],
        "DM-004": ["HTTP-006-C06"],
        "DM-005": ["HTTP-006-C06"],
    }
    for row in rows:
        assert row["proposal_status"] == "researcher_ratified"
        assert row["adjudication_status"] == "researcher_ratified"
        assert [x["claim_id"] for x in row["adjudicated_claim_links"]] == expected[row["annotation_id"]]
        assert all(x["adjudication_status"] == "researcher_ratified" for x in row["adjudicated_claim_links"])
        assert row["adjudicated_proposition_context_ids"] == []
        assert row["decision_id"].endswith("-DEC-01")
    ledger = read_jsonl(BASE / "http006_discussion_claim_decisions_v1.jsonl")
    assert len(ledger) == 16
    assert sum(x["status"] == "researcher_ratified" for x in ledger) == 5
    assert sum(x["status"] == "pending_researcher_ratification" for x in ledger) == 11


def test_http006_proposal_history_remains_pending_and_immutable():
    proposed = read_jsonl(BASE / "http006_discussion_claim_crosswalk_v1_proposed.jsonl")
    assert len(proposed) == 16
    assert all(x["adjudication_status"] == "pending_researcher_ratification" for x in proposed)
