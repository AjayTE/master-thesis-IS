import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CANDIDATES = ROOT / "corpus" / "annotations" / "human_proposition_adjudication_candidates_v1.jsonl"
INPUTS = ROOT / "corpus" / "experiments" / "rule_based_combined_pilot_v1" / "inputs.jsonl"


def read_jsonl(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def test_candidate_dataset_has_13_direct_and_3_contextual_records():
    rows = read_jsonl(CANDIDATES)
    assert len(rows) == 16
    assert len({row["candidate_id"] for row in rows}) == 16
    assert sum(row["candidate_origin"] == "researcher_contextual_reconstruction" for row in rows) == 3
    assert sum(row["candidate_origin"] != "researcher_contextual_reconstruction" for row in rows) == 13
    assert all(row["proposal_status"] == "pending_span_level_ratification" for row in rows)


def test_direct_candidate_offsets_slice_exact_pinned_source_text():
    rows = read_jsonl(CANDIDATES)
    inputs = {row["input_id"]: row for row in read_jsonl(INPUTS)}
    direct = [row for row in rows if row["candidate_origin"] != "researcher_contextual_reconstruction"]
    for row in direct:
        source = inputs[row["input_id"]]["source_text"]
        start = row["source_span"]["source_start"]
        end = row["source_span"]["source_end"]
        assert isinstance(start, int) and isinstance(end, int)
        assert source[start:end] == row["source_span"]["surface_text"]
        assert row["source_span"]["alignment_status"] == "exact_pinned_source_slice"


def test_contextual_candidates_link_to_exact_target_application_passage():
    rows = read_jsonl(CANDIDATES)
    inputs = {row["input_id"]: row for row in read_jsonl(INPUTS)}
    contextual = [row for row in rows if row["candidate_origin"] == "researcher_contextual_reconstruction"]
    assert len(contextual) == 3
    for row in contextual:
        source = inputs[row["input_id"]]["source_text"]
        context = row["contextual_application"]
        assert source[context["source_start"]:context["source_end"]] == context["surface_text"]
        assert row["source_span"]["source_start"] is None
        assert row["source_span"]["source_end"] is None


def test_recommendation_and_double_negative_normalization_is_explicit():
    rows = {row["candidate_id"]: row for row in read_jsonl(CANDIDATES)}
    recommendation = rows["NTA-539D2D6227-ADJ-P01"]["proposed_structure"]
    assert recommendation["action"] == "support"
    assert recommendation["object"] == "https URIs"
    assert "8000 octets" in recommendation["scope"]
    double_negative = rows["NTA-67D5C5F57B-ADJ-P01"]
    assert double_negative["modal"]["encoding"] == "implicit"
    assert double_negative["proposed_structure"]["force"] == "permission"
    assert double_negative["proposed_structure"]["polarity"] == "positive"
