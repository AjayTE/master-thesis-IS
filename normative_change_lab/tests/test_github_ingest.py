import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from normtrace.github_ingest import (
    normalize_github_record,
    normalize_github_records,
    ingest_github_jsonl,
)


class TestGitHubIngest(unittest.TestCase):
    def test_issue_keeps_authorship_body_and_title_separate(self):
        raw = {
            "record_type": "issue",
            "source": "issue:202",
            "record_id": 123,
            "author": "evert",
            "title": "Issue title",
            "body": "Issue body",
            "html_url": "https://github.com/httpwg/http-core/issues/202",
        }
        result = normalize_github_record(raw, episode_id="HTTP-001")
        self.assertEqual(result["source_type"], "issue")
        self.assertEqual(result["record_author"], "evert")
        self.assertEqual(result["title"], "Issue title")
        self.assertEqual(result["body"], "Issue body")
        self.assertEqual(result["text"], "Issue title\n\nIssue body")
        self.assertEqual(result["thread_key"], "issue:202")
        self.assertEqual(result["raw_record"], raw)
        self.assertEqual(len(result["source_record_sha256"]), 64)

    def test_timeline_event_actor_is_separate_from_record_author(self):
        raw = {
            "record_type": "issue_timeline_event",
            "source": "issue:202",
            "record_id": 456,
            "author": "collector_author",
            "event": "labeled",
            "raw_event": {"actor": {"login": "event_actor"}},
        }
        result = normalize_github_record(raw, episode_id="HTTP-001")
        self.assertEqual(result["record_author"], "collector_author")
        self.assertEqual(result["event_actor"], "event_actor")
        self.assertEqual(result["text"], "labeled")

    def test_timeline_event_falls_back_to_nested_url_and_actor(self):
        raw = {
            "record_type": "issue_timeline_event",
            "source": "issue:202",
            "record_id": 456,
            "event": "commented",
            "raw_event": {
                "html_url": "https://github.com/httpwg/http-core/issues/202#issuecomment-456",
                "actor": {"login": "timeline_actor"},
            },
        }
        result = normalize_github_record(raw, episode_id="HTTP-001")
        self.assertEqual(result["canonical_url"], raw["raw_event"]["html_url"])
        self.assertEqual(result["event_actor"], "timeline_actor")

    def test_stable_id_does_not_depend_on_mapping_key_order(self):
        first = {"record_type": "issue_comment", "record_id": 99, "source": "issue:1", "body": "x"}
        second = {"body": "x", "source": "issue:1", "record_id": 99, "record_type": "issue_comment"}
        a = normalize_github_record(first, episode_id="HTTP-001")
        b = normalize_github_record(second, episode_id="HTTP-001")
        self.assertEqual(a["source_record_id"], b["source_record_id"])
        self.assertEqual(a["source_record_sha256"], b["source_record_sha256"])

    def test_commit_subject_is_preserved_and_included_in_text(self):
        raw = {
            "record_type": "pr_commit",
            "record_id": "abc123",
            "source": "pr:250",
            "subject": "Clarify request content semantics",
            "author": "editor",
        }
        result = normalize_github_record(raw, episode_id="HTTP-001")
        self.assertEqual(result["subject"], "Clarify request content semantics")
        self.assertEqual(result["text"], "Clarify request content semantics")

    def test_unknown_record_type_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "Unsupported GitHub record_type"):
            normalize_github_record({"record_type": "unknown"}, episode_id="HTTP-001")

    def test_duplicate_source_records_are_rejected(self):
        record = {"record_type": "issue_comment", "record_id": 99, "source": "issue:1", "body": "x"}
        with self.assertRaisesRegex(ValueError, "Duplicate GitHub source record"):
            normalize_github_records([record, record], episode_id="HTTP-001")

    def test_jsonl_ingest_writes_deterministic_records_and_manifest(self):
        records = [
            {"record_type": "issue", "record_id": 1, "source": "issue:1", "title": "T", "body": "B"},
            {"record_type": "pr_review", "record_id": 2, "source": "pr:1", "body": "Review"},
        ]
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "discussion_records.jsonl"
            output = root / "normalized.jsonl"
            manifest_path = root / "manifest.json"
            source.write_text("".join(json.dumps(r) + "\n" for r in records), encoding="utf-8")
            manifest = ingest_github_jsonl(
                source, output, episode_id="HTTP-001", collection_id="COLLECTION-1",
                manifest_path=manifest_path,
            )
            rows = [json.loads(line) for line in output.read_text(encoding="utf-8").splitlines()]
            stored_manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            self.assertEqual(manifest["record_count"], 2)
            self.assertEqual(manifest["record_type_counts"], {"issue": 1, "pr_review": 1})
            self.assertEqual(stored_manifest["output_sha256"], manifest["output_sha256"])
            self.assertEqual(rows[0]["collection_id"], "COLLECTION-1")
            self.assertEqual(rows[0]["review_status"], "collected_unreviewed")
            self.assertEqual(rows[0]["raw_record"], records[0])

    def test_ingest_reports_line_number_for_invalid_json(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "bad.jsonl"
            source.write_text('{"record_type": "issue"}\nnot-json\n', encoding="utf-8")
            with self.assertRaisesRegex(ValueError, r"bad.jsonl:2"):
                ingest_github_jsonl(source, root / "out.jsonl", episode_id="HTTP-001")


if __name__ == "__main__":
    unittest.main()
