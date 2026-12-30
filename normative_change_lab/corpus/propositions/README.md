# Versioned normative proposition seed set

This is a small, source-verified candidate extraction fixture, not the completed proposition benchmark.

It contains seven exact RFCXML proposition candidates from two HTTP Core episodes:

- HTTP-003: four version checkpoints across PR #468 target-file history, including the initial MAY-to-prose edit, an upstream merge that reintroduced MAY, and the final review edit that removed it again.
- HTTP-004: two scheme-specific 8000-octet recommendations and the later consolidated recommendation for URIs in HTTP protocol elements.

## Interpretation safeguards

All records have annotation_status=machine_candidate, extraction_method=heuristic, null confidence, no evidence IDs, and no requirement-family IDs. They are not human gold labels. Actor/action/object/scope decompositions are provisional.

The exact RFCXML text, entity spelling, commit SHA, document URL, locator, and source-record reference are retained. The HTTP-003 initial base version is represented by its exact parent commit URL; it is not itself one of the selected PR patch source records, so its source_record_ids list is empty. The HTTP-004 PR patch inventory is explicitly selected and non-exhaustive.

The temporal aligner produces lexical candidate links only. It must not be interpreted as deciding that two propositions express the same requirement or that a change strengthens, weakens, broadens, narrows, clarifies, or reverses a rule. Those judgments require separate adjudication.

## Regeneration / validation

```bash
python normative_change_lab/scripts/align_propositions.py \
  --propositions normative_change_lab/corpus/propositions/normative_propositions.jsonl \
  --output /tmp/normtrace-alignments.jsonl \
  --min-similarity 0.15
```
