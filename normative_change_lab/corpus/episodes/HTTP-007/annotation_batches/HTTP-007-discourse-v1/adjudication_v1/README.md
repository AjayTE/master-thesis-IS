# HTTP-007 discourse annotation adjudication package

## Status

**Researcher adjudication complete.** The 41-unit review has been completed and a separate adjudicated dataset has been materialized.

## Files

- `annotator_A_submission_raw.csv`, `annotator_B_submission_raw.md`: submitted source files as received.
- `annotator_A_submission_parsed_v1.jsonl`, `annotator_B_submission_parsed_v1.jsonl`: parsed first-pass records, joined by `annotation_id`; retained separately from the raw submissions.
- `first_pass_agreement_v1_1.json`: first-pass inter-annotator agreement only. These figures are unchanged by adjudication.
- `provisional_research_assistant_adjudication_v1.jsonl` and `.csv`: original provisional recommendations, retained for auditability.
- `researcher_adjudication_review_v1.csv`: consolidated 41-row worksheet containing both original annotations, provisional candidates, and the final researcher decisions with rationales.
- `adjudicated_discourse_annotations_v1.jsonl`: final 41-row researcher-adjudicated label dataset, conforming to the discourse annotation schema.
- `adjudication_integrity_audit_v1.json`: structural and schema-vocabulary audit, provenance references, and adjudication counts.

## Adjudication outcome

All 41 source units were reviewed and resolved: 38 provisional candidates were accepted, 3 were edited, and 0 were deferred. There are no unresolved rows.

The method is **researcher-led, AI-assisted adjudication**. The researcher reviewed each utterance, its supplied context, both first-pass annotations, and the provisional recommendation, then accepted or edited the final interpretation in the review process. This was not an independent third annotation, and it should not be described as a third annotator or as independent consensus.

The original A/B submissions and first-pass agreement calculations are preserved unchanged. The adjudicated labels are a separate researcher-approved reference dataset. The agreement statistics therefore describe only the independent first-pass A/B submissions, not adjudication.

## Schema and data handling

Final labels use the v1.1 discourse annotation vocabulary. In particular, `clarifies` is a valid `reply_relation` but not a `relation_to_change` value. The original annotator submissions contain six invalid `clarifies` values in that field across five units; these source values are preserved in the parsed submissions and first-pass audit. In the adjudicated dataset, DM-036 is coded `unclear` for `relation_to_change`: it asks a scope question but does not itself assert that the requirement should be broadened or narrowed.

Exact target spans are preserved as quoted source text where selected; absent spans are represented as null. The final dataset does not silently rewrite the first-pass annotations.

## Interpretation and limitations

The 41 units are a census of captured text-bearing contributions in one selected HTTP-007 case, not a random sample of all IETF discussion. Results are therefore case-specific and descriptive. The researcher-adjudicated dataset provides reviewed labels for this case; it is not evidence that the protocol generalises across other standards communities or episodes. Further held-out case annotation and evaluation remain necessary.

The annotation packets used speaker pseudonyms. Because the repository is public and the source mapping is retained in the project, these pseudonyms should not be described as anonymisation.
