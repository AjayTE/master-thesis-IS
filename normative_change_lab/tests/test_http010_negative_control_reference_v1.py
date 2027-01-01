import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CANDIDATES = ROOT / "corpus" / "experiments" / "proposition_reference_audit_v1" / "http010_unchanged_rule_candidates_v1.jsonl"
CONTEXTS = ROOT / "corpus" / "episodes" / "HTTP-010" / "http010_versioned_requirement_contexts_v1.jsonl"
COMPARISONS = ROOT / "corpus" / "experiments" / "proposition_reference_audit_v1" / "http010_document_comparison_v1.jsonl"
DOCUMENTARY = ROOT / "corpus" / "experiments" / "proposition_reference_audit_v1" / "http010_documentary_change_v1.jsonl"


def read_jsonl(path):
    return [json.loads(x) for x in path.read_text(encoding="utf-8").splitlines() if x.strip()]


def digest(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def codepoint_slice(text, start, end):
    return "".join(list(text)[start:end])


def test_twelve_version_specific_candidates_are_pending_and_grouped_into_three_families():
    rows = read_jsonl(CANDIDATES)
    assert len(rows) == 12
    assert len({x["candidate_id"] for x in rows}) == 12
    assert all(x["review_status"] == "pending_researcher_review_not_gold" for x in rows)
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


def test_published_rfc_context_does_not_claim_raw_html_offsets_or_git_blob():
    ctx = next(x for x in read_jsonl(CONTEXTS) if x["version_role"] == "published_standard")
    assert ctx["source_type"] == "published_standard_html_extraction"
    assert ctx["git_blob_sha1"] is None
    assert ctx["full_document_sha256"] is None
    assert ctx["grammar"]["line_start"] == 2417
    assert ctx["informative_note"]["line_start"] == 2435
    final_candidates = [x for x in read_jsonl(CANDIDATES) if x["version_role"] == "published_standard"]
    assert len(final_candidates) == 3
    assert all(x["source_span"]["source_start"] is None for x in final_candidates)
