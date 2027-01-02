import hashlib
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from normtrace.change_classification import classify_proposition_change


def proposition(proposition_id, version_id, version_order, **overrides):
    surface = overrides.pop("surface_text", "A client SHOULD send request content.")
    row = {
        "schema_version": "1.0.0",
        "proposition_id": proposition_id,
        "episode_id": "HTTP-TEST",
        "requirement_family_id": "REQ-TEST-01",
        "document_id": "rfc-test",
        "version_id": version_id,
        "version_order": version_order,
        "document_uri": None,
        "section": "9.3",
        "document_locator": f"9.3/p{version_order}",
        "surface_text": surface,
        "surface_sha256": hashlib.sha256(surface.encode("utf-8")).hexdigest(),
        "modal_surface": "SHOULD",
        "modal_encoding": "plain_text",
        "force": "recommendation",
        "actor": "a client",
        "action": "send",
        "object": "request content",
        "scope": "all requests",
        "condition": "when the client sends a request",
        "polarity": "positive",
        "exception": "no explicit exception",
        "evidence_ids": ["HTTP-TEST-E01"],
        "source_record_ids": ["HTTP-TEST-S01"],
        "annotation_status": "human_reviewed",
        "extraction_method": "manual",
        "confidence": None,
    }
    row.update(overrides)
    row["surface_sha256"] = hashlib.sha256(row["surface_text"].encode("utf-8")).hexdigest()
    return row


class TestPropositionChangeClassification(unittest.TestCase):
    def test_dimensionally_stable_paraphrase_is_not_labelled_as_change(self):
        before = proposition("P1", "draft-1", 1)
        after = proposition(
            "P2", "draft-2", 2,
            surface_text="A client is RECOMMENDED to send request content.",
        )
        result = classify_proposition_change(before, after)
        self.assertEqual(result["dimensional_status"], "dimensionally_stable")
        self.assertEqual(result["change_class"], "dimensionally_stable")
        self.assertTrue(result["surface_text_changed"])
        self.assertEqual(result["direction"], "no_change_detected")

    def test_force_shift_from_obligation_to_recommendation_is_weakening(self):
        before = proposition("P1", "draft-1", 1, force="obligation")
        after = proposition("P2", "draft-2", 2, force="recommendation")
        result = classify_proposition_change(before, after)
        self.assertEqual(result["change_class"], "force_weakening")
        self.assertEqual(result["direction"], "weakening")
        self.assertEqual(result["changed_dimensions"], ["force"])

    def test_force_shift_from_permission_to_obligation_is_strengthening(self):
        before = proposition("P1", "draft-1", 1, force="permission")
        after = proposition("P2", "draft-2", 2, force="obligation")
        result = classify_proposition_change(before, after)
        self.assertEqual(result["change_class"], "force_strengthening")
        self.assertEqual(result["direction"], "strengthening")

    def test_scope_and_condition_changes_are_not_given_guessed_direction(self):
        before = proposition("P1", "draft-1", 1)
        after = proposition(
            "P2", "draft-2", 2,
            scope="requests to origin servers",
            condition="when the request contains content",
        )
        result = classify_proposition_change(before, after)
        self.assertEqual(result["change_class"], "multi_dimension_change")
        self.assertEqual(result["direction"], "unresolved")
        self.assertEqual(result["changed_dimensions"], ["scope", "condition"])

    def test_null_dimension_is_unassessed_not_treated_as_absent(self):
        before = proposition("P1", "draft-1", 1, condition=None)
        after = proposition("P2", "draft-2", 2, condition="when a request has content")
        result = classify_proposition_change(before, after)
        self.assertEqual(result["dimensional_status"], "underdetermined")
        self.assertIn("condition", result["unassessed_dimensions"])
        self.assertNotIn("condition", result["changed_dimensions"])

    def test_unranked_or_same_level_force_change_has_unresolved_direction(self):
        before = proposition("P1", "draft-1", 1, force="obligation")
        after = proposition("P2", "draft-2", 2, force="prohibition")
        result = classify_proposition_change(before, after)
        self.assertEqual(result["change_class"], "force_change_direction_unresolved")
        self.assertEqual(result["direction"], "unresolved")

    def test_multiple_changes_do_not_receive_single_axis_direction(self):
        before = proposition("P1", "draft-1", 1, force="obligation")
        after = proposition("P2", "draft-2", 2, force="recommendation", actor="a server")
        result = classify_proposition_change(before, after)
        self.assertEqual(result["change_class"], "multi_dimension_change")
        self.assertEqual(result["direction"], "unresolved")
        self.assertEqual(result["directional_effects"][0]["effect"], "weakening")

    def test_different_episodes_are_rejected(self):
        before = proposition("P1", "draft-1", 1)
        after = proposition("P2", "draft-2", 2)
        after["episode_id"] = "HTTP-OTHER"
        with self.assertRaisesRegex(ValueError, "same episode"):
            classify_proposition_change(before, after)

    def test_cross_document_lineage_can_be_classified(self):
        before = proposition("P1", "draft-1", 1)
        after = proposition("P2", "rfc-final", 2)
        after["document_id"] = "RFC 9110"
        result = classify_proposition_change(before, after)
        self.assertEqual(result["dimensional_status"], "dimensionally_stable")
        self.assertEqual(result["before_document_id"], "rfc-test")
        self.assertEqual(result["after_document_id"], "RFC 9110")

    def test_nonforward_version_order_is_rejected(self):
        before = proposition("P1", "draft-2", 2)
        after = proposition("P2", "draft-1", 1)
        with self.assertRaisesRegex(ValueError, "later version_order"):
            classify_proposition_change(before, after)


if __name__ == "__main__":
    unittest.main()
