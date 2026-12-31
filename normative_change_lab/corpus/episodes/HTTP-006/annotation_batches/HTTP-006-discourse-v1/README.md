# HTTP-006 discourse annotation batch v1

## Status

**Prepared for independent first-pass annotation. No labels have been submitted or adjudicated.**

This batch contains 16 distinct non-empty contributions from issue #326 and PR #348. It uses the discourse-move annotation protocol v1.1 and schema at the repository-level paths referenced in the batch manifest.

## Files

- `annotator_A.csv`: blank first-pass packet for annotator A.
- `annotator_B.csv`: same 16 annotation IDs in a different order for annotator B.
- Episode-level `discourse_annotation_units_v1.jsonl`: utterance text and supplied thread context.
- Episode-level `discourse_annotation_source_map_v1.jsonl`: source record IDs, original authors and source URLs.
- Episode-level `discourse_annotation_batch_manifest_v1.json`: counts and scope notes.

## Scope

The 16 units include:
- one issue opening;
- two issue comments;
- one pull-request description;
- seven inline PR review comments;
- two non-empty PR review bodies;
- three PR comments.

Eight issue timeline events and nine empty review submissions are not separate utterance units. Timeline events may duplicate underlying source records and are excluded to avoid double counting.

## Annotation instructions

Use `annotation_id` as the stable join key. Annotators should work independently and should not inspect the other annotator's labels. Preserve exact target spans as quoted source text. Apply the v1.1 codebook and its field-specific vocabularies; in particular, `clarifies` is a reply relation, not a relation-to-change value.

Do not infer consensus from GitHub review status or PR merge. A local `accept` or `reject` decision signal is only a label for the individual contribution.

After both completed packets are available, calculate and preserve first-pass agreement before any researcher-led adjudication. Do not edit the source units or source map.

## Privacy and provenance

Speaker codes P01–P04 are pseudonyms. The original author mapping and source URLs are retained in a separate source-map file in this public repository. This is not anonymisation.
