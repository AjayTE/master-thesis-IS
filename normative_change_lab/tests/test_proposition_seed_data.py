import json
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
        self.assertEqual(summary["with_evidence_ids"], 7)
        self.assertEqual(sum(bool(row["evidence_ids"]) for row in records), 7)
        self.assertTrue(all(row["annotation_status"] == "machine_candidate" for row in records))
        self.assertTrue(all(row["confidence"] is None for row in records))

        alignments = propose_adjacent_alignments(records, min_sequence_similarity=0.15)
        self.assertEqual(len(alignments), 5)
        self.assertTrue(all(row["semantic_change_status"] == "unadjudicated" for row in alignments))
        self.assertTrue(all(row["direction"] == "unresolved" for row in alignments))


    def test_seed_provenance_resolves_to_commit_inventory_and_episode_evidence(self):
        project_root = Path(__file__).resolve().parents[1]
        repo_root = project_root.parent
        source = project_root / "corpus" / "propositions" / "normative_propositions.jsonl"
        records = read_jsonl(source)
        inventory_paths = {
            "HTTP-003": repo_root / "data" / "processed" / "http_core" / "episode_003" / "git_dossier" / "commit_inventory.json",
            "HTTP-004": repo_root / "data" / "processed" / "http_core" / "episode_004" / "git_dossier" / "selected_commit_inventory.json",
        }
        source_index = {}
        evidence_index = {}
        for episode_id, inventory_path in inventory_paths.items():
            inventory = json.loads(inventory_path.read_text(encoding="utf-8"))
            for commit in inventory["commits"]:
                source_record_id = f"{episode_id}-GIT-{commit['full_hash'][:12]}"
                source_index[source_record_id] = (episode_id, inventory["target_file"], commit)
            evidence_path = project_root / "corpus" / "episodes" / episode_id / "evidence.jsonl"
            evidence_index[episode_id] = {
                row["evidence_id"] for row in read_jsonl(evidence_path)
            }
        for row in records:
            self.assertTrue(row["surface_sha256"])
            self.assertEqual(
                row["document_uri"],
                f"https://github.com/httpwg/http-core/blob/{row['version_id']}/{row['document_id']}",
            )
            self.assertTrue(row["section"])
            self.assertTrue(row["document_locator"].startswith(row["section"] + "#L"))
            self.assertTrue(row["evidence_ids"])
            self.assertTrue(row["source_record_ids"])
            for evidence_id in row["evidence_ids"]:
                self.assertIn(evidence_id, evidence_index[row["episode_id"]])
            for source_record_id in row["source_record_ids"]:
                self.assertIn(source_record_id, source_index)
                episode_id, target_file, commit = source_index[source_record_id]
                self.assertEqual(episode_id, row["episode_id"])
                self.assertEqual(target_file, row["document_id"])
                is_version_commit = commit["full_hash"] == row["version_id"]
                is_parent_side = row["version_id"] in (commit.get("parents") or [])
                self.assertTrue(is_version_commit or is_parent_side)
                if is_parent_side:
                    # Baseline text is the removed side of the first PR patch.
                    self.assertIn("&MAY;", commit["patch_text"])


if __name__ == "__main__":
    unittest.main()
