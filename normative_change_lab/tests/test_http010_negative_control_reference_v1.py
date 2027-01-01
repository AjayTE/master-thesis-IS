import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "corpus" / "experiments" / "proposition_reference_audit_v1"
CANDIDATES = AUDIT / "http010_unchanged_rule_candidates_v1.jsonl"
CONTEXTS = ROOT / "corpus" / "episodes" / "HTTP-010" / "http010_versioned_requirement_contexts_v1.jsonl"
COMPARISONS = AUDIT / "http010_document_comparison_v1.jsonl"
DOCUMENTARY = AUDIT / "http010_documentary_change_v1.jsonl"
GOLD = ROOT / "corpus" / "annotations" / "adjudicated_propositions_v4.jsonl"
PROVENANCE = ROOT / "corpus" / "annotations" / "http010_adjudicated_source_provenance_v1.jsonl"
RELATIONS = ROOT / "corpus" / "annotations" / "http010_proposition_relations_v1.jsonl"
DECISIONS = ROOT / "corpus" / "annotations" / "http010_researcher_decisions_v1.jsonl"


def read_jsonl(path):
    return [json.loads(x) for x in path.read_text(encoding="utf-8").splitlines() if x.strip()]


def digest(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def codepoint_slice(text, start, end):
    return "".join(list(text)[start:end])


def test_twelve_version_specific_candidates_are_researcher_ratified_and_grouped():
    rows = read_jsonl(CANDIDATES)
    assert len(rows) == 12
    assert len({x["candidate_id"] for x in rows}) == 12
    assert all(x["review_status"] == "researcher_ratified_adjudicated" for x in rows)
    assert all(x["adjudicated_proposition_id"] == x["proposed_proposition_id"] for x in rows)
    assert len({x["requirement_family_id"] for x in rows}) == 3
    assert len({x["version_id"] for x in rows}) == 4
    for family in {x["requirement_family_id"] for x in rows}:
        assert sum(x["requirement_family_id"] == family for x in rows) == 4


def test_commit_pinned_target_spans_resolve_exactly_and_hash_correctly():
    candidates = [x for x in read_jsonl(CANDIDATES) if x["source_type"] == "commit_pinned_rfcxml"]
    contexts = {x["context_id"]: x for x in read_jsonl(CONTEXTS)}
    assert len(candidates) == 9
    for row in candidates:
        ctx = contexts[row["version_context_id"]]
        span = row["source_span"]
        assert codepoint_slice(ctx["source_text"], span["context_start"], span["context_end"]) == span["surface_text"]
        assert digest(span["surface_text"]) == span["surface_sha256"]
        assert row["git_blob_sha1"] == ctx["source_blob_sha1"]
        assert row["source_document_sha256"] == ctx["source_document_sha256"]


def test_published_rfc_line_spans_match_published_context_without_fake_offsets():
    ctx = next(x for x in read_jsonl(CONTEXTS) if x["version_role"] == "published_standard")
    assert ctx["source_type"] == "published_standard_html_extraction"
    assert ctx["git_blob_sha1"] is None
    assert ctx["full_document_sha256"] is None
    rows = [x for x in read_jsonl(CANDIDATES) if x["version_role"] == "published_standard"]
    assert len(rows) == 3
    keys = {"MUST_401": "must_401", "MAY_OTHER": "may_other", "PROXY_MUST_NOT": "proxy_must_not"}
    for row in rows:
        key = next(k for k in keys if k in row["candidate_id"])
        statement = next(x for x in ctx["normative_statements"] if x["key"] == keys[key])
        assert row["source_span"]["source_start"] is None
        assert row["source_span"]["source_end"] is None
        assert row["source_span"]["surface_text"] == statement["surface_text"]
        assert row["source_span"]["surface_sha256"] == statement["surface_sha256"]


def test_v4_contains_all_twelve_http010_propositions_and_provenance():
    gold = read_jsonl(GOLD)
    http010 = [x for x in gold if x["episode_id"] == "HTTP-010"]
    provenance = read_jsonl(PROVENANCE)
    assert len(gold) == 46
    assert len(http010) == 12
    assert len({x["requirement_family_id"] for x in http010}) == 3
    assert len({x["version_id"] for x in http010}) == 4
    assert len(provenance) == 12
    assert {x["proposition_id"] for x in http010} == {x["proposition_id"] for x in provenance}


def test_nine_lineage_edges_and_five_researcher_decisions_are_complete():
    relations = read_jsonl(RELATIONS)
    decisions = read_jsonl(DECISIONS)
    assert len(relations) == 9
    assert len({x["relation_id"] for x in relations}) == 9
    assert all(x["status"] == "researcher_ratified" for x in relations)
    for family in {
        "HTTP-010-FAM-SERVER-401-MUST-CHALLENGE",
        "HTTP-010-FAM-SERVER-MAY-OTHER-RESPONSES",
        "HTTP-010-FAM-PROXY-MUST-NOT-MODIFY",
    }:
        family_props = {x["proposition_id"] for x in read_jsonl(GOLD) if x.get("requirement_family_id") == family}
        family_edges = [x for x in relations if x["source_proposition_id"] in family_props]
        assert len(family_edges) == 3
    assert len(decisions) == 5
    assert {x["decision_id"] for x in decisions} == {
        "HTTP-010-DEC-01", "HTTP-010-DEC-02", "HTTP-010-DEC-03", "HTTP-010-DEC-04", "HTTP-010-DEC-05"
    }


def test_grammar_and_bcp14_requirements_are_unchanged_in_all_four_versions():
    rows = read_jsonl(COMPARISONS)
    assert len(rows) == 4
    assert all(x["grammar_status"] == "present_unchanged" for x in rows)
    assert all(x["grammar_production"]["normalized_production"] == "WWW-Authenticate = #challenge" for x in rows)
    assert all(x["normative_rule_delta"] == "none" for x in rows)
    assert rows[-1]["bcp14_modal_token_sequence"] == ["MUST", "MAY", "MUST NOT"]


def test_informative_warning_is_separate_and_added_after_base_only():
    rows = read_jsonl(DOCUMENTARY)
    assert len(rows) == 4
    assert rows[0]["status"] == "informative_warning_absent"
    assert rows[1]["status"] == "informative_warning_added"
    assert rows[2]["status"] == "informative_warning_retained"
    assert rows[3]["status"] == "informative_warning_retained_with_spelling_normalization"
    assert all("informative" in x["documentary_delta_from_prior"] or x["document_change_id"].endswith("BASE") for x in rows)
