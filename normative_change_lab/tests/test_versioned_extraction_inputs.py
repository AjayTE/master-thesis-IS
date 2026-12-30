import hashlib
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from normtrace.extraction_inputs import (
    build_dataset_manifest,
    build_versioned_extraction_inputs,
    render_jsonl,
)
from normtrace.io import read_jsonl
from normtrace.propositions import surface_digest


class TestVersionedExtractionInputFixture(unittest.TestCase):
    def setUp(self):
        self.project_root = Path(__file__).resolve().parents[1]
        self.repo_root = self.project_root.parent
        self.proposition_path = (
            self.project_root / "corpus" / "propositions" / "normative_propositions.jsonl"
        )
        self.inventory_paths = {
            "HTTP-003": self.repo_root / "data" / "processed" / "http_core"
            / "episode_003" / "git_dossier" / "commit_inventory.json",
            "HTTP-004": self.repo_root / "data" / "processed" / "http_core"
            / "episode_004" / "git_dossier" / "selected_commit_inventory.json",
        }

    def test_committed_fixture_is_deterministically_reproducible(self):
        propositions = read_jsonl(self.proposition_path)
        inventories = {
            episode_id: json.loads(path.read_text(encoding="utf-8"))
            for episode_id, path in self.inventory_paths.items()
        }
        rows, lineage = build_versioned_extraction_inputs(propositions, inventories)
        input_path = (
            self.project_root / "corpus" / "propositions"
            / "versioned_extraction_inputs_v1.jsonl"
        )
        manifest_path = (
            self.project_root / "corpus" / "propositions"
            / "versioned_extraction_inputs_v1_manifest.json"
        )
        self.assertEqual(input_path.read_text(encoding="utf-8"), render_jsonl(rows))
        self.assertTrue(render_jsonl(rows).endswith("\n"))
        self.assertEqual(render_jsonl(rows).count("\n"), len(rows))
        expected_manifest = build_dataset_manifest(
            rows,
            lineage,
            proposition_path=self.proposition_path.relative_to(self.repo_root).as_posix(),
            proposition_file_sha256=hashlib.sha256(self.proposition_path.read_bytes()).hexdigest(),
            inventory_file_sha256={
                path.relative_to(self.repo_root).as_posix(): hashlib.sha256(path.read_bytes()).hexdigest()
                for path in self.inventory_paths.values()
            },
        )
        stored_manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        self.assertEqual(stored_manifest, expected_manifest)
        self.assertEqual(stored_manifest["input_record_count"], 7)
        self.assertEqual(stored_manifest["episode_counts"], {"HTTP-003": 4, "HTTP-004": 3})
        self.assertEqual(stored_manifest["distinct_document_version_count"], 6)
        self.assertEqual(
            stored_manifest["source_version_relation_counts"],
            {"commit_tree": 6, "parent_side_of_patch": 1},
        )
        self.assertEqual(stored_manifest["negative_control_count"], 0)

    def test_model_input_rows_do_not_contain_seed_labels(self):
        input_path = (
            self.project_root / "corpus" / "propositions"
            / "versioned_extraction_inputs_v1.jsonl"
        )
        rows = read_jsonl(input_path)
        seed_fields = {
            "proposition_id", "requirement_family_id", "modal_surface", "force",
            "actor", "action", "object", "scope", "condition", "polarity",
            "exception", "annotation_status", "extraction_method", "confidence",
        }
        self.assertEqual(len(rows), 7)
        for row in rows:
            self.assertFalse(seed_fields.intersection(row))
            self.assertEqual(row["source_text_sha256"], surface_digest(row["source_text"]))
            self.assertEqual(
                row["document_uri"],
                f"https://github.com/httpwg/http-core/blob/{row['version_id']}/{row['document_id']}",
            )
            self.assertTrue(row["source_record_ids"])
            self.assertTrue(row["evidence_ids"])

    def test_parent_side_http003_base_is_explicit(self):
        rows = read_jsonl(
            self.project_root / "corpus" / "propositions"
            / "versioned_extraction_inputs_v1.jsonl"
        )
        baseline = next(row for row in rows if row["input_id"] == "HTTP-003-INPUT-001")
        self.assertEqual(baseline["source_version_relation"], "parent_side_of_patch")
        self.assertEqual(
            baseline["source_patch_commit_sha"],
            "8bc0ea53faf2cafc076315bd56541781743781e2",
        )
        self.assertEqual(
            baseline["version_id"],
            "1e1fd0f74bc56ff1d688ea3e1d5b72a4e70bf596",
        )


if __name__ == "__main__":
    unittest.main()
