import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from normtrace.snapshot_materializer import materialize_source_snapshots


def write_snapshot(path, episode, records, *, notes=None, dossier=None, issues=None, prs=None):
    value = {
        "manifest": {
            "episode_id": episode,
            "repository": "httpwg/http-core",
            "issues": issues or [],
            "pull_requests": prs or [],
            "notes": notes or [],
        },
        "records": records,
    }
    if dossier is not None:
        value["pull_request_dossier"] = dossier
    path.write_text(json.dumps(value), encoding="utf-8")


class TestSourceSnapshotMaterializer(unittest.TestCase):
    def test_merges_partial_snapshots_and_preserves_record_types(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            issue_file = root / "issue.json"
            pr_file = root / "pr.json"
            output = root / "out"
            issue_record = {
                "record_type": "issue", "source": "issue:10", "record_id": 100,
                "created_at": "2020-01-01T00:00:00Z", "title": "Issue",
            }
            comment_record = {
                "record_type": "issue_comment", "source": "issue:10", "record_id": 101,
                "created_at": "2020-01-02T00:00:00Z", "body": "Comment",
            }
            pr_record = {
                "record_type": "pull_request", "source": "pull_request:20", "record_id": 200,
                "created_at": "2020-01-03T00:00:00Z", "title": "PR",
            }
            write_snapshot(issue_file, "HTTP-TEST", [issue_record, comment_record],
                           notes=["issue part"], issues=[10])
            write_snapshot(pr_file, "HTTP-TEST", [pr_record],
                           notes=["PR part"], prs=[20], dossier={"patches": []})

            manifest = materialize_source_snapshots([issue_file, pr_file], output)
            rows = [
                json.loads(line) for line in
                (output / "discussion_records.jsonl").read_text(encoding="utf-8").splitlines()
            ]
            self.assertEqual(len(rows), 3)
            self.assertEqual([row["record_type"] for row in rows],
                             ["issue", "issue_comment", "pull_request"])
            self.assertEqual(manifest["discussion_record_count"], 3)
            self.assertEqual(manifest["issue_ids"], [10])
            self.assertEqual(manifest["pull_request_ids"], [20])
            self.assertEqual(manifest["pull_request_dossier_count"], 1)
            self.assertEqual(manifest["source_notes"], ["issue part", "PR part"])
            dossiers = json.loads((output / "pr_dossiers.json").read_text(encoding="utf-8"))
            self.assertEqual(len(dossiers), 1)

    def test_duplicate_source_record_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            row = {"record_type": "issue_comment", "source": "issue:1", "record_id": 9}
            first, second = root / "a.json", root / "b.json"
            write_snapshot(first, "HTTP-TEST", [row])
            write_snapshot(second, "HTTP-TEST", [row])
            with self.assertRaisesRegex(ValueError, "Duplicate source record"):
                materialize_source_snapshots([first, second], root / "out")

    def test_mixed_episodes_are_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            first, second = root / "a.json", root / "b.json"
            write_snapshot(first, "HTTP-001", [])
            write_snapshot(second, "HTTP-002", [])
            with self.assertRaisesRegex(ValueError, "one episode"):
                materialize_source_snapshots([first, second], root / "out")

    def test_existing_outputs_are_never_overwritten(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "source.json"
            write_snapshot(source, "HTTP-TEST", [])
            output = root / "out"
            output.mkdir()
            (output / "discussion_records.jsonl").write_text("keep", encoding="utf-8")
            with self.assertRaisesRegex(FileExistsError, "Refusing to overwrite"):
                materialize_source_snapshots([source], output)
            self.assertEqual(
                (output / "discussion_records.jsonl").read_text(encoding="utf-8"), "keep"
            )


if __name__ == "__main__":
    unittest.main()
