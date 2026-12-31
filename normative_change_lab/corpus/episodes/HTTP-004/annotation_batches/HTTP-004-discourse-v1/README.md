# HTTP-004 discourse annotation batch v1

## Status

**Prepared for independent first-pass annotation. No labels have been submitted or adjudicated.**

This batch contains 20 distinct, non-empty contributions from issue #169 and PR #243. It uses discourse-move annotation protocol v1.1 and the repository-level discourse annotation schema.

## Files

- `annotator_A.csv`: blank first-pass packet.
- `annotator_B.csv`: same 20 annotation IDs in a different order.
- Episode-level `discourse_annotation_units_v1.jsonl`: utterance text and supplied thread context.
- Episode-level `discourse_annotation_source_map_v1.jsonl`: original author identifiers, source record IDs and URLs.
- Episode-level `discourse_annotation_batch_manifest_v1.json`: counts and scope.

## Scope

The 20 units include one issue opening, 12 issue comments, one PR description, three non-empty PR review bodies and three PR comments. Timeline events, commit metadata and empty review submissions are not treated as utterances.

The batch is designed to capture proposal evolution, disagreement over whether the recommendation is merely editorial or normative, scope generalisation, and document-placement discussion. Do not infer consensus from GitHub review status or PR merge.

## Annotation instructions

Use `annotation_id` as the stable join key. Annotators should work independently and should not inspect the other annotator's labels. Preserve exact target spans. Apply the v1.1 codebook and its field-specific vocabularies; `clarifies` is valid only for `reply_relation`, not `relation_to_change`.

After both packets are completed, compute and preserve first-pass agreement before researcher-led adjudication. Keep original submissions unchanged.

## Privacy and provenance

Speaker codes are pseudonyms, not anonymisation. Original author mapping and source URLs are kept in a separate source-map file in this public repository.
