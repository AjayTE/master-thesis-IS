import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "corpus" / "experiments" / "proposition_reference_audit_v1"


def read_jsonl(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def test_http006_claim_proposition_proposal_and_decision_ledger_cover_nine_claims():
    proposal = read_jsonl(AUDIT / "http006_claim_proposition_source_crosswalk_v1_proposed.jsonl")
    decisions = read_jsonl(AUDIT / "http006_claim_proposition_source_decisions_v1.jsonl")
    assert len(proposal) == 9
    assert len(decisions) == 9
    assert {row["claim_id"] for row in proposal} == {f"HTTP-006-C{i:02d}" for i in range(1, 10)}
    assert {row["claim_id"] for row in decisions} == {f"HTTP-006-C{i:02d}" for i in range(1, 10)}
    assert all(row["status"] == "pending_researcher_ratification" for row in decisions)
    assert all(row["decision"] == "pending" for row in decisions)


def test_claim_proposition_direct_links_use_only_exact_shared_episode_evidence_ids():
    proposal = read_jsonl(AUDIT / "http006_claim_proposition_source_crosswalk_v1_proposed.jsonl")
    for row in proposal:
        claim_evidence = set(row["episode_evidence_ids"])
        for link in row["proposed_proposition_links"]:
            assert link["evidence_id_overlap"]
            assert set(link["evidence_id_overlap"]).issubset(claim_evidence)
            assert link["relation_semantics"] == "shared_episode_evidence_pointer_not_independent_evidence_claim"


def test_contextual_links_are_separate_and_do_not_claim_evidence_overlap():
    proposal = read_jsonl(AUDIT / "http006_claim_proposition_source_crosswalk_v1_proposed.jsonl")
    contextual = [link for row in proposal for link in row["proposed_contextual_proposition_links"]]
    assert len(contextual) == 3
    assert all(not link["evidence_id_overlap"] for link in contextual)


def test_http006_claim_proposition_batch_assignment_is_five_plus_four():
    decisions = read_jsonl(AUDIT / "http006_claim_proposition_source_decisions_v1.jsonl")
    batch1 = [row for row in decisions if row["review_batch"] == "batch_1"]
    batch2 = [row for row in decisions if row["review_batch"] == "batch_2"]
    assert {row["claim_id"] for row in batch1} == {f"HTTP-006-C{i:02d}" for i in range(1, 6)}
    assert {row["claim_id"] for row in batch2} == {f"HTTP-006-C{i:02d}" for i in range(6, 10)}



def test_final_claim_decision_ledger_has_two_ratified_batches_and_no_pending_claims():
    decisions = read_jsonl(AUDIT / "http006_claim_proposition_source_decisions_v1.jsonl")
    assert len(decisions) == 9
    assert all(row["status"] == "researcher_ratified" for row in decisions)
    assert all(row["decision"] == "accept_as_proposed" for row in decisions)
    assert {row["claim_id"] for row in decisions if row["review_batch"] == "batch_1"} == {
        f"HTTP-006-C{i:02d}" for i in range(1, 6)
    }
    assert {row["claim_id"] for row in decisions if row["review_batch"] == "batch_2"} == {
        f"HTTP-006-C{i:02d}" for i in range(6, 10)
    }
