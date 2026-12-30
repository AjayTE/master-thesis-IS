# Phase 2 operating protocol: batch reconstruction

## Purpose

Convert the inherited candidate census into a defensible, multi-episode corpus without returning every case to the researcher for a separate approval cycle.

## Batch unit

Work in groups of approximately 10–15 candidate streams. Within a batch, the assistant completes issue/PR/draft/RFC collection, source chronology, before/after propositions, candidate labels, contradiction links, and a screening disposition before delivering the batch.

## Decision rights

- Routine data cleaning, candidate deduplication, source classification, and initial screening are handled by the research workflow.
- Ambiguity is recorded with alternatives and confidence; it is not automatically escalated to the user.
- Human annotation is reserved for a consolidated frozen packet, not live one-record-at-a-time discussion.
- The user and second annotator should receive identical source excerpts and codebook versions, with independently assigned annotation IDs and no shared labels.

## Evidence record minimum

Each evidence item records source type, URL/identifier, publication date, source author, attributed speaker (if different), date, excerpt or conservative paraphrase, evidence status, claim links, and limitations. Raw source snapshots should be preserved separately from normalized excerpts wherever licensing and project storage permit.

## Episode promotion

A candidate is promoted to the validated corpus only when the issue/discussion, document delta, and version lineage are sufficiently established. If the discussion is useful but no requirement change is found, retain it as a negative or boundary control. If sources are missing, retain it in the unresolved queue rather than silently discarding it.

## Annotation batch

The planned first human validation set is approximately 50 discourse units stratified by episode, discourse function, normative-change type, and evidence difficulty. The packet will include source excerpts and record metadata, but not model predictions or the other annotator's labels. Both annotators complete the same file independently. Original labels are immutable; adjudication is stored in separate columns.

## Progress reporting

A checkpoint is sent only after a substantive batch or quality gate. Each checkpoint reports durable counts and completed outputs. It does not report intended actions as completed work. Work-in-progress estimates and source gaps are explicitly labeled.
