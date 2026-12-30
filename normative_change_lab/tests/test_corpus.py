import json
import tempfile
import unittest
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from normtrace.corpus import export_corpus, load_episode_bundles


class TestCorpusExport(unittest.TestCase):
    def make_episode(self, root: Path, episode_id: str = "E1") -> None:
        folder = root / "corpus" / "episodes" / episode_id
        folder.mkdir(parents=True)
        (folder / "episode.json").write_text(json.dumps({"episode_id": episode_id, "title": "Test"}), encoding="utf-8")
        (folder / "claims.json").write_text(json.dumps([{"claim_id": f"{episode_id}-C1", "episode_id": episode_id}]), encoding="utf-8")
        (folder / "evidence.jsonl").write_text(json.dumps({"evidence_id": f"{episode_id}-E1", "episode_id": episode_id}) + "\n", encoding="utf-8")
        (folder / "changes.json").write_text(json.dumps([{"change_id": f"{episode_id}-CH1", "episode_id": episode_id}]), encoding="utf-8")

    def test_loads_structured_bundles_and_ignores_legacy_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_episode(root)
            legacy = root / "corpus" / "episodes" / "legacy.md"
            legacy.parent.mkdir(parents=True, exist_ok=True)
            legacy.write_text("legacy", encoding="utf-8")
            bundles = load_episode_bundles(root / "corpus" / "episodes")
            self.assertEqual(len(bundles), 1)
            self.assertEqual(bundles[0]["episode"]["episode_id"], "E1")

    def test_export_writes_consistent_flat_tables(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_episode(root)
            stats = export_corpus(root)
            self.assertEqual(stats["episodes"], 1)
            self.assertEqual(stats["claims"], 1)
            self.assertEqual(stats["evidence"], 1)
            self.assertTrue((root / "data_export" / "evidence.csv").exists())

    def test_export_rejects_episode_mismatch(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_episode(root)
            folder = root / "corpus" / "episodes" / "E1"
            (folder / "claims.json").write_text(json.dumps([{"claim_id": "E1-C1", "episode_id": "E2"}]), encoding="utf-8")
            with self.assertRaises(ValueError):
                export_corpus(root)

if __name__ == "__main__":
    unittest.main()
