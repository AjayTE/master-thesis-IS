import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).parents[1]
ANNOTATIONS = ROOT / "corpus" / "annotations"
EXPERIMENTS = ROOT / "corpus" / "experiments" / "proposition_reference_audit_v1"
CONTEXTS = ROOT / "corpus" / "episodes" / "HTTP-006" / "versioned_requirement_contexts_v1_1.jsonl"


def read_jsonl(path: Path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def digest(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def test_all_nine_intermediate_decisions_are_researcher_ratified():
    rows = read_jsonl(EXPERIMENTS / "http006_intermediate_span_decisions_v1_adjudicated.jsonl")
    assert len(rows) == 9
    assert {row["decision_id"] for row in rows} == {f"HTTP-006-INTSPAN-DEC-{i:02d}" for i in range(1, 10)}
    assert all(row["decision_status"] == "researcher_ratified" for row in rows)
    assert sum(row["candidate_count"] for row in rows) == 36


def test_all_36_intermediate_spans_have_exact_hashes_and_context_alignment():
    propositions = read_jsonl(EXPERIMENTS / "http006_intermediate_proposition_span_candidates_v1_adjudicated.jsonl")
    provenance = read_jsonl(ANNOTATIONS / "http006_intermediate_span_provenance_v2_adjudicated.jsonl")
    contexts = read_jsonl(CONTEXTS)
    context_by_version = {row["version_id"]: row for row in contexts}
    assert len(propositions) == len(provenance) == 36
    prop_by_id = {row["proposition_id"]: row for row in propositions}
    assert len(prop_by_id) == 36
    assert {row["version_order"] for row in propositions} == set(range(2, 10))
    for source in provenance:
        proposition = prop_by_id[source["proposition_id"]]
        context = context_by_version[source["version_id"]]
        span = source["document_span"]
        para = source["context_source"]
        assert source["adjudication_status"] == "researcher_ratified"
        assert span["surface_text"] == proposition["surface_text"]
        assert span["surface_sha256"] == digest(span["surface_text"])
        assert proposition["surface_sha256"] == digest(proposition["surface_text"])
        assert para["context_text_sha256"] == digest(context["source_text"])
        assert para["paragraph_sha256"] == digest(para["paragraph_text"])
        context_chars = list(context["source_text"])
        assert "".join(context_chars[para["proposition_start"]:para["proposition_end"]]) == proposition["surface_text"]
        assert span["source_start"] < span["source_end"]
        assert span["line_start"] <= span["line_end"]
        assert span["offset_unit"] == "python_unicode_codepoint"


def test_four_literal_anomaly_instances_remain_separate_from_requirement_families():
    rows = read_jsonl(EXPERIMENTS / "http006_intermediate_proposition_span_candidates_v1_adjudicated.jsonl")
    anomaly = [row for row in rows if "PROP-ANOMALY-IFMS-" in row["proposition_id"]]
    assert len(anomaly) == 4
    assert {row["version_order"] for row in anomaly} == {3, 4, 5, 6}
    assert all(row["requirement_family_id"] is None for row in anomaly)
    assert all("If-Modified-Since header field" in row["surface_text"] for row in anomaly)
    assert all("If-Unmodified-Since header field" not in row["surface_text"] for row in anomaly)


def test_pr_base_and_upstream_sync_are_distinct_context_roles():
    rows = read_jsonl(CONTEXTS)
    indexed = {row["version_order"]: row for row in rows}
    assert indexed[8]["version_role"] == "pull_request_base"
    assert indexed[9]["version_role"] == "upstream_sync_commit"
    assert indexed[8]["version_id"] != indexed[9]["version_id"]


def test_v6_cumulative_reference_counts_and_partial_benchmark_status():
    rows = read_jsonl(ANNOTATIONS / "adjudicated_propositions_v6.jsonl")
    assert len(rows) == 82
    assert len({row["proposition_id"] for row in rows}) == 82
    assert sum(row["episode_id"] == "HTTP-006" for row in rows) == 49
    manifest = json.loads((ANNOTATIONS / "adjudicated_proposition_reference_set_v6_manifest.json").read_text(encoding="utf-8"))
    assert manifest["counts"]["cumulative_propositions"] == 82
    assert manifest["case_coverage"]["HTTP_006"] == 49
    assert manifest["status"] == "researcher_ratified_partial_five_case_reference_set_v6"
