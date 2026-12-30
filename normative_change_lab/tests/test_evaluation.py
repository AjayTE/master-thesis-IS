import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from normtrace.evaluation import classification_metrics, evidence_link_metrics, exact_span_metrics

class TestEvaluation(unittest.TestCase):
    def test_classification_metrics(self):
        out = classification_metrics(["a", "b", "a"], ["a", "a", "a"])
        self.assertAlmostEqual(out["accuracy"], 2/3)
        self.assertAlmostEqual(out["per_label"]["b"]["recall"], 0.0)

    def test_link_set_metrics(self):
        out = evidence_link_metrics(["E1", "E2"], ["E1", "E3"])
        self.assertEqual((out["tp"], out["fp"], out["fn"]), (1, 1, 1))

    def test_empty_gold_and_prediction(self):
        out = evidence_link_metrics([], [])
        self.assertEqual(out["f1"], 0.0)

    def test_span_metrics(self):
        out = exact_span_metrics([(1, 3), (4, 6)], [(1, 3)])
        self.assertEqual(out["precision"], 1.0)
        self.assertEqual(out["recall"], 0.5)

if __name__ == "__main__": unittest.main()
