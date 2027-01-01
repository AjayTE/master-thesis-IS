import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "corpus" / "experiments" / "proposition_reference_audit_v1"


def read_jsonl(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def test_effective_v2_crosswalk_has_eight_ratified_claims_seven_direct_two_contextual():
    rows = read_jsonl(AUDIT / "http007_claim_proposition_source_crosswalk_v2_adjudicated.jsonl")
    assert len(rows) == 8
    assert {row["claim_id"] for row in rows} == {f"HTTP-007-C{i:02d}" for i in range(1, 9)}
    assert all(row["status"] == row["adjudication_status"] == "researcher_ratified" for row in rows)
    assert sum(len(row["adjudicated_proposition_links"]) for row in rows) == 7
    assert sum(len(row["adjudicated_contextual_proposition_links"]) for row in rows) == 2


def test_all_eight_decisions_are_ratified_in_ledger_v3():
    rows = read_jsonl(AUDIT / "http007_claim_proposition_source_decisions_v3_adjudicated.jsonl")
    assert len(rows) == 8
    assert all(row["decision"] == "accept_as_proposed" for row in rows)
    assert all(row["status"] == "researcher_ratified" for row in rows)


def test_batch2_direct_pointers_preserve_base_head_merge_states():
    rows = {r["claim_id"]: r for r in read_jsonl(AUDIT / "http007_claim_proposition_source_crosswalk_batch2_adjudicated.jsonl")}
    assert len(rows["HTTP-007-C06"]["adjudicated_proposition_links"]) == 2
    assert {l["version_role"] for l in rows["HTTP-007-C06"]["adjudicated_proposition_links"]} == {"pr_base", "pr_head"}
    assert rows["HTTP-007-C07"]["adjudicated_proposition_links"] == []
    assert len(rows["HTTP-007-C07"]["adjudicated_contextual_proposition_links"]) == 1
    assert rows["HTTP-007-C07"]["evidence_ids_without_shared_proposition_pointer"] == ["HTTP-007-E08"]
    assert rows["HTTP-007-C08"]["adjudicated_proposition_links"][0]["version_role"] == "merge_result"


def test_contextual_links_remain_separate_from_direct_evidence_pointers():
    rows = read_jsonl(AUDIT / "http007_claim_proposition_source_crosswalk_v2_adjudicated.jsonl")
    contextual = [l for r in rows for l in r["adjudicated_contextual_proposition_links"]]
    assert len(contextual) == 2
    assert all(l["evidence_id_overlap"] == [] for l in contextual)
    assert {l["relation_semantics"] for l in contextual} == {
        "issue_explicitly_references_predecessor_requirement_context",
        "deliberation_context_for_conditional_requirement_proposal"
    }


def test_only_e01_e04_e08_remain_unmapped_as_direct_pointers():
    rows = {r["claim_id"]: r for r in read_jsonl(AUDIT / "http007_claim_proposition_source_crosswalk_v2_adjudicated.jsonl")}
    assert rows["HTTP-007-C01"]["evidence_ids_without_shared_proposition_pointer"] == ["HTTP-007-E01"]
    assert rows["HTTP-007-C04"]["evidence_ids_without_shared_proposition_pointer"] == ["HTTP-007-E04"]
    assert rows["HTTP-007-C07"]["evidence_ids_without_shared_proposition_pointer"] == ["HTTP-007-E08"]
    assert all(not rows[c]["evidence_ids_without_shared_proposition_pointer"]
               for c in ("HTTP-007-C02", "HTTP-007-C03", "HTTP-007-C05", "HTTP-007-C06", "HTTP-007-C08"))


def test_original_proposal_and_initial_pending_ledger_are_preserved():
    proposal = read_jsonl(AUDIT / "http007_claim_proposition_source_crosswalk_v1_proposed.jsonl")
    pending = read_jsonl(AUDIT / "http007_claim_proposition_source_decisions_v1_proposed.jsonl")
    assert len(proposal) == len(pending) == 8
    assert all(r["status"] == "pending_researcher_review" for r in proposal)
    assert all(r["decision"] == "pending" for r in pending)
    assert all(r["status"] == "pending_researcher_ratification" for r in pending)
