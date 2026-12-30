import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from normtrace.git_history import load_git_history, summarise_git_history


class TestGitHistoryIngestion(unittest.TestCase):
    def write_inventory(self, root, commits):
        inventory = root / "inventory.json"
        inventory.write_text(json.dumps({
            "episode_id": "HTTP-001",
            "repository": "httpwg/http-core",
            "target_file": "draft-ietf-httpbis-semantics-latest.xml",
            "commits": commits,
        }), encoding="utf-8")
        return inventory

    def test_synthetic_patch_extracts_added_and_removed_rfcxml_terms(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            patches = root / "patches"
            patches.mkdir()
            patch_text = (
                "diff --git a/spec.xml b/spec.xml\n"
                "--- a/spec.xml\n"
                "+++ b/spec.xml\n"
                "@@ -1 +1 @@\n"
                "-A client &MUST; send it.\n"
                "+A client &SHOULD-NOT; send it.\n"
            )
            (patches / "test.patch").write_text(patch_text, encoding="utf-8")
            inventory = self.write_inventory(root, [{
                "full_hash": "1" * 40,
                "short_hash": "1" * 8,
                "author": "Editor",
                "authored_at": "2020-01-01T00:00:00Z",
                "subject": "Change requirement",
                "commit_type": "content_change",
                "patch_file": "test.patch",
                "patch_bytes": len(patch_text.encode("utf-8")),
                "parents": [],
            }])
            rows = load_git_history(inventory, patches, episode_id="HTTP-001")
            self.assertEqual(len(rows), 1)
            row = rows[0]
            self.assertEqual(row["added_line_count"], 1)
            self.assertEqual(row["removed_line_count"], 1)
            self.assertEqual(row["added_normative_mentions"][0]["surface"], "&SHOULD-NOT;")
            self.assertEqual(row["added_normative_mentions"][0]["normalized_force"], "recommendation_against")
            self.assertEqual(row["removed_normative_mentions"][0]["surface"], "&MUST;")
            self.assertTrue(row["patch_size_matches_inventory"])
            self.assertEqual(len(row["patch_sha256"]), 64)

    def test_real_http001_history_loads_all_selected_patches(self):
        repo_root = Path(__file__).resolve().parents[2]
        inventory = repo_root / "data" / "processed" / "http_core" / "episode_001" / "git_dossier" / "commit_inventory.json"
        patches = repo_root / "data" / "processed" / "http_core" / "episode_001" / "git_dossier" / "patches"
        rows = load_git_history(inventory, patches, episode_id="HTTP-001")
        summary = summarise_git_history(rows)
        self.assertEqual(len(rows), 16)
        self.assertEqual(len({row["commit_sha"] for row in rows}), 16)
        self.assertEqual(summary["patch_count"], 16)
        self.assertGreater(summary["commits_with_added_normative_surface"], 0)
        self.assertGreater(summary["commits_with_removed_normative_surface"], 0)
        self.assertTrue(all(row["patch_sha256"] for row in rows))
        self.assertTrue(any(row["commit_type"] == "upstream_sync_merge" for row in rows))
        self.assertTrue(any(row["commit_type"] == "pr_integration_merge" for row in rows))

    def test_embedded_patch_inventory_needs_no_patch_directory(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            patch_text = (
                "diff --git a/spec.xml b/spec.xml\n"
                "--- a/spec.xml\n"
                "+++ b/spec.xml\n"
                "@@ -1 +1 @@\n"
                "-A client &MUST; send it.\n"
                "+A client &SHOULD-NOT; send it.\n"
            )
            inventory = self.write_inventory(root, [{
                "full_hash": "5" * 40,
                "patch_file": "55555555.patch",
                "patch_text": patch_text,
                "parents": [],
            }])
            rows = load_git_history(inventory, episode_id="HTTP-001")
            self.assertEqual(len(rows), 1)
            self.assertEqual(rows[0]["patch_storage"], "embedded_in_inventory")
            self.assertEqual(rows[0]["added_normative_mentions"][0]["surface"], "&SHOULD-NOT;")
            self.assertEqual(rows[0]["patch_bytes_actual"], len(patch_text.encode("utf-8")))

    def test_duplicate_commit_sha_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            patches = root / "patches"
            patches.mkdir()
            (patches / "test.patch").write_text("", encoding="utf-8")
            commit = {
                "full_hash": "2" * 40,
                "patch_file": "test.patch",
                "parents": [],
            }
            inventory = self.write_inventory(root, [commit, commit])
            with self.assertRaisesRegex(ValueError, "Duplicate full commit SHA"):
                load_git_history(inventory, patches, episode_id="HTTP-001")

    def test_missing_patch_is_not_silently_ignored(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            patches = root / "patches"
            patches.mkdir()
            inventory = self.write_inventory(root, [{
                "full_hash": "3" * 40,
                "patch_file": "missing.patch",
                "parents": [],
            }])
            with self.assertRaisesRegex(FileNotFoundError, "Patch file for commit"):
                load_git_history(inventory, patches, episode_id="HTTP-001")

    def test_patch_path_traversal_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            patches = root / "patches"
            patches.mkdir()
            inventory = self.write_inventory(root, [{
                "full_hash": "4" * 40,
                "patch_file": "../outside.patch",
                "parents": [],
            }])
            with self.assertRaisesRegex(ValueError, "Unsafe patch_file path"):
                load_git_history(inventory, patches, episode_id="HTTP-001")


if __name__ == "__main__":
    unittest.main()
