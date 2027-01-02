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
        git_inventory = repo_root / "data" / "processed" / "http_core" / "episode_001" / "git_dossier" / "commit_inventory.json"
        git_patches = repo_root / "data" / "processed" / "http_core" / "episode_001" / "git_dossier" / "patches"
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            first = run_baseline_pipeline(
                episode_dir=episode_dir, source_jsonl=source_jsonl,
                output_dir=root / "run-a", collection_id="HTTP-EPISODE-001",
                top_k=3, git_inventory_json=git_inventory, git_patches_dir=git_patches,
                git_revision="test-revision",
            )
            second = run_baseline_pipeline(
                episode_dir=episode_dir, source_jsonl=source_jsonl,
                output_dir=root / "run-b", collection_id="HTTP-EPISODE-001",
                top_k=3, git_inventory_json=git_inventory, git_patches_dir=git_patches,
                git_revision="test-revision",
            )
            summary = first["summary"]
            self.assertEqual(summary["source_record_count"], 127)
            self.assertEqual(summary["curated_evidence_count"], 14)
            self.assertEqual(summary["claim_count"], 8)
            self.assertEqual(summary["change_count"], 3)
            self.assertEqual(summary["git_document_change_count"], 16)
            self.assertEqual(summary["git_history"]["commit_count"], 16)
            self.assertEqual(summary["git_history"]["patch_count"], 16)
            self.assertEqual(summary["git_history"]["patch_size_mismatch_count"], 0)
            self.assertGreater(summary["git_history"]["added_normative_mention_count"], 0)
            self.assertGreater(summary["git_history"]["removed_normative_mention_count"], 0)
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
                "git_document_changes.jsonl", "evidence_graph.json", "structural_validation.json", "run_summary.json",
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
            history_nodes = [node for node in graph["nodes"] if node["type"] == "document_change_commit"]
            self.assertEqual(len(history_nodes), 16)
            self.assertGreater(sum(1 for edge in graph["edges"] if edge["type"] == "git_parent_of"), 0)

    def test_http002_second_episode_runs_with_embedded_git_patches(self):
        repo_root = Path(__file__).resolve().parents[2]
        episode_dir = repo_root / "normative_change_lab" / "corpus" / "episodes" / "HTTP-002"
        source_jsonl = (
            repo_root / "data" / "processed" / "http_core" / "episode_002"
            / "complete_collection" / "discussion_records.jsonl"
        )
        inventory = (
            repo_root / "data" / "processed" / "http_core" / "episode_002"
            / "git_dossier" / "commit_inventory.json"
        )
        with tempfile.TemporaryDirectory() as tmp:
            manifest = run_baseline_pipeline(
                episode_dir=episode_dir,
                source_jsonl=source_jsonl,
                output_dir=Path(tmp) / "http002",
                collection_id="HTTP-EPISODE-002",
                git_inventory_json=inventory,
                top_k=5,
                git_revision="test-revision",
            )
            summary = manifest["summary"]
            self.assertEqual(summary["source_record_count"], 92)
            self.assertEqual(summary["curated_evidence_count"], 8)
            self.assertEqual(summary["claim_count"], 8)
            self.assertEqual(summary["change_count"], 2)
            self.assertEqual(summary["git_document_change_count"], 3)
            self.assertEqual(summary["git_history"]["patch_count"], 3)
            self.assertEqual(summary["git_history"]["patch_size_mismatch_count"], 0)
            self.assertGreater(summary["evidence_source_linkage"]["matched_count"], 0)
            self.assertTrue(summary["structural_validation"]["valid"])
            self.assertTrue(manifest["configuration"]["git_history_ingested"])
            graph_path = Path(tmp) / "http002" / "evidence_graph.json"
            graph = json.loads(graph_path.read_text(encoding="utf-8"))
            self.assertEqual(sum(node["type"] == "document_change_commit" for node in graph["nodes"]), 3)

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
