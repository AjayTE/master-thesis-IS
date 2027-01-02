import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from normtrace.pipeline import run_baseline_pipeline


class TestBaselinePipeline(unittest.TestCase):
    def _run_http004(self, output_dir: Path):
        repo_root = Path(__file__).resolve().parents[2]
        episode_dir = repo_root / "data" / "real" / "http_core" / "episodes" / "HTTP-004"
        snapshot_path = (
            repo_root / "data" / "real" / "http_core" / "source_snapshots"
            / "HTTP-004" / "complete_collection" / "source_snapshot.json"
        )
        snapshot = json.loads(snapshot_path.read_text(encoding="utf-8"))
        source_jsonl = output_dir.parent / "http004_discussion_records.jsonl"
        with source_jsonl.open("w", encoding="utf-8", newline="\n") as handle:
            for row in snapshot["records"]:
                handle.write(json.dumps(row, ensure_ascii=False) + "\n")
        return run_baseline_pipeline(
            episode_dir=episode_dir,
            source_jsonl=source_jsonl,
            output_dir=output_dir,
            collection_id="HTTP-EPISODE-004",
            top_k=5,
            git_revision="stage1-http004-test",
        )

    def test_http004_real_case_pipeline_runs_and_is_reproducible(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            first = self._run_http004(root / "run-a")
            second = self._run_http004(root / "run-b")
            summary = first["summary"]

            self.assertEqual(summary["episode_id"], "HTTP-004")
            self.assertEqual(summary["source_record_count"], 54)
            self.assertEqual(summary["curated_evidence_count"], 9)
            self.assertEqual(summary["claim_count"], 8)
            self.assertEqual(summary["change_count"], 1)
            self.assertGreater(summary["normative_candidate_sentence_count"], 0)
            self.assertEqual(summary["retrieval_query_count"], 8)
            self.assertGreater(summary["graph_node_count"], 54)
            self.assertGreater(summary["graph_edge_count"], 54)
            self.assertEqual(summary["evidence_source_linkage"]["evidence_count"], 9)
            self.assertFalse(first["configuration"]["llm_inference"])
            self.assertEqual(first["run_id"], second["run_id"])

            hashes_a = {item["name"]: item["sha256"] for item in first["outputs"]}
            hashes_b = {item["name"]: item["sha256"] for item in second["outputs"]}
            self.assertEqual(hashes_a, hashes_b)
            graph = json.loads((root / "run-a" / "evidence_graph.json").read_text(encoding="utf-8"))
            source_nodes = [node for node in graph["nodes"] if node["type"] == "source_record"]
            self.assertEqual(len(source_nodes), 54)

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
