import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from normtrace.alignment import propose_adjacent_alignments
from normtrace.io import read_jsonl
from normtrace.propositions import validate_proposition_records


class TestSourceVerifiedPropositionSeed(unittest.TestCase):
    def test_seed_records_validate_and_align_without_semantic_labels(self):
        project_root = Path(__file__).resolve().parents[1]
        source = project_root / "corpus" / "propositions" / "normative_propositions.jsonl"
        records = read_jsonl(source)
        summary = validate_proposition_records(records)
        self.assertEqual(summary["proposition_count"], 7)
        self.assertEqual(summary["human_reviewed_or_adjudicated"], 0)
        self.assertEqual(sum(bool(row["evidence_ids"]) for row in records), 0)
        self.assertTrue(all(row["annotation_status"] == "machine_candidate" for row in records))
        self.assertTrue(all(row["confidence"] is None for row in records))

        alignments = propose_adjacent_alignments(records, min_sequence_similarity=0.15)
        self.assertEqual(len(alignments), 5)
        self.assertTrue(all(row["semantic_change_status"] == "unadjudicated" for row in alignments))
        self.assertTrue(all(row["direction"] == "unresolved" for row in alignments))


if __name__ == "__main__":
    unittest.main()
