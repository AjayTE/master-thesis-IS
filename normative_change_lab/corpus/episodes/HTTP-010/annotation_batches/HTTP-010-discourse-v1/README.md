# HTTP-010 discourse annotation batch v1

## Status

**Prepared for independent first-pass annotation. No labels have been submitted or adjudicated.**

This is a negative control for normative-change classification. It contains an informative interoperability warning, while the WWW-Authenticate grammar and BCP 14 requirements remain unchanged.

## Files

- `annotator_A.csv`, `annotator_B.csv`: blank first-pass packets with the same 37 annotation IDs in different orders.
- Episode-level `discourse_annotation_units_v1.jsonl`: utterance text and supplied thread context.
- Episode-level `discourse_annotation_source_map_v1.jsonl`: original author identifiers, record IDs and URLs.
- Episode-level `discourse_annotation_batch_manifest_v1.json`: scope and selection counts.

The packet includes the issue opening, 35 issue comments, and the PR description. Two empty approval review submissions are retained in the normalized snapshot but not annotated as text-bearing units.

Use `annotation_id` as the stable join key. Annotators should work independently, preserve exact target spans and apply discourse annotation protocol v1.1. Do not infer a normative rule change from the PR merge or Changes-section entry alone.

Speaker identifiers are pseudonyms, not anonymisation; the original author mapping is retained in the source map in this public repository.
