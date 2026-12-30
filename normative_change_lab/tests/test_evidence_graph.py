import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from normtrace.evidence_graph import validate_episode_bundle, build_evidence_graph, summarise_validation

class TestEvidenceGraph(unittest.TestCase):
    def setUp(self):
        self.episode = {"episode_id": "X1", "title": "test"}
        self.claims = [{"claim_id": "C1", "episode_id": "X1", "text": "A claim", "evidence_ids": ["E1"]}]
        self.evidence = [{"evidence_id": "E1", "episode_id": "X1", "source_type": "issue", "source_id": "#1", "url": "https://example.test/1", "evidence_status": "viewed", "supports_claim_ids": ["C1"], "contradicts_claim_ids": []}]
        self.changes = [{"change_id": "CH1", "episode_id": "X1", "from_claim_id": "C1", "to_claim_id": "C1", "evidence_ids": ["E1"]}]

    def test_valid_bundle(self):
        self.assertEqual(validate_episode_bundle(self.episode, self.claims, self.evidence, self.changes), [])

    def test_missing_evidence_link_is_error(self):
        bad = [{**self.claims[0], "evidence_ids": ["DOES_NOT_EXIST"]}]
        report = summarise_validation(validate_episode_bundle(self.episode, bad, self.evidence, self.changes))
        self.assertFalse(report["valid"])
        self.assertIn("missing_claim_evidence", report["by_code"])

    def test_episode_mismatch_is_error(self):
        bad = [{**self.evidence[0], "episode_id": "OTHER"}]
        report = summarise_validation(validate_episode_bundle(self.episode, self.claims, bad))
        self.assertFalse(report["valid"])

    def test_graph_relations_are_materialised(self):
        graph = build_evidence_graph(self.episode, self.claims, self.evidence, self.changes)
        edge_types = {e["type"] for e in graph["edges"]}
        self.assertTrue({"supports", "from_state", "to_state", "evidences_change"}.issubset(edge_types))

if __name__ == "__main__": unittest.main()
