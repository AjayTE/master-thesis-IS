import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from normtrace.pipeline import run_baseline_pipeline


class TestBaselinePipeline(unittest.TestCase):
    def test_http001_end_to_end_baseline_is_reproducible(self):
        repo_root = Path(__file__).resolve().parents[2]
        episode_dir = repo_root / "normative_change_lab" / "corpus" / "episodes" / "HTTP-001"
        source_jsonl = (
            repo_root / "data" / "processed" / "http_core" / "episode_001"
            / "complete_collection" / "discussion_records.jsonl"
        )
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            first = run_baseline_pipeline(
                episode_dir=episode_dir, source_jsonl=source_jsonl,
                output_dir=root / "run-a", collection_id="HTTP-EPISODE-001",
                top_k=3, git_revision="test-revision",
            )
            second = run_baseline_pipeline(
                episode_dir=episode_dir, source_jsonl=source_jsonl,
                output_dir=root / "run-b", collection_id="HTTP-EPISODE-001",
                top_k=3, git_revision="test-revision",
            )
            summary = first["summary"]
            self.assertEqual(summary["source_record_count"], 127)
            self.assertEqual(summary["curated_evidence_count"], 14)
            self.assertEqual(summary["claim_count"], 8)
            self.assertEqual(summary["change_count"], 3)
            self.assertEqual(summary["evidence_source_linkage"]["matched_count"], 9)
            self.assertEqual(summary["evidence_source_linkage"]["unmatched_count"], 5)
            self.assertGreater(summary["normative_candidate_sentence_count"], 0)
            self.assertEqual(summary["retrieval_query_count"], 8)
            self.assertTrue(summary["structural_validation"]["valid"])
            self.assertFalse(first["configuration"]["llm_inference"])
            self.assertEqual(first["run_id"], second["run_id"])
            first_dir, second_dir = root / "run-a", root / "run-b"
            for filename in (
                "source_records.jsonl", "evidence_source_links.jsonl",
                "normative_candidates.jsonl", "retrieval_results.jsonl",
                "evidence_graph.json", "structural_validation.json", "run_summary.json",
            ):
                hashes_a = {item["name"]: item["sha256"] for item in first["outputs"]}
                hashes_b = {item["name"]: item["sha256"] for item in second["outputs"]}
                self.assertEqual(hashes_a[filename], hashes_b[filename])
                self.assertTrue((first_dir / filename).is_file())
                self.assertTrue((second_dir / filename).is_file())
            graph = json.loads((first_dir / "evidence_graph.json").read_text(encoding="utf-8"))
            source_nodes = [node for node in graph["nodes"] if node["type"] == "source_record"]
            self.assertEqual(len(source_nodes), 127)
            self.assertEqual(len(graph["unresolved_evidence_ids"]), 5)

    def test_existing_run_directory_is_never_overwritten(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "existing-run"
            output.mkdir()
            sentinel = output / "keep.txt"
            sentinel.write_text("original", encoding="utf-8")
            with self.assertRaisesRegex(FileExistsError, "never overwritten"):
                run_baseline_pipeline(
                    episode_dir="missing", source_jsonl="missing.jsonl",
                    output_dir=output,
                )
            self.assertEqual(sentinel.read_text(encoding="utf-8"), "original")

    def test_top_k_must_be_positive(self):
        with self.assertRaisesRegex(ValueError, "top_k must be >= 1"):
            run_baseline_pipeline(
                episode_dir="missing", source_jsonl="missing.jsonl",
                output_dir="unused", top_k=0,
            )


if __name__ == "__main__":
    unittest.main()
