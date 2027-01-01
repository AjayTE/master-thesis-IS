import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "corpus" / "experiments" / "proposition_reference_audit_v1"


def read_jsonl(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def test_batch_one_has_five_researcher_ratified_relations_and_decisions():
    adjudicated = read_jsonl(AUDIT / "http004_proposition_lineage_relations_v1_adjudicated.jsonl")
    decisions = read_jsonl(AUDIT / "http004_proposition_lineage_decisions_v1.jsonl")
    expected = {f"HTTP-004-LREL-{i:03d}" for i in range(1, 6)}
    assert {row["relation_id"] for row in adjudicated} == expected
    assert {row["relation_id"] for row in decisions} == expected
    assert all(row["status"] == "researcher_ratified" for row in adjudicated)
    assert all(row["decision"] == "accept_as_proposed" for row in decisions)


def test_proposal_remains_unchanged_and_batch_two_stays_pending():
    proposed = read_jsonl(AUDIT / "http004_proposition_lineage_relations_v1_proposed.jsonl")
    assert len(proposed) == 9
    assert all(row["status"] == "pending_researcher_ratification" for row in proposed)
    assert {row["relation_id"] for row in proposed if row["review_batch"] == "batch_2"} == {
        "HTTP-004-LREL-006", "HTTP-004-LREL-007", "HTTP-004-LREL-008", "HTTP-004-LREL-009"
    }
