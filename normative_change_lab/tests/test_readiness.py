import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from normtrace.readiness import profile_corpus, render_markdown


class TestCorpusReadiness(unittest.TestCase):
    def test_current_http_core_corpus_profile_is_reproducible(self):
        repo_root = Path(__file__).resolve().parents[2]
        report = profile_corpus(repo_root / "normative_change_lab")
        summary = report["summary"]
        self.assertEqual(summary["episode_count"], 9)
        self.assertEqual(summary["claim_count"], 45)
        self.assertEqual(summary["evidence_count"], 49)
        self.assertEqual(summary["change_count"], 12)
        self.assertEqual(summary["inherited_evidence_count"], 10)
        self.assertEqual(summary["claims_without_evidence_count"], 0)
        self.assertEqual(summary["evidence_without_claim_links_count"], 0)
        self.assertEqual(summary["changes_without_evidence_count"], 0)
        self.assertEqual(summary["structural_error_count"], 0)
        self.assertEqual(
            summary["evidence_status_counts"],
            {
                "final_standard_viewed": 5,
                "inherited_prior_session": 10,
                "participant_report_primary_source_viewed": 1,
                "primary_source_viewed": 33,
            },
        )
        self.assertEqual(len(report["episodes"]), 9)
        markdown = render_markdown(report)
        self.assertIn("Corpus readiness and provenance profile", markdown)
        self.assertIn("HTTP-008", markdown)
        self.assertIn("inherited_evidence_requires_reverification", markdown)

    def test_empty_project_is_rejected(self):
        with self.assertRaisesRegex(FileNotFoundError, "Episode directory does not exist"):
            profile_corpus("path-that-does-not-exist")


if __name__ == "__main__":
    unittest.main()
