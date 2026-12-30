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

    def test_extracts_all_bcp14_terms_and_maps_their_force(self):
        terms = [
            "MUST", "MUST NOT", "REQUIRED", "SHALL", "SHALL NOT",
            "SHOULD", "SHOULD NOT", "RECOMMENDED", "NOT RECOMMENDED",
            "MAY", "OPTIONAL",
        ]
        expected_forces = [
            "obligation", "prohibition", "obligation", "obligation", "prohibition",
            "recommendation", "recommendation_against", "recommendation",
            "recommendation_against", "permission", "permission_or_option",
        ]
        mentions = extract_mentions(" | ".join(terms), include_lowercase_candidates=False)
        self.assertEqual([m.surface for m in mentions], terms)
        self.assertEqual([m.normalized_force for m in mentions], expected_forces)
        self.assertTrue(all(m.is_bcp14_surface for m in mentions))

    def test_extracts_all_bcp14_rfcxml_entities_as_complete_terms(self):
        entities = [
            "&MUST;", "&MUST-NOT;", "&REQUIRED;", "&SHALL;", "&SHALL-NOT;",
            "&SHOULD;", "&SHOULD-NOT;", "&RECOMMENDED;", "&NOT-RECOMMENDED;",
            "&MAY;", "&OPTIONAL;",
        ]
        expected_forces = [
            "obligation", "prohibition", "obligation", "obligation", "prohibition",
            "recommendation", "recommendation_against", "recommendation",
            "recommendation_against", "permission", "permission_or_option",
        ]
        mentions = extract_mentions(" ".join(entities), include_lowercase_candidates=True)
        self.assertEqual([m.surface for m in mentions], entities)
        self.assertEqual([m.normalized_force for m in mentions], expected_forces)
        self.assertTrue(all(m.case_status == "xml_entity" for m in mentions))
        self.assertTrue(all(m.is_bcp14_surface for m in mentions))

    def test_rfcxml_multiword_entity_does_not_degrade_to_single_word(self):
        mentions = extract_mentions("A client &SHOULD-NOT; generate a body.")
        self.assertEqual(len(mentions), 1)
        self.assertEqual(mentions[0].surface, "&SHOULD-NOT;")
        self.assertEqual(mentions[0].normalized_force, "recommendation_against")

    def test_lowercase_shall_and_required_are_candidates_not_bcp14_surfaces(self):
        mentions = extract_mentions("The client shall not send it; the field is required.")
        self.assertEqual([m.surface for m in mentions], ["shall not", "required"])
        self.assertTrue(all(not m.is_bcp14_surface for m in mentions))
        self.assertTrue(all(m.normalized_force == "unclear" for m in mentions))


if __name__ == "__main__":
    unittest.main()
