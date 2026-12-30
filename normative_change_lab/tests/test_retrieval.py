import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from normtrace.retrieval import BM25, tokenize

class TestBM25(unittest.TestCase):
    def test_relevant_doc_ranks_first(self):
        docs = [
            {"id": "a", "text": "DELETE request content and method semantics"},
            {"id": "b", "text": "Cache freshness and validators"},
            {"id": "c", "text": "GET request content"},
        ]
        hits = BM25(docs).search("DELETE request content", top_k=2)
        self.assertEqual(hits[0].doc_id, "a")

    def test_empty_query_returns_no_hits(self):
        docs = [{"id": "a", "text": "HTTP request"}]
        self.assertEqual(BM25(docs).search("", 5), [])

    def test_parameter_validation(self):
        with self.assertRaises(ValueError): BM25([], k1=0)
        with self.assertRaises(ValueError): BM25([]).search("query", 0)

if __name__ == "__main__": unittest.main()
