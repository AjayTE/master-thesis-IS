# HTTP-EPISODE-001 — Annotation codebook v2 (atomic discourse units)

## Purpose and unit of annotation

This codebook is for a **pilot human-annotation exercise**. It is designed to connect individual discussion acts to specific normative propositions and, only where supported, to document changes.

The unit is an **atomic discourse act**: the smallest span that expresses one relevant move about a proposition, rationale, use case, objection, alternative, clarification, or process/decision claim.

- One row represents one atomic act, not necessarily one entire GitHub comment.
- The template begins with one placeholder row per source record (`D001-U01`, etc.).
- If a source contains multiple relevant acts, duplicate its row and use sequential IDs (`D001-U02`, `D001-U03`).
- Keep the source metadata and full `source_text` unchanged in duplicated rows.
- Put the exact excerpt for that unit in `source_span_text`.
- Do not force an annotation when a record contains no interpretable act relevant to the research question. Use `discourse_function=other`, `proposition_relation=none`, and explain the exclusion/uncertainty in `annotator_notes`, or mark it `excluded` after review.

The 56 starter rows are **annotation slots**, not 56 confirmed atomic acts. The calibration sample is a purposive 12-record subset chosen to expose different annotation challenges. It is not a statistically representative sample.

## Fields and allowed values

### Source identity fields

- `unit_id`: unique annotation-unit ID, e.g. `D001-U01`. When splitting a source, increment the suffix.
- `source_record_key`: stable key from the review packet (`D001`–`D056`).
- `source_record_type`, `source_scope`, `github_record_id`, `created_at_utc`, `author`, `title`, `source_url`, `source_text`: copied source metadata/content. Treat these as immutable provenance fields.

### Annotation fields

- `source_span_text`: exact verbatim span from `source_text` that expresses the atomic act. Preserve modal wording and negation.
- `discourse_function`:
  - `proposal`
  - `objection`
  - `support`
  - `clarification`
  - `technical_rationale`
  - `evidence_or_experience`
  - `decision_or_summary`
  - `procedural`
  - `other`
- `stance`: stance **toward the proposition represented in this row**, not the author's overall position:
  - `supports`
  - `opposes`
  - `conditional_or_mixed`
  - `descriptive_no_position`
  - `unclear`
- `target_method`:
  - `GET`
  - `DELETE`
  - `OTHER`
  - `MULTIPLE`
  - `NONE`
  - `UNCLEAR`
- `proposition_relation`: what this act does to the proposition:
  - `introduces`
  - `supports`
  - `challenges`
  - `qualifies`
  - `revises`
  - `withdraws`
  - `reports_state_of`
  - `proposes_alternative_to`
  - `none`
  - `unclear`
- `proposition_text`: concise, neutral paraphrase of the specific proposition. Keep GET and DELETE propositions separate unless the source explicitly combines them. Do not silently strengthen or weaken modality.
- `normative_actor`: actor explicitly governed by the proposition, e.g. `client`, `sender`, `implementation`, `recipient`. Leave blank if not stated or not applicable.
- `normative_action`: action explicitly required, recommended, permitted, discouraged or prohibited. Leave blank if not applicable.
- `normative_object`: object of the action, e.g. `request body`, `payload`, `DELETE request`. Leave blank if not applicable.
- `modal_term`: exact formal normative modal if the source uses one: `MUST`, `MUST NOT`, `SHOULD`, `SHOULD NOT`, `MAY`; otherwise use `NONE` where no formal modal is present, or `UNCLEAR` if the wording is ambiguous. Do not treat casual uses of “should” or “must” as normative automatically.
- `rationale_types`: semicolon-separated values chosen from:
  - `interoperability`
  - `security`
  - `semantics`
  - `implementation_experience`
  - `use_case`
  - `consistency`
  - `editorial_clarity`
  - `process`
  - `cacheability_performance`
  - `other`
  Leave blank if no rationale is expressed.
- `linked_commit_sha`: exact commit SHA only if the relationship is directly stated or independently verified from the PR/diff history. Do not link based on date proximity alone.
- `linked_document_change`: `introduced`, `removed`, `modified`, `no_change`, `unclear`, `not_applicable`. Use only when the document relationship is supported by source evidence; otherwise leave blank.
- `confidence`: `high`, `medium`, `low`. This records annotator confidence in the coding decision, not the truth of the participant's claim.
- `annotator_notes`: explain ambiguity, multi-part logic, alternative interpretations, or why a row is non-applicable.
- `adjudication_status`: leave blank during first-pass single annotation. Later use `unreviewed`, `agreed`, `adjudicated`, or `excluded`.
- `calibration_sample`: `Yes` or `No`; prefilled for the selected calibration records.

## General annotation rules

1. Annotate what the source says, not what the participant must have meant.
2. Split a comment into multiple rows when it contains distinct propositions or discourse acts. Do not split merely because it contains multiple sentences supporting the same act.
3. A proposal, objection, editor action, PR merge, participant report of a meeting, and formal working-group consensus are different things.
4. A reported “room sense” is a participant's report unless corroborated by meeting minutes or another authoritative record. Do not code it as formal consensus by default.
5. Keep GET and DELETE propositions separate unless the source explicitly discusses both as one proposition.
6. A change from explanatory prose to `SHOULD NOT` is substantively different from moving or rephrasing a paragraph.
7. Do not infer a normative proposition from a general concern. If a proposition is absent, leave its fields blank or use `none` as specified.
8. Preserve exact wording in `source_span_text`; put normalized interpretation in `proposition_text`.
9. A source may support one proposition while challenging another. Split into separate rows and state the target proposition in each.
10. A merged PR or closed issue is not, by itself, evidence of consensus or acceptance of every argument.
11. If evidence does not support a field, leave it blank. Use `UNCLEAR` only when the field applies but the source is ambiguous.
12. Keep raw source records immutable. Make all annotations in this derived template.

## Calibration exercise

Start with the 12 rows marked `calibration_sample=Yes`. They were selected to cover:

- multi-proposition issue descriptions;
- explicit separation of GET and DELETE;
- reports of meeting outcomes;
- objections to normative changes;
- concrete proposed normative wording;
- competing semantics, use-case and interoperability arguments;
- security reasoning; and
- participant-reported process outcomes.

Annotate these records before expanding to all 56. Record uncertainties and disagreements; revise this codebook only after documenting why a rule needs changing. If a second annotator is available, have them independently annotate the same calibration subset before adjudication.

## Important scope limitation

This pilot codebook does not define a universal theory of standards consensus or normative interpretation. It operationalizes labels for this corpus and research question. Any later expansion to other standards communities may require revised labels and a new calibration exercise.
