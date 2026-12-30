# Versioned normative proposition seed set

This is a small, source-verified candidate extraction fixture, not the completed proposition benchmark.

It contains seven exact RFCXML proposition candidates from two HTTP Core episodes:

- HTTP-003: four version checkpoints across PR #468 target-file history, including the initial MAY-to-prose edit, an upstream merge that reintroduced MAY, and the final review edit that removed it again.
- HTTP-004: two scheme-specific 8000-octet recommendations and the later consolidated recommendation for URIs in HTTP protocol elements.

## Interpretation safeguards

All records have annotation_status=machine_candidate, null confidence, no requirement-family IDs, and evidence/source-record links. They are not human gold labels. Actor/action/object/scope decompositions are provisional.

The exact RFCXML text, entity spelling, commit SHA, document URL, locator, canonical patch source-record ID, and episode evidence IDs are retained. The HTTP-003 initial base version is the parent side of the first PR patch; its source_record_ids points to that patch record, and the deleted hunk provides the exact baseline text. This parent-side relationship is explicit in the proposition note and provenance record. The HTTP-004 PR patch inventory is explicitly selected and non-exhaustive.

The temporal aligner produces lexical candidate links only. It must not be interpreted as deciding that two propositions express the same requirement or that a change strengthens, weakens, broadens, narrows, clarifies, or reverses a rule. Those judgments require separate adjudication.

## Regeneration / validation

```bash
python normative_change_lab/scripts/align_propositions.py \
  --propositions normative_change_lab/corpus/propositions/normative_propositions.jsonl \
  --output /tmp/normtrace-alignments.jsonl \
  --min-similarity 0.15
```

## Shared extraction input fixture

`versioned_extraction_inputs_v1.jsonl` is the common model-facing input dataset for the rule-based and LLM extraction conditions. It contains the same seven exact source passages, with version metadata, text hashes, source-record IDs, evidence IDs, and explicit commit-tree versus parent-side patch lineage. It omits seed proposition IDs and all seed semantic dimensions.

The separate `versioned_extraction_inputs_v1_manifest.json` retains researcher-side lineage to the machine-candidate seed records. Do not send that lineage map to an extraction model. The JSON Schema is in `schemas/versioned_extraction_input.schema.json`.

Rebuild or check the fixture from the repository root:

```bash
python normative_change_lab/scripts/build_versioned_extraction_inputs.py --check
```

This seven-row set is a development fixture only: it is positive-enriched, has no negative controls, and is not an evaluation benchmark.
