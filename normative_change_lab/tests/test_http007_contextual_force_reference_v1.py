import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CANDIDATES = ROOT / "corpus" / "experiments" / "proposition_reference_audit_v1" / "http007_contextual_force_reference_v1.jsonl"
CONTEXTS = ROOT / "corpus" / "episodes" / "HTTP-007" / "versioned_requirement_contexts_v1.jsonl"
PUBLISHED_CONTEXTS = ROOT / "corpus" / "episodes" / "HTTP-007" / "published_standard_contexts_v1.jsonl"


def read_jsonl(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def codepoint_slice(text, start, end):
    return "".join(list(text)[start:end])


def digest(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def test_all_five_http007_reference_candidates_are_researcher_ratified_and_linked():
    rows = read_jsonl(CANDIDATES)
    assert len(rows) == 5
    assert {row["candidate_id"] for row in rows} == {
        "HTTP-007-REF-CAND-001",
        "HTTP-007-REF-CAND-002",
        "HTTP-007-REF-CAND-003",
        "HTTP-007-REF-CAND-004",
        "HTTP-007-REF-CAND-005",
    }
    assert all(row["review_status"] == "researcher_ratified_adjudicated" for row in rows)
    assert all(row["adjudicated_proposition_id"].startswith("HTTP-007-PROP-STATUS-UNDERSTANDING-") for row in rows)
    assert all(row["researcher_decision_ids"] for row in rows)


def test_commit_pinned_surface_and_context_offsets_resolve_without_copying_full_list():
    rows = read_jsonl(CANDIDATES)
    contexts = {row["input_id"]: row for row in read_jsonl(CONTEXTS)}
    for row in rows:
        if row["source_type"] != "commit_pinned_rfcxml":
            continue
        ctx = contexts[row["version_context_id"]]
        source_text = ctx["source_text"]
        ref = row["source_spans"]["context_reference"]
        assert ref["exact_context_not_duplicated"] is True
        assert digest(source_text) == ref["full_context_sha256"]
        list_text = codepoint_slice(source_text, ref["full_list_start"], ref["full_list_end"])
        assert digest(list_text) == ref["full_list_sha256"]
        force_start, force_end = ref["force_paragraph_start"], ref["force_paragraph_end"]
        force_text = codepoint_slice(source_text, force_start, force_end)
        assert force_text == row["source_spans"]["force_paragraph"]["surface_text"]
        assert digest(force_text) == ref["force_paragraph_sha256"]
        start, end = ref["target_item_start"], ref["target_item_end"]
        assert codepoint_slice(source_text, start, end) == row["proposed_proposition"]["surface_text"]
        assert digest(row["proposed_proposition"]["surface_text"]) == row["source_spans"]["target_item"]["surface_sha256"]
        assert row["source_spans"]["full_list_context"]["exact_context_not_duplicated"] is True
        assert len(row["list_items"]) == 7
        assert all(item["logical_relation"] == "conjunct" for item in row["list_items"])
        assert row["list_items"][6]["nested_operator"] == "OR"
        assert len(row["list_items"][6]["nested_items"]) == 6
        assert all(item["logical_relation"] == "disjunct" for item in row["list_items"][6]["nested_items"])


def test_force_is_inherited_and_focal_condition_logic_is_versioned():
    rows = {row["candidate_id"]: row for row in read_jsonl(CANDIDATES)}
    base = rows["HTTP-007-REF-CAND-001"]
    head = rows["HTTP-007-REF-CAND-002"]
    merge = rows["HTTP-007-REF-CAND-003"]
    rfc = rows["HTTP-007-REF-CAND-004"]
    for row in rows.values():
        assert row["proposed_proposition"]["force"] == "prohibition"
        assert row["proposed_proposition"]["force_source"] == "inherited_from_enclosing_requirement_context"
        assert row["proposed_proposition"]["modal_surface"] is None
        assert row["logic_model"]["operator"] == "MUST_NOT_STORE_UNLESS"
        assert row["logic_model"]["unless_condition_operator"] == "AND"
        assert "NOT(C1 AND" in row["logic_model"]["logical_semantics"]["formalization"]
        assert "does not by itself entail MAY" in row["logic_model"]["logical_semantics"]["not_implied"]
        assert len(row["list_items"]) in {6, 7}
        assert all(item["logical_relation"] == "conjunct" for item in row["list_items"])
        assert row["list_items"][-1]["nested_operator"] == "OR"
    assert base["logic_model"]["conditions"][2]["operator"] == "predicate"
    assert head["logic_model"]["conditions"][2]["operator"] == "implies"
    assert merge["logic_model"]["conditions"][2]["operator"] == "implies"
    assert rfc["logic_model"]["conditions"][2]["operator"] == "implies"
    assert head["source_document_sha256"] == merge["source_document_sha256"]
    assert head["git_blob_sha1"] == merge["git_blob_sha1"]
    assert "reversed the order" in rfc["logic_model"]["focal_condition_explanation"]
    assert len(rfc["list_items"][6]["nested_items"]) == 7
    assert "override any" in rfc["logic_model"]["additional_qualifier"]["surface_text"]


def test_published_rfc9111_is_not_claimed_to_be_commit_pinned():
    rfc = next(row for row in read_jsonl(CANDIDATES) if row["candidate_id"] == "HTTP-007-REF-CAND-004")
    assert rfc["source_type"] == "published_standard_html"
    assert rfc["git_blob_sha1"] is None
    assert rfc["source_document_sha256"] is None
    assert rfc["source_spans"]["target_item"]["line_start"] == 247


def test_rfc7234_predecessor_uses_its_own_six_condition_structure():
    prior = next(row for row in read_jsonl(CANDIDATES) if row["candidate_id"] == "HTTP-007-REF-CAND-005")
    ctx = read_jsonl(PUBLISHED_CONTEXTS)[0]
    assert prior["source_type"] == "published_standard_text"
    assert prior["git_blob_sha1"] is None
    assert prior["source_document_sha256"] is None
    assert prior["version_order"] == -1
    assert prior["version_role"] == "published_predecessor_standard"
    assert len(prior["list_items"]) == 6
    assert prior["list_items"][1]["is_target_condition"] is True
    assert prior["list_items"][0]["nested_operator"] == "AND"
    assert len(prior["list_items"][0]["nested_items"]) == 2
    assert prior["list_items"][5]["nested_operator"] == "OR"
    assert len(prior["list_items"][5]["nested_items"]) == 6
    assert digest(ctx["source_text"]) == ctx["source_text_sha256"]
    start, end = ctx["target_item"]["start"], ctx["target_item"]["end"]
    assert codepoint_slice(ctx["source_text"], start, end) == prior["proposed_proposition"]["surface_text"]
    assert digest(prior["proposed_proposition"]["surface_text"]) == prior["proposed_proposition"]["surface_sha256"]
    pstart, pend = ctx["force_paragraph"]["start"], ctx["force_paragraph"]["end"]
    assert codepoint_slice(ctx["source_text"], pstart, pend) == ctx["force_paragraph"]["surface_text"]
    assert digest(ctx["force_paragraph"]["surface_text"]) == ctx["force_paragraph"]["surface_sha256"]
    lstart, lend = ctx["list_context"]["start"], ctx["list_context"]["end"]
    assert digest(codepoint_slice(ctx["source_text"], lstart, lend)) == ctx["list_context"]["sha256"]
    assert ctx["list_context"]["top_level_condition_count"] == 6
    assert ctx["list_context"]["nested_freshness_condition_count"] == 6
