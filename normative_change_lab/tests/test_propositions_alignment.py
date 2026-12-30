import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from normtrace.alignment import propose_adjacent_alignments, summarise_alignments
from normtrace.propositions import (
    compare_proposition_dimensions,
    make_proposition_id,
    surface_digest,
    validate_proposition_record,
    validate_proposition_records,
)


def proposition(
    proposition_id,
    version_id,
    version_order,
    surface_text,
    *,
    actor="a client",
    force="recommendation",
    action="send",
    object="request content",
    section="9.3",
    family="HTTP-REQ-01",
):
    return {
        "schema_version": "1.0.0",
        "proposition_id": proposition_id,
        "episode_id": "HTTP-TEST",
        "requirement_family_id": family,
        "document_id": "rfc-test",
        "version_id": version_id,
        "version_order": version_order,
        "document_uri": None,
        "section": section,
        "document_locator": f"{section}/p1",
        "surface_text": surface_text,
        "surface_sha256": surface_digest(surface_text),
        "modal_surface": "SHOULD NOT",
        "modal_encoding": "plain_text",
        "force": force,
        "actor": actor,
        "action": action,
        "object": object,
        "scope": None,
        "condition": "when the request has content",
        "polarity": "negative",
        "exception": None,
        "evidence_ids": ["HTTP-TEST-E01"],
        "source_record_ids": ["HTTP-TEST-S01"],
        "annotation_status": "human_reviewed",
        "extraction_method": "manual",
        "confidence": None,
    }


class TestNormativePropositionModel(unittest.TestCase):
    def test_valid_record_and_collection(self):
        row = proposition(
            "P1", "draft-1", 1,
            "A client SHOULD NOT send request content in a GET request."
        )
        validate_proposition_record(row)
        summary = validate_proposition_records([row])
        self.assertEqual(summary["proposition_count"], 1)
        self.assertEqual(summary["with_evidence_ids"], 1)
        self.assertEqual(summary["human_reviewed_or_adjudicated"], 1)

    def test_exact_surface_hash_is_checked(self):
        row = proposition("P1", "draft-1", 1, "A client SHOULD NOT send it.")
        row["surface_sha256"] = "0" * 64
        with self.assertRaisesRegex(ValueError, "does not match"):
            validate_proposition_record(row)

    def test_invalid_confidence_and_modal_encoding_are_rejected(self):
        row = proposition("P1", "draft-1", 1, "A client SHOULD NOT send it.")
        row["confidence"] = 1.1
        with self.assertRaisesRegex(ValueError, "finite number"):
            validate_proposition_record(row)
        row["confidence"] = None
        row["modal_encoding"] = "xml-ish"
        with self.assertRaisesRegex(ValueError, "modal_encoding"):
            validate_proposition_record(row)

    def test_duplicate_ids_are_rejected(self):
        first = proposition("P1", "draft-1", 1, "A client SHOULD NOT send it.")
        second = proposition("P1", "draft-2", 2, "A client SHOULD NOT send it.")
        with self.assertRaisesRegex(ValueError, "Duplicate proposition_id"):
            validate_proposition_records([first, second])

    def test_id_is_version_specific_and_deterministic(self):
        one = make_proposition_id("E1", "D1", "v1", "s1/p1", "A client MUST send it.")
        repeat = make_proposition_id("E1", "D1", "v1", "s1/p1", "A client MUST send it.")
        two = make_proposition_id("E1", "D1", "v2", "s1/p1", "A client MUST send it.")
        self.assertEqual(one, repeat)
        self.assertNotEqual(one, two)

    def test_unknown_dimensions_are_not_counted_as_changes(self):
        before = {"actor": "client", "force": "obligation", "action": "send",
                  "object": None, "scope": None, "condition": None,
                  "polarity": "positive", "exception": None}
        after = {"actor": "client", "force": "recommendation", "action": "send",
                 "object": "request content", "scope": None, "condition": None,
                 "polarity": "positive", "exception": None}
        result = compare_proposition_dimensions(before, after)
        self.assertEqual(result["changed_dimensions"], ["force"])
        self.assertIn("object", result["unassessed_dimensions"])


class TestTemporalAlignment(unittest.TestCase):
    def test_adjacent_versions_produce_unadjudicated_candidates(self):
        before = proposition(
            "P1", "draft-1", 1,
            "A client SHOULD NOT send request content in a GET request.",
            force="recommendation",
        )
        after = proposition(
            "P2", "draft-2", 2,
            "A client SHOULD NOT generate content in a GET request.",
            force="recommendation",
            action="generate",
        )
        rows = propose_adjacent_alignments([before, after], min_sequence_similarity=0.2)
        self.assertEqual(len(rows), 1)
        row = rows[0]
        self.assertEqual(row["before_proposition_id"], "P1")
        self.assertEqual(row["after_proposition_id"], "P2")
        self.assertEqual(row["alignment_status"], "machine_suggested")
        self.assertEqual(row["semantic_change_status"], "unadjudicated")
        self.assertEqual(row["direction"], "unresolved")
        self.assertIn("action", row["dimension_comparison"]["changed_dimensions"])
        self.assertEqual(summarise_alignments(rows)["semantic_change_labels_assigned"], 0)

    def test_distant_versions_are_not_compared_when_middle_version_exists(self):
        first = proposition("P1", "v1", 1, "A client MUST send a request.")
        middle = proposition("P2", "v2", 2, "A server MUST close the connection.")
        last = proposition("P3", "v3", 3, "A client MUST send the request.")
        rows = propose_adjacent_alignments(
            [first, middle, last], min_sequence_similarity=0.7
        )
        self.assertFalse(any(
            row["before_proposition_id"] == "P1"
            and row["after_proposition_id"] == "P3"
            for row in rows
        ))

    def test_multiple_candidates_are_preserved(self):
        before = proposition("P1", "v1", 1, "A client MUST send request content.")
        after_one = proposition("P2", "v2", 2, "A client MUST send request content in GET.")
        after_two = proposition("P3", "v2", 2, "A client MUST send request content in DELETE.")
        rows = propose_adjacent_alignments(
            [before, after_one, after_two], min_sequence_similarity=0.2
        )
        self.assertEqual(len(rows), 2)
        self.assertTrue(all(row["candidate_count_for_before"] == 2 for row in rows))

    def test_duplicate_version_order_is_rejected(self):
        one = proposition("P1", "v1", 1, "A client MUST send it.")
        two = proposition("P2", "v2", 1, "A client MUST send it.")
        with self.assertRaisesRegex(ValueError, "Duplicate version_order"):
            propose_adjacent_alignments([one, two])


if __name__ == "__main__":
    unittest.main()
