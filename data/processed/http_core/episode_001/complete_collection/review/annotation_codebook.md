# HTTP-EPISODE-001 — Annotation codebook (pilot)

Use this codebook for a first-pass human annotation. Do not infer consensus from a merged pull request or issue closure. Leave a field blank when the source does not support a judgment; use `unclear` only when the field is applicable but ambiguous.

## Annotation fields

- `discourse_function`: `proposal`, `objection`, `support`, `clarification`, `technical_rationale`, `evidence_or_experience`, `decision_or_summary`, `procedural`, `other`.
- `position_or_stance`: `supports`, `opposes`, `conditional_or_mixed`, `descriptive_no_position`, `unclear`.
- `target_method`: `GET`, `DELETE`, `OTHER`, `MULTIPLE`, `NONE`, `UNCLEAR`.
- `normative_proposition`: concise statement of the requirement or recommendation being discussed. Quote the exact proposed wording in `evidence_quote` when available. Do not turn a general concern into a requirement.
- `modal_term`: exact normative modal if present, such as `MUST`, `MUST NOT`, `SHOULD`, `SHOULD NOT`, `MAY`; otherwise `NONE` or leave blank if not applicable. Distinguish normative use from casual use.
- `rationale_type`: one or more of `interoperability`, `security`, `semantics`, `implementation_experience`, `use_case`, `consistency`, `editorial_clarity`, `process`, `other`.
- `linked_commit_sha`: enter a commit only where the record directly references it or the relationship is independently supported by a source. Do not infer a link solely from nearby dates.
- `evidence_quote`: short verbatim excerpt that supports the annotation.
- `adjudication_status`: leave blank for initial annotation; later use `unreviewed`, `agreed`, or `adjudicated`.

## General rules

1. Annotate what the record says, not what you think the participant must have meant.
2. A proposal, an objection, an editor's action, a PR merge and working-group consensus are different event types.
3. Keep GET and DELETE propositions separate unless the source explicitly discusses both.
4. A change from explanatory prose to `SHOULD NOT` is substantively different from moving or rephrasing a paragraph.
5. Record uncertainty rather than resolving disagreements yourself.
6. Retain the source URL for every annotation.

This is a pilot codebook. Revise it after independently annotating a small sample and recording disagreements.
