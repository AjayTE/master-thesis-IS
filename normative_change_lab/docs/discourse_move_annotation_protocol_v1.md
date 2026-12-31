# Discourse-move annotation protocol — HTTP-007 v1

## Purpose and unit

This batch annotates the deliberative record for the HTTP-007 cache status-code-understanding change. The unit is one non-empty, source-authored message or review text record from GitHub issue #120 or pull request #241. The full batch is a census of 41 text-bearing records in the normalized source snapshot: 1 issue opening, 16 issue comments, 1 pull-request description, 11 PR conversation comments, 10 inline review comments, and 2 review-body records.

Each unit includes the exact utterance text, a stable pseudonymous speaker code, a timestamp, and a compact surrounding context. Source identifiers and original account names are omitted from the annotator CSVs. The separate source map preserves traceability.

## Research question for annotators

What conversational or argumentative work does this contribution perform in the evolution of the requirement about when a cache must understand a response status code before storing the response?

Do not decide whether the entire technical change is good policy. Annotate what the contribution itself says, in its provided context.

## Required fields

### 1. Primary discourse move

Choose one main label:

- `problem_statement`: identifies a problem, ambiguity, inconsistency, or question needing resolution.
- `proposal`: advances a substantive change, alternative wording, or a proposed technical rule.
- `rationale`: gives reasons, evidence, compatibility considerations, deployment considerations, or consequences for a position.
- `question`: asks for explanation or clarification without itself advancing a clear position.
- `objection`: challenges a proposal, interpretation, wording, or consequence.
- `clarification`: explains intended meaning or corrects a misunderstanding.
- `response`: directly answers or reacts to an earlier contribution without a more specific dominant move.
- `editorial_suggestion`: proposes a wording, structure, organization, or readability change without changing the technical policy as its main point.
- `acceptance`: explicitly endorses or accepts a proposal/revision.
- `rejection_or_withdrawal`: explicitly rejects or withdraws a prior proposal.
- `procedural_update`: reports status, meeting outcome, merge timing, or workflow progress.
- `meta_discussion`: discusses process/policy for recording normative changes or how the working group should deliberate.
- `other`: none of the above fits.

Use `secondary_move` only when a second function is clearly present. Do not force multiple labels.

### 2. Normative stance toward the focal change

- `supports`: endorses the substantive change or its central rule.
- `opposes`: argues against the substantive change.
- `qualifies_or_modifies`: accepts part but proposes limits, conditions, or a different formulation.
- `mixed`: both supports and opposes material aspects.
- `neutral_or_descriptive`: reports facts or asks questions without a discernible stance.
- `not_applicable`: contribution is about editorial/process detail rather than the substantive change.
- `unclear`: context is insufficient or stance cannot be resolved.

### 3. Relation to the change

Choose the closest functional relation:

- `introduces`, `supports`, `contests`, `narrows`, `broadens`, `explains`, `revises_wording`, `records_status`, `unrelated`, `unclear`.

### 4. Decision signal

- `accept`: explicit acceptance of a proposal or revision.
- `reject`: explicit rejection or withdrawal.
- `defer_or_open`: indicates the issue remains open, needs further discussion, or has not reached a conclusion.
- `no_signal`: no decision signal in this utterance.
- `unclear`: cannot determine.

A GitHub review status such as APPROVED or CHANGES_REQUESTED is not automatically a technical decision. Annotate the review text and the message context. Do not infer consensus from issue closure or PR merge.

### 5. Relation to prior contribution

Use `responds_to`, `supports`, `contests`, `clarifies`, `implements`, `changes_subject`, `no_clear_relation`, or `unclear`. Where the context does not show a direct relation, do not invent one.

### 6. Target normative span

When the utterance contains an explicit proposed or discussed normative rule, copy the smallest exact quotation from the utterance that expresses it. Leave blank for purely editorial or procedural messages. Do not quote the contextual text as if it were the annotator's utterance.

## Confidence and rationale

Use high/medium/low confidence. Give one short rationale grounded in the text. If a reply such as "yes" is uninterpretable without context, use the context but record uncertainty rather than guessing.

## Important boundaries

- The source snapshot is normalized and may not preserve every raw API field; it is not represented as a byte-for-byte raw archive.
- Timeline-event duplicates and blank review-state events are excluded. The included text-bearing comments and review bodies remain the annotation units.
- The batch covers one well-evidenced positive case, deliberately selected for rich disagreement and revision history. It is not representative of the HTTP working group's discussions.
- The annotator CSVs contain no system predictions, gold labels, sampling strata, source IDs, or original usernames. The public repository also contains a separate source map for reproducibility; because the underlying discussion is public, this is pseudonymization, not guaranteed anonymity.
- Independent annotations must be preserved unchanged. Any adjudication belongs in a separate file and must retain both first-pass values.

## Expected submission

Return the CSV with the annotation columns completed for every `annotation_id`. Keep IDs unchanged. Do not modify the source utterance or context columns.
