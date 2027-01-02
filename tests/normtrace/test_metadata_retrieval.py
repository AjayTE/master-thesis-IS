from normtrace.metadata_retrieval import FieldedBM25


def test_title_weight_can_lift_metadata_match():
    docs = [
        {"id": "a", "title": "URI normalization responsibility", "body": "general discussion"},
        {"id": "b", "title": "Other", "body": "URI normalization responsibility"},
    ]
    title_boost = FieldedBM25(docs, field_weights={"title": 3.0, "body": 1.0})
    body_only = FieldedBM25(docs, field_weights={"title": 0.0, "body": 1.0})
    assert title_boost.search("URI normalization responsibility", 2)[0].doc_id == "a"
    assert body_only.search("URI normalization responsibility", 2)[0].doc_id == "b"


def test_retrieval_is_deterministic_and_ignores_zero_score_docs():
    docs = [
        {"id": "b", "title": "alpha", "body": ""},
        {"id": "a", "title": "alpha", "body": ""},
        {"id": "z", "title": "unrelated", "body": ""},
    ]
    retriever = FieldedBM25(docs)
    assert [x.doc_id for x in retriever.search("alpha", 3)] == ["a", "b"]
    assert retriever.search("no matching term", 3) == []


def test_empty_documents_and_empty_fields_are_supported():
    assert FieldedBM25([]).search("query") == []
    docs = [{"id": "x", "title": None, "body": None, "metadata": None}]
    assert FieldedBM25(docs).search("query") == []
