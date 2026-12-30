import hashlib
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from normtrace.control_sampling import (
    SAMPLING_SEED, _rank, classify_sampling_stratum, is_eligible_passage,
    parse_rfcxml_paragraphs, select_ranked_passages,
)
from normtrace.llm import validate_extraction_input


class TestControlSampling(unittest.TestCase):
    def test_parser_preserves_exact_source_and_nearest_anchor(self):
        xml = """<?xml version="1.0"?>
<!DOCTYPE rfc [
  <!ENTITY MAY "<bcp14>MAY</bcp14>">
]>
<rfc>
<section title="Example" anchor="example">
<t>
   A complete technical sentence explains the request representation
   and its associated metadata fields.
</t>
</section>
</rfc>
"""
        rows = parse_rfcxml_paragraphs(xml)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["section_anchor"], "example")
        self.assertEqual(rows[0]["line_start"], 8)
        self.assertEqual(rows[0]["line_end"], 9)
        self.assertEqual(rows[0]["source_text"],
                         "\\n   A complete technical sentence explains the request representation\\n"
                         "   and its associated metadata fields.\\n")

    def test_nested_unanchored_section_uses_nearest_anchored_parent(self):
        xml = """<!DOCTYPE rfc [<!ENTITY MAY "MAY">]>
<rfc><section title="Outer" anchor="outer"><section title="Inner">
<t>
   This technical passage describes a data structure and its fields.
</t></section></section></rfc>
"""
        self.assertEqual(parse_rfcxml_paragraphs(xml)[0]["section_anchor"], "outer")

    def test_lexical_strata_do_not_label_bcp14_entities(self):
        self.assertIsNone(classify_sampling_stratum("A recipient &MUST; reject this message."))
        self.assertEqual(classify_sampling_stratum("A client can forward this response when needed."),
                         "ambiguous_modal")
        self.assertEqual(classify_sampling_stratum("This behaviour is not permitted in that context."),
                         "implicit_normative_boundary")
        self.assertEqual(classify_sampling_stratum("The field contains a sequence of decimal digits."),
                         "descriptive_control")

    def test_passage_filters_reject_exclusions_and_fragments(self):
        unit = {"section_anchor": "safe", "source_text":
                "\\n   The field contains a complete description of its value and format.\\n"}
        self.assertTrue(is_eligible_passage(unit))
        self.assertFalse(is_eligible_passage(unit, excluded_sections=["safe"]))
        self.assertFalse(is_eligible_passage({"section_anchor":"safe",
                         "source_text":"the remainder of a list item without its beginning"}))
        self.assertFalse(is_eligible_passage({"section_anchor":"safe",
                         "source_text":"An incomplete clause with no final punctuation"}))
        self.assertFalse(is_eligible_passage({"section_anchor":"safe","source_text":"A short sentence."}))

    def test_sha_rank_is_deterministic(self):
        material = f"{SAMPLING_SEED}\\0HTTP-003\\0" \
                   "5c377a6f720fef7e485ae59282399e0770d119ea\\0field.age\\0" + "1246"
        self.assertEqual(_rank("HTTP-003", "5c377a6f720fef7e485ae59282399e0770d119ea",
                               "field.age", 1246),
                         hashlib.sha256(material.encode()).hexdigest())

    def test_sampling_and_runner_input_contract(self):
        units = [
            {"section_anchor":"d", "line_start":i, "line_end":i,
             "source_text":f"\\n   The field number {i} contains descriptive technical information.\\n"}
            for i in range(1,8)
        ]
        units += [
            {"section_anchor":"m", "line_start":20, "line_end":20,
             "source_text":"\\n   A client can forward the response under those circumstances.\\n"},
            {"section_anchor":"b", "line_start":21, "line_end":21,
             "source_text":"\\n   The procedure is not permitted in this operating context.\\n"},
        ]
        quotas = {"descriptive_control":2, "ambiguous_modal":1, "implicit_normative_boundary":1}
        first, counts = select_ranked_passages(
            units, episode="HTTP-003", commit="5c377a6f720fef7e485ae59282399e0770d119ea",
            quotas=quotas)
        second, _ = select_ranked_passages(
            units, episode="HTTP-003", commit="5c377a6f720fef7e485ae59282399e0770d119ea",
            quotas=quotas)
        self.assertEqual([x["rank_sha256"] for x in first], [x["rank_sha256"] for x in second])
        self.assertEqual(counts["descriptive_control"], 7)
        self.assertEqual(len(first), 4)
        validate_extraction_input({
            "input_id":"HTTP-003-PASSAGE-001", "episode_id":"HTTP-003",
            "document_id":"draft-ietf-httpbis-cache-latest.xml",
            "version_id":"5c377a6f720fef7e485ae59282399e0770d119ea",
            "version_order":0,
            "document_uri":"https://github.com/httpwg/http-core/blob/5c377a6f720fef7e485ae59282399e0770d119ea/draft-ietf-httpbis-cache-latest.xml",
            "document_locator":"field.age#L1246-L1249",
            "source_text":"The Age header field conveys an estimate of response age.",
            "source_record_ids":[], "evidence_ids":[]
        })


if __name__ == "__main__":
    unittest.main()
