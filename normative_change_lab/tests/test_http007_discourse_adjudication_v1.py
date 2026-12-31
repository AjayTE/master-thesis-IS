import json
from pathlib import Path

ROOT = Path(__file__).parents[1]
DATA = ROOT / "corpus" / "episodes" / "HTTP-007" / "annotation_batches" / "HTTP-007-discourse-v1" / "adjudication_v1"

def read_jsonl(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]

def test_first_pass_pair_and_candidate_integrity():
    a = read_jsonl(DATA / "annotator_A_submission_parsed_v1.jsonl")
    b = read_jsonl(DATA / "annotator_B_submission_parsed_v1.jsonl")
    c = read_jsonl(DATA / "provisional_research_assistant_adjudication_v1.jsonl")
    expected = {f"DM-{i:03d}" for i in range(1, 42)}
    assert len(a) == len(b) == len(c) == 41
    assert {r["annotation_id"] for r in a} == expected
    assert {r["annotation_id"] for r in b} == expected
    assert {r["annotation_id"] for r in c} == expected
    by_a = {r["annotation_id"]: r for r in a}
    by_b = {r["annotation_id"]: r for r in b}
    for record in c:
        aid = record["annotation_id"]
        assert record["annotator_A"] == by_a[aid]
        assert record["annotator_B"] == by_b[aid]
        assert record["adjudication_status"] == "research_assistant_candidate_pending_researcher_approval"
        assert record["adjudication_rationale"].strip()

def test_provisional_values_follow_v1_1_enums():
    records = read_jsonl(DATA / "provisional_research_assistant_adjudication_v1.jsonl")
    moves = {"problem_statement", "proposal", "rationale", "question", "objection", "clarification", "response", "editorial_suggestion", "acceptance", "rejection_or_withdrawal", "procedural_update", "meta_discussion", "other"}
    stances = {"supports", "opposes", "qualifies_or_modifies", "mixed", "neutral_or_descriptive", "not_applicable", "unclear"}
    relations = {"introduces", "supports", "contests", "narrows", "broadens", "explains", "revises_wording", "records_status", "unrelated", "unclear"}
    decisions = {"accept", "reject", "defer_or_open", "no_signal", "unclear"}
    replies = {"responds_to", "supports", "contests", "clarifies", "implements", "changes_subject", "no_clear_relation", "unclear"}
    for record in records:
        x = record["provisional_adjudication"]
        assert x["primary_move"] in moves
        assert x["secondary_move"] is None or x["secondary_move"] in moves
        assert x["normative_stance"] in stances
        assert x["relation_to_change"] in relations
        assert x["decision_signal"] in decisions
        assert x["reply_relation"] in replies
        assert x["confidence"] in {"high", "medium", "low"}
        assert x["relation_to_change"] != "clarifies"

def test_candidate_file_never_claims_final_gold():
    records = read_jsonl(DATA / "provisional_research_assistant_adjudication_v1.jsonl")
    assert all(r["adjudication_status"].endswith("pending_researcher_approval") for r in records)
