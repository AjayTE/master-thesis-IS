import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from normtrace.llm_change_classification import (
    OUTPUT_SCHEMA,
    build_inference_packet,
    build_user_prompt,
    validate_prediction,
)


def proposition(pid, version, order, text):
    return {
        "proposition_id": pid,
        "episode_id": "HTTP-TEST",
        "requirement_family_id": "FAMILY-DO-NOT-EXPOSE",
        "document_id": "rfc-test",
        "version_id": version,
        "version_order": order,
        "version_date": "2020-01-01",
        "section": "section.test",
        "surface_text": text,
    }


class TestLLMChangeClassification(unittest.TestCase):
    def test_packet_omits_reference_labels_and_adjudication_metadata(self):
        before = proposition("P-BEFORE", "v1", 1, "A cache MUST store the response.")
        after = proposition("P-AFTER", "v2", 2, "A cache MUST NOT store the response.")
        discussion = [{
            "evidence_id": "E01",
            "source_type": "github_issue_discussion",
            "date": "2020-01-01",
            "text": "Participants debate the condition.",
            "supports_claim_ids": ["GOLD-CLAIM"],
            "notes": "Researcher label: narrowing",
        }]
        info = build_inference_packet(before, after, discussion, {})
        prompt = build_user_prompt(info["packet"])
        for forbidden in (
            "P-BEFORE", "P-AFTER", "FAMILY-DO-NOT-EXPOSE",
            "GOLD-CLAIM", "Researcher label", "scope_note",
            "decision_id", "reference_relation_label",
        ):
            self.assertNotIn(forbidden, prompt)
        self.assertIn("D1", prompt)
        self.assertIn("Participants debate the condition.", prompt)
        self.assertEqual(
            info["discussion_ref_manifest"]["D1"]["source_type"],
            "github_issue_discussion",
        )

    def test_discussion_packet_excludes_support_and_contradiction_links(self):
        before = proposition("P1", "v1", 1, "A cache MUST store it.")
        after = proposition("P2", "v2", 2, "A cache MUST store it.")
        discussion = [{
            "source_type": "github_issue_discussion",
            "date": "2020-01-01",
            "text": "The participants disagree.",
        }]
        info = build_inference_packet(before, after, discussion, {})
        self.assertEqual(
            set(info["packet"]["discussion_context"][0]),
            {"ref", "source_type", "date", "text"},
        )

    def test_prediction_with_allowed_refs_passes(self):
        prediction = {
            "normative_effect": "requirement_changed",
            "relationship": "narrowing",
            "change_class": "scope_narrowed",
            "direction": "narrowing",
            "changed_dimensions": ["scope", "condition"],
            "explanation": "The condition is restricted to the stated case.",
            "source_refs": ["BEFORE_TEXT", "AFTER_TEXT", "D1"],
            "uncertainties": [],
            "confidence": 0.81,
        }
        validated = validate_prediction(
            prediction, {"BEFORE_TEXT", "AFTER_TEXT", "D1"}
        )
        self.assertEqual(validated["change_class"], "scope_narrowed")

    def test_unprovided_evidence_refs_are_rejected(self):
        prediction = {
            "normative_effect": "requirement_changed",
            "relationship": "narrowing",
            "change_class": "scope_narrowed",
            "direction": "narrowing",
            "changed_dimensions": ["scope"],
            "explanation": "The operative condition is narrower.",
            "source_refs": ["GOLD-RELATION-001"],
            "uncertainties": [],
            "confidence": 0.8,
        }
        with self.assertRaisesRegex(ValueError, "only supplied source references"):
            validate_prediction(prediction, {"BEFORE_TEXT", "AFTER_TEXT"})

    def test_invalid_dimension_and_confidence_are_rejected(self):
        prediction = {
            "normative_effect": "requirement_changed",
            "relationship": "narrowing",
            "change_class": "scope_narrowed",
            "direction": "narrowing",
            "changed_dimensions": ["gold_relation_label"],
            "explanation": "A reason.",
            "source_refs": ["AFTER_TEXT"],
            "uncertainties": [],
            "confidence": 0.8,
        }
        with self.assertRaisesRegex(ValueError, "invalid dimension"):
            validate_prediction(prediction, {"AFTER_TEXT"})
        prediction["changed_dimensions"] = ["scope"]
        prediction["confidence"] = 1.5
        with self.assertRaisesRegex(ValueError, "confidence"):
            validate_prediction(prediction, {"AFTER_TEXT"})

    def test_schema_is_closed_and_fully_required(self):
        self.assertFalse(OUTPUT_SCHEMA["additionalProperties"])
        self.assertEqual(
            set(OUTPUT_SCHEMA["required"]), set(OUTPUT_SCHEMA["properties"])
        )


if __name__ == "__main__":
    unittest.main()
