import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from normtrace.normative import extract_mentions, extract_candidate_sentences

class TestNormative(unittest.TestCase):
    def test_extracts_uppercase_and_lowercase_separately(self):
        text = "A client SHOULD NOT send content. A server should not rely on it."
        mentions = extract_mentions(text)
        self.assertEqual([m.surface for m in mentions], ["SHOULD NOT", "should not"])
        self.assertTrue(mentions[0].is_bcp14_surface)
        self.assertFalse(mentions[1].is_bcp14_surface)

    def test_longest_match_prevents_partial_overlap(self):
        mentions = extract_mentions("The sender MUST NOT forward it.")
        self.assertEqual(len(mentions), 1)
        self.assertEqual(mentions[0].surface, "MUST NOT")

    def test_offsets_point_to_exact_text(self):
        text = "x SHOULD act."
        mention = extract_mentions(text)[0]
        self.assertEqual(text[mention.start:mention.end], "SHOULD")

    def test_candidate_sentence_keeps_context(self):
        results = extract_candidate_sentences("Intro. A recipient MUST reject this message. End.")
        self.assertEqual(len(results), 1)
        self.assertIn("A recipient MUST", results[0]["text"])

    def test_not_recommended_is_matched_as_a_single_phrase(self):
        mentions = extract_mentions("It is NOT RECOMMENDED to do this.")
        self.assertEqual([m.surface for m in mentions], ["NOT RECOMMENDED"])
        self.assertEqual(mentions[0].normalized_force, "recommendation_against")

    def test_lowercase_not_recommended_remains_unclassified(self):
        mentions = extract_mentions("It is not recommended to do this.")
        self.assertEqual([m.surface for m in mentions], ["not recommended"])
        self.assertFalse(mentions[0].is_bcp14_surface)
        self.assertEqual(mentions[0].normalized_force, "unclear")

if __name__ == "__main__": unittest.main()
