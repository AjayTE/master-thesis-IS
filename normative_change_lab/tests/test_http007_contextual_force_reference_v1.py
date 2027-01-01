import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CANDIDATES = ROOT / "corpus" / "experiments" / "proposition_reference_audit_v1" / "http007_contextual_force_reference_v1.jsonl"
CONTEXTS = ROOT / "corpus" / "episodes" / "HTTP-007" / "versioned_requirement_contexts_v1.jsonl"


def read_jsonl(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def codepoint_slice(text, start, end):
    return "".join(list(text)[start:end])


def test_all_four_http007_reference_candidates_remain_pending_not_gold():
    rows = read_jsonl(CANDIDATES)
    assert len(rows) == 4
    assert {row["candidate_id"] for row in rows} == {
        "HTTP-007-REF-CAND-001",
        "HTTP-007-REF-CAND-002",
        "HTTP-007-REF-CAND-003",
        "HTTP-007-REF-CAND-004",
    }
    assert all(row["review_status"] == "pending_researcher_review_not_gold" for row in rows)


def test_commit_pinned_surface_and_full_context_offsets_are_exact():
    rows = read_jsonl(CANDIDATES)
    contexts = {row["input_id"]: row for row in read_jsonl(CONTEXTS)}
    for row in rows:
        if row["source_type"] != "commit_pinned_rfcxml":
            continue
        ctx = contexts[row["version_context_id"]]["source_text"]
        offsets = row["source_spans"]["version_context_offsets"]
        assert codepoint_slice(ctx, offsets["target_item_start"], offsets["target_item_end"]) == row["proposed_proposition"]["surface_text"]
        assert codepoint_slice(ctx, offsets["list_context_start"], offsets["list_context_end"]) == row["source_spans"]["full_list_context"]["surface_text"]
        assert len(row["list_items"]) == 7
        assert all(item["logical_relation"] == "conjunct" for item in row["list_items"])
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
    assert base["logic_model"]["conditions"][2]["operator"] == "predicate"
    assert head["logic_model"]["conditions"][2]["operator"] == "implies"
    assert merge["logic_model"]["conditions"][2]["operator"] == "implies"
    assert rfc["logic_model"]["conditions"][2]["operator"] == "implies"
    assert head["source_document_sha256"] == merge["source_document_sha256"]
    assert head["git_blob_sha1"] == merge["git_blob_sha1"]
    assert "reversed the order" in rfc["logic_model"]["focal_condition_explanation"]
    assert len(rfc["list_items"][6]["nested_items"]) == 7
    assert "override any" in rfc["logic_model"]["additional_qualifier"]["surface_text"]
    for row in (base, head, merge):
        assert len(row["source_document_sha256"]) == 64
        assert len(row["git_blob_sha1"]) == 40


def test_published_standard_is_not_claimed_to_be_commit_pinned():
    rfc = next(row for row in read_jsonl(CANDIDATES) if row["version_role"] == "published_standard")
    assert rfc["source_type"] == "published_standard_html"
    assert rfc["git_blob_sha1"] is None
    assert rfc["source_document_sha256"] is None
    assert rfc["source_spans"]["target_item"]["line_start"] == 247
    assert "override any" in rfc["logic_model"]["additional_qualifier"]["surface_text"]
