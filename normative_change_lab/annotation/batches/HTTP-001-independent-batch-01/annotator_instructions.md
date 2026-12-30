# Annotator instructions — HTTP-001 independent batch 01

## Purpose

This batch is designed to create an independently produced human reference set for research on reconstructing normative-requirement evolution from technical standards-development discussions.

You are annotating what the historical source records say. You are **not** deciding whether a participant is technically correct, whether their proposed change is good policy, or whether the working group reached consensus.

## Files

- \`annotation_packet.md\`: all 44 full source records with identifiers, dates, authors and links.
- \`annotation_template.csv\`: one starter row per source record, with immutable source metadata and exact source text prefilled.
- \`codebook_v2_2.md\`: binding definitions for annotation fields and unitisation.
- \`adjudication_log_template.csv\`: leave untouched during first-pass annotation; used later to compare and adjudicate submissions.

## Before you begin

1. Save your own copy of \`annotation_template.csv\` using a unique filename, for example \`annotations_annotator_A.csv\` or \`annotations_annotator_B.csv\`.
2. Fill \`annotator_id\` with a stable pseudonym or identifier.
3. Set \`annotation_mode\` to \`independent_human\`.
4. Do not edit the prefilled source metadata columns: \`source_record_key\`, \`source_record_type\`, \`source_scope\`, \`github_record_id\`, \`created_at_utc\`, \`author\`, \`title\`, \`source_url\`, and \`source_text\`.

## How to annotate

Read the entire source record before deciding where to segment it. A record can contain zero, one, or multiple atomic discourse units.

- Keep the starter row for the first unit, using its prefilled \`unit_id\` such as \`D004-U01\`.
- For each additional unit in the same source record, duplicate the row and assign the next unit ID, e.g. \`D004-U02\`, \`D004-U03\`.
- Put the exact continuous source span in \`source_span_text\`. Do not silently correct spelling, capitalization, punctuation or modality.
- Use \`attributed_to\` only when the author is reporting or quoting someone else's position. Keep the GitHub author unchanged.
- Complete discourse function, stance, stance target, target method and proposition relation separately. They answer different questions.
- Write a concise neutral \`proposition_text\`; do not make a participant's allegation sound like an independently established fact.
- Fill normative actor/action/object/modality only when the unit actually proposes, describes, supports or challenges a normative proposition. Do not fill these fields for every technical argument.
- Preserve exact modal wording in \`modal_surface_form\`. Use the modal rules in the codebook for uppercase BCP 14 forms versus lowercase or mixed-case wording.
- Use semicolon-separated values for multiple \`rationale_types\`.
- Only fill \`linked_commit_sha\` or \`linked_document_change\` when the source explicitly identifies the relationship or you independently verify it. Do not infer causation from proximity in time.
- Use \`confidence\` to express confidence in your annotation, not confidence that the speaker's technical claim is true.
- Record meaningful ambiguity or segmentation decisions in \`annotator_notes\`.

### When there is no annotatable unit

Some records are procedural, minimal, or merely link an issue and a pull request. Do not invent a discourse unit. Keep the starter row, leave annotation fields blank, and put \`NO_ANNOTATABLE_UNIT\` in \`annotator_notes\`.

### Critical distinctions

- A proposal can have a supportive, opposing or qualified stance; discourse function and stance are not synonyms.
- A participant's claim about interoperability or security is an attributed claim, not automatically verified empirical evidence.
- A report that a meeting had a particular "room sense" is not automatically formal consensus.
- PR merge and issue closure are process events, not consensus labels.
- \`SHOULD not\` is not identical to canonical uppercase \`SHOULD NOT\`. Preserve the exact surface form and follow the codebook.
- A procedural objection to putting a change in one PR is not necessarily opposition to the underlying technical proposal.

## Independent annotation protocol

When two people annotate:

1. Each person uses a separate copy of the blank template.
2. Neither person sees the other's completed annotations until both files are frozen and returned.
3. Do not jointly resolve difficult rows during the independent pass.
4. Return both original CSV files unchanged after completion.
5. We will align units, report unitisation agreement separately from field-level agreement, inspect disagreements, and maintain a separate adjudication log.

If you and the other annotator decide to work together on the same labels, that is still useful as a collaborative/adjudicated dataset, but it is **not** an independent two-annotator reliability sample. Record \`annotation_mode=collaborative_human\` in that case.

## CSV handling

Use a spreadsheet application or a text editor that preserves UTF-8 CSV quoting and embedded newlines. Do not export to a format that strips columns or truncates long source text. Keep the original template and make a separate working copy.

## What to return

Return:
- your completed CSV;
- the annotator ID used;
- any short note about software problems or fields you could not interpret.

Do not edit the codebook during annotation. Suggestions for codebook changes belong in a separate note so that both annotators apply the same frozen version.
