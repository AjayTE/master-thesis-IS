# HTTP-007 discourse annotation adjudication package

## Status

**Researcher review pending. This package is not a finalized gold dataset.**

This folder contains the preserved first-pass submissions from two annotators, a reproducible first-pass agreement summary, research-assistant adjudication candidates, and a consolidated review worksheet. The research-assistant candidates are proposals only. They are not an independent third annotation, consensus labels, or final adjudications.

## Files

- `annotator_A_submission_raw.csv`, `annotator_B_submission_raw.md`: submitted source files as received.
- `annotator_A_submission_parsed_v1.jsonl`, `annotator_B_submission_parsed_v1.jsonl`: parsed records, joined by `annotation_id`; retained separately from the raw submissions.
- `first_pass_agreement_v1_1.json`: first-pass inter-annotator agreement only.
- `provisional_research_assistant_adjudication_v1.jsonl` and `.csv`: 41 proposed decisions, each marked `research_assistant_candidate_pending_researcher_approval`.
- `researcher_adjudication_review_v1.csv`: consolidated worksheet containing the original source unit, both annotators' submitted fields, the provisional candidate, and blank researcher decision fields.
- `adjudication_integrity_audit_v1.json`: structural audit and source file identifiers for this package.

## Recommended review procedure

1. Open `researcher_adjudication_review_v1.csv` in a spreadsheet application. Work by `annotation_id`; do not rely on row order.
2. Read the utterance and its supplied context, then compare both original submissions with the provisional candidate.
3. In `researcher_action`, enter one of: `accept_candidate`, `edit_candidate`, or `defer`.
4. For `accept_candidate`, leave the `researcher_final_*` columns blank; a later materialization step can copy the candidate fields while preserving the explicit acceptance action.
5. For `edit_candidate`, fill all final label fields, using an empty value only where the schema permits an absent secondary move or target span, and explain the change in `researcher_rationale`.
6. For `defer`, leave final label fields blank and explain what additional context or decision is needed in `researcher_notes`.
7. Do not edit either original submission or the parsed source snapshots. A finalized human-adjudicated dataset should be created as a separate versioned artifact only after the researcher has reviewed every row and resolved or explicitly deferred each one.

## Interpretation and limitations

The 41 units are a census of captured text-bearing contributions in one selected HTTP-007 case, not a random sample of all IETF discussion. The results are therefore case-specific and descriptive. The provisional candidate file must not be used to calculate inter-annotator agreement or be reported as gold data.

The first-pass submissions contain six `clarifies` values in `relation_to_change` across five units. That value is invalid for that field under protocol v1.1; the original values are preserved for transparent reporting. The provisional candidate file uses the v1.1 relation-to-change vocabulary.

The target-span proposal for DM-003 preserves the literal emphasis markers from the source utterance. Target spans should remain exact quotations; do not silently normalize markup, punctuation, or whitespace.
