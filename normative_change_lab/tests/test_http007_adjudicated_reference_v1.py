import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ANNOTATIONS = ROOT / "corpus" / "annotations"
CANDIDATES = ROOT / "corpus" / "experiments" / "proposition_reference_audit_v1" / "http007_contextual_force_reference_v1.jsonl"
DRAFT_CONTEXTS = ROOT / "corpus" / "episodes" / "HTTP-007" / "versioned_requirement_contexts_v1.jsonl"
PUBLISHED_CONTEXTS = ROOT / "corpus" / "episodes" / "HTTP-007" / "published_standard_contexts_v1.jsonl"


def read_jsonl(path):
    return [json.loads(x) for x in path.read_text(encoding="utf-8").splitlines() if x.strip()]


def digest(value):
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def sl(text, start, end):
    return "".join(list(text)[start:end])


def test_v3_preserves_v2_and_adds_five_researcher_ratified_http007_propositions():
    v2 = read_jsonl(ANNOTATIONS / "adjudicated_propositions_v2.jsonl")
    v3 = read_jsonl(ANNOTATIONS / "adjudicated_propositions_v3.jsonl")
    assert len(v2) == 29
    assert len(v3) == 34
    assert v3[:29] == v2
    new = v3[29:]
    assert len(new) == 5
    assert [x["version_order"] for x in new] == [0, 1, 2, 3, 4]
    assert [x["version_id"] for x in new] == [
        "RFC7234-2014-06",
        "ddc769a6954324e481a49bf6a04692eb8c4763c4",
        "93f0cace285ab9496d09ca4ec9e6a89a69268055",
        "cd4b9f59c7642bf3aacc2abb418ee9462ec9c750",
        "RFC9111-2022-06",
    ]
    assert len({x["proposition_id"] for x in v3}) == 34
    assert all(x["requirement_family_id"] == "HTTP-007-FAM-CACHE-STATUS-UNDERSTANDING-GATE" for x in new)
    assert all(x["annotation_status"] == "adjudicated" for x in new)
    assert all(x["force"] == "prohibition" and x["modal_surface"] is None for x in new)


def test_http007_source_provenance_has_five_resolving_records():
    props = {x["proposition_id"]: x for x in read_jsonl(ANNOTATIONS / "adjudicated_propositions_v3.jsonl")}
    prov = read_jsonl(ANNOTATIONS / "http007_adjudicated_source_provenance_v1.jsonl")
    assert len(prov) == 5
    assert {x["proposition_id"] for x in prov} == {x["proposition_id"] for x in props.values() if x["episode_id"] == "HTTP-007"}
    assert all(x["adjudication_status"] == "researcher_ratified" for x in prov)
    for row in prov:
        assert row["document_span"]["surface_sha256"] == props[row["proposition_id"]]["surface_sha256"]
        assert row["document_span"]["surface_text"] == props[row["proposition_id"]]["surface_text"]


def test_commit_pinned_context_and_inherited_force_spans_resolve():
    candidates = {x["candidate_id"]: x for x in read_jsonl(CANDIDATES)}
    contexts = {x["input_id"]: x for x in read_jsonl(DRAFT_CONTEXTS)}
    prov = {x["candidate_id"]: x for x in read_jsonl(ANNOTATIONS / "http007_adjudicated_source_provenance_v1.jsonl")}
    for candidate_id, row in candidates.items():
        if row["source_type"] != "commit_pinned_rfcxml":
            continue
        p = prov[candidate_id]
        context = contexts[row["version_context_id"]]
        text = context["source_text"]
        ref = row["source_spans"]["context_reference"]
        assert digest(text) == ref["full_context_sha256"]
        a, b = ref["target_item_start"], ref["target_item_end"]
        assert sl(text, a, b) == row["proposed_proposition"]["surface_text"]
        pa, pb = ref["force_paragraph_start"], ref["force_paragraph_end"]
        assert sl(text, pa, pb) == row["source_spans"]["force_paragraph"]["surface_text"]
        assert p["context_source"]["context_text_sha256"] == ref["full_context_sha256"]
        assert p["document_span"]["source_start"] == row["source_spans"]["target_item"]["document_start"]
        assert p["document_span"]["source_end"] == row["source_spans"]["target_item"]["document_end"]


def test_published_standard_offsets_are_scoped_to_retained_source_excerpts():
    candidates = {x["candidate_id"]: x for x in read_jsonl(CANDIDATES)}
    pub = read_jsonl(PUBLISHED_CONTEXTS)[0]
    prov = {x["candidate_id"]: x for x in read_jsonl(ANNOTATIONS / "http007_adjudicated_source_provenance_v1.jsonl")}
    prior = candidates["HTTP-007-REF-CAND-005"]
    p = prov["HTTP-007-REF-CAND-005"]
    assert digest(pub["source_text"]) == pub["source_text_sha256"]
    assert sl(pub["source_text"], pub["target_item"]["start"], pub["target_item"]["end"]) == prior["proposed_proposition"]["surface_text"]
    assert p["source_document_sha256"] is None and p["git_blob_sha1"] is None
    assert p["document_span"]["source_start"] is None and p["document_span"]["source_end"] is None
    assert p["document_span"]["line_start"] == 268
    assert len(prior["list_items"]) == 6
    assert len(prior["list_items"][0]["nested_items"]) == 2
    assert len(prior["list_items"][5]["nested_items"]) == 6


def test_researcher_decisions_and_relation_edges_resolve():
    props = {x["proposition_id"] for x in read_jsonl(ANNOTATIONS / "adjudicated_propositions_v3.jsonl")}
    decisions = read_jsonl(ANNOTATIONS / "http007_researcher_decisions_v1.jsonl")
    relations = read_jsonl(ANNOTATIONS / "http007_proposition_relations_v1.jsonl")
    assert len(decisions) == 5
    assert len(relations) == 4
    ids = {x["decision_id"] for x in decisions}
    assert ids == {f"HTTP-007-DEC-{i:02d}" for i in range(1, 6)}
    assert all(x["source_proposition_id"] in props and x["target_proposition_id"] in props for x in relations)
    assert all(x["decision_id"] in ids and x["status"] == "researcher_ratified" for x in relations)
