import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from normtrace.provenance import link_evidence_to_sources, summarise_source_links


class TestProvenanceLinkage(unittest.TestCase):
    def evidence(self, url):
        return {
            "evidence_id": "E1",
            "episode_id": "HTTP-001",
            "url": url,
            "evidence_status": "inherited_prior_session",
            "supports_claim_ids": ["C1"],
            "contradicts_claim_ids": [],
        }

    def source(self, source_id, url, record_type="issue", record_id="123"):
        return {
            "source_record_id": source_id,
            "canonical_url": url,
            "record_type": record_type,
            "record_id": record_id,
            "review_status": "collected_unreviewed",
            "repository": "httpwg/http-core",
        }

    def test_exact_url_links_only_to_unique_source(self):
        url = "https://github.com/httpwg/http-core/issues/202"
        links = link_evidence_to_sources(
            [self.evidence(url)],
            [self.source("SRC1", url)],
        )
        self.assertEqual(links[0]["match_status"], "matched")
        self.assertEqual(links[0]["match_method"], "exact_url")
        self.assertEqual(links[0]["source_record_id"], "SRC1")

    def test_short_commit_sha_links_to_unique_full_sha(self):
        links = link_evidence_to_sources(
            [self.evidence("https://github.com/httpwg/http-core/commit/11a5c88a")],
            [self.source(
                "SRC_COMMIT", 
                "https://github.com/httpwg/http-core/commit/11a5c88a2effa67737fe766e97b5c7d3ce32ea38",
                "pr_commit",
                "11a5c88a2effa67737fe766e97b5c7d3ce32ea38",
            )],
        )
        self.assertEqual(links[0]["match_status"], "matched")
        self.assertEqual(links[0]["match_method"], "unique_commit_sha_prefix")

    def test_ambiguous_exact_url_is_not_arbitrarily_resolved(self):
        url = "https://github.com/httpwg/http-core/issues/202"
        links = link_evidence_to_sources(
            [self.evidence(url)],
            [self.source("SRC1", url), self.source("SRC2", url)],
        )
        self.assertEqual(links[0]["match_status"], "ambiguous")
        self.assertIsNone(links[0]["source_record_id"])
        self.assertEqual(links[0]["candidate_count"], 2)

    def test_commit_sha_is_not_matched_across_repositories(self):
        links = link_evidence_to_sources(
            [self.evidence("https://github.com/httpwg/http-core/commit/11a5c88a")],
            [{
                "source_record_id": "SRC_OTHER_REPO",
                "canonical_url": "https://github.com/other/spec/commit/11a5c88a2effa67737fe766e97b5c7d3ce32ea38",
                "record_type": "pr_commit",
                "record_id": "11a5c88a2effa67737fe766e97b5c7d3ce32ea38",
                "repository": "other/spec",
            }],
        )
        self.assertEqual(links[0]["match_status"], "unmatched")

    def test_unmatched_external_source_stays_unmatched(self):
        links = link_evidence_to_sources(
            [self.evidence("https://www.rfc-editor.org/rfc/rfc9110.html")],
            [self.source("SRC1", "https://github.com/httpwg/http-core/issues/202")],
        )
        self.assertEqual(links[0]["match_status"], "unmatched")
        self.assertIsNone(links[0]["source_record_id"])

    def test_link_does_not_upgrade_evidence_status_or_assert_support(self):
        url = "https://github.com/httpwg/http-core/issues/202"
        evidence = self.evidence(url)
        links = link_evidence_to_sources([evidence], [self.source("SRC1", url)])
        self.assertEqual(links[0]["evidence_status"], "inherited_prior_session")
        self.assertEqual(links[0]["linked_claim_ids"], ["C1"])
        self.assertEqual(links[0]["claim_relations"], [{"claim_id": "C1", "relation": "supports"}])
        self.assertIn("does not validate", links[0]["interpretation_note"])

    def test_http001_snapshot_provenance_integration(self):
        from normtrace.github_ingest import normalize_github_records
        from normtrace.io import read_jsonl

        repo_root = Path(__file__).resolve().parents[2]
        raw_path = repo_root / "data" / "processed" / "http_core" / "episode_001" / "complete_collection" / "discussion_records.jsonl"
        evidence_path = repo_root / "normative_change_lab" / "corpus" / "episodes" / "HTTP-001" / "evidence.jsonl"
        raw = read_jsonl(raw_path)
        evidence = read_jsonl(evidence_path)
        normalized = normalize_github_records(
            raw, episode_id="HTTP-001", repository="httpwg/http-core",
            collection_id="HTTP-EPISODE-001",
        )
        links = link_evidence_to_sources(evidence, normalized)
        summary = summarise_source_links(links)

        self.assertEqual(len(raw), 127)
        self.assertEqual(len(evidence), 14)
        self.assertEqual(summary["matched_count"], 9)
        self.assertEqual(summary["ambiguous_count"], 0)
        self.assertEqual(summary["unmatched_count"], 5)
        by_evidence = {row["evidence_id"]: row for row in links}
        # Merge commits and non-GitHub primary sources are not fabricated from nearby records.
        self.assertEqual(by_evidence["HTTP-001-E009"]["match_status"], "unmatched")
        self.assertEqual(by_evidence["HTTP-001-E012"]["match_status"], "unmatched")
        self.assertEqual(by_evidence["HTTP-001-E002"]["match_status"], "unmatched")

    def test_summary_separates_matched_ambiguous_and_unmatched(self):
        rows = [
            {"match_status": "matched", "match_method": "exact_url", "evidence_status": "primary_source_viewed"},
            {"match_status": "ambiguous", "match_method": "ambiguous_candidates", "evidence_status": "inherited_prior_session"},
            {"match_status": "unmatched", "match_method": "no_source_match", "evidence_status": "inherited_prior_session"},
        ]
        summary = summarise_source_links(rows)
        self.assertEqual(summary["evidence_count"], 3)
        self.assertEqual(summary["matched_count"], 1)
        self.assertEqual(summary["ambiguous_count"], 1)
        self.assertEqual(summary["unmatched_count"], 1)


if __name__ == "__main__":
    unittest.main()
