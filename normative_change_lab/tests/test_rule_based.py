import json
import re
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from normtrace.io import read_jsonl
from normtrace.rule_based import (
    extract_rule_based_propositions,
    run_rule_based_extraction,
)


class TestRuleBasedPropositionExtraction(unittest.TestCase):
    def setUp(self):
        self.project_root = Path(__file__).resolve().parents[1]
        self.input_path = (
            self.project_root / "corpus" / "propositions"
            / "versioned_extraction_inputs_v1.jsonl"
        )
        self.inputs = read_jsonl(self.input_path)

    def test_rule_baseline_emits_exact_sentence_candidates(self):
        candidates = extract_rule_based_propositions(self.inputs)
        self.assertEqual(len(candidates), 11)
        self.assertEqual(sum(row["modal_surface"].casefold() == "can" for row in candidates), 6)
        self.assertEqual(sum(row["modal_surface"] == "&MAY;" for row in candidates), 2)
        self.assertEqual(sum(row["modal_surface"] == "&RECOMMENDED;" for row in candidates), 3)
        self.assertTrue(all(row["annotation_status"] == "machine_candidate" for row in candidates))
        self.assertTrue(all(row["extraction_method"] == "heuristic" for row in candidates))
        self.assertTrue(all(row["confidence"] is None for row in candidates))

        for candidate in candidates:
            source = next(
                row for row in self.inputs
                if candidate["episode_id"] == row["episode_id"]
                and candidate["version_id"] == row["version_id"]
                and candidate["document_locator"].startswith(row["document_locator"] + "[char=")
            )
            match = re.search(
                r"\[char=(\d+):(\d+);cue=(\d+):(\d+)\]$",
                candidate["document_locator"],
            )
            self.assertIsNotNone(match)
            start, end, cue_start, cue_end = map(int, match.groups())
            self.assertEqual(source["source_text"][start:end], candidate["surface_text"])
            self.assertEqual(
                source["source_text"][cue_start:cue_end],
                candidate["modal_surface"],
            )
            self.assertIsNone(candidate["actor"])
            self.assertIsNone(candidate["action"])
            self.assertIsNone(candidate["object"])
            self.assertIsNone(candidate["scope"])
            self.assertIsNone(candidate["condition"])
        can_candidates = [row for row in candidates if row["modal_surface"].casefold() == "can"]
        self.assertTrue(all(row["force"] == "unclear" for row in can_candidates))

    def test_bcp14_only_ablation_does_not_promote_prose_can(self):
        candidates = extract_rule_based_propositions(
            self.inputs,
            include_lowercase_candidates=False,
            include_prose_can=False,
        )
        self.assertEqual(len(candidates), 5)
        self.assertFalse(any(row["modal_surface"].casefold() == "can" for row in candidates))

    def test_run_writes_same_proposition_schema_and_manifest_without_overwrite(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "rule-run"
            manifest = run_rule_based_extraction(self.inputs, output)
            self.assertEqual(manifest["input_record_count"], 7)
            self.assertEqual(manifest["candidate_proposition_count"], 11)
            propositions = read_jsonl(output / "propositions.jsonl")
            task_results = read_jsonl(output / "task_results.jsonl")
            self.assertEqual(len(propositions), 11)
            self.assertEqual(len(task_results), 7)
            saved_manifest = json.loads(
                (output / "run_manifest.json").read_text(encoding="utf-8")
            )
            self.assertEqual(saved_manifest, manifest)
            with self.assertRaisesRegex(FileExistsError, "Refusing to overwrite"):
                run_rule_based_extraction(self.inputs, output)


if __name__ == "__main__":
    unittest.main()
