# Instructions — HTTP Core candidate screening batch 01

## Purpose

Screen 60 candidate pull-request episodes for **deeper primary-source collection**. The goal is to identify a defensible, varied research corpus, not to label every changed line as a normative change or to hit a numerical quota.

This is a preliminary selection task. An episode is not finally included until its initiating discussion, substantive debate, before/after document text, intermediate lineage and evidence quality are checked.

## What is supplied

- candidate_packet.md: candidate metadata, PR links, unverified issue references and bounded added/removed changed-line excerpts.
- screening_template.csv: one row per candidate with immutable candidate metadata and blank screening fields.
- screening_codebook.md: definitions and decision rules.
- manifest.json: sample count and source hashes. The per-candidate automated ranking/stratum is intentionally not exposed in the packet.

## How to annotate

1. Save a separate copy of screening_template.csv for each annotator.
2. Fill annotator_id and set annotation_mode to independent_human.
3. Review the whole candidate packet, not only the changed-line excerpts.
4. Open the PR and candidate issue links. Verify whether the issue is genuinely related to the PR and whether the PR discussion records relevant proposal/objection/decision history.
5. Where possible, inspect the before/after specification text and intermediate commit history. Do not treat the net first-parent diff as the full development history.
6. Assign one screening_decision and one candidate_class using the codebook.
7. Record source gaps explicitly. If a candidate appears promising but the discussion or version history is not yet available, use NEEDS_PRIMARY_SOURCE_REVIEW rather than excluding it.
8. Do not infer formal Working Group consensus from PR merge, issue closure, a single comment or a participant's report of room sentiment.
9. Keep your original CSV unchanged after you finish; return it as a separate submission.

## Important limits

- BCP 14 terms and automated triage features are retrieval signals, not labels of normative meaning.
- A candidate without an uppercase keyword change may still alter actor, action, scope, condition, exception, applicability or interpretation.
- A keyword change can be editorial or may not alter semantic force.
- Issue references extracted from commit metadata are unverified until the issue/PR relationship is checked.
- The excerpts may omit context; inspect complete source records and spec versions before final inclusion.
- These 60 candidates were selected through a stratified screening design from 433 discovered PR candidates. They are **not a statistically representative sample** of all HTTP Core PRs.

## Independent annotation

If two annotators participate, annotate the same 60 candidates independently and do not compare labels until both submissions are frozen. Preserve both originals. We will compare screening decisions and candidate classes, discuss disagreements and record adjudication separately.

If you and the other annotator screen together, record annotation_mode=collaborative_human; that output is useful for curation but is not independent agreement evidence.

## What to return

Return the completed CSV, annotator ID and any short note about source links or records that could not be opened. Do not change the supplied codebook during the first pass; suggest changes separately.
