# Annotation Guidelines v0.1 — Draft

**Status:** Draft for pilot annotation; revise after inspecting complete source records.

## Unit

An issue episode is a technical concern and its documented evolution across related messages, issues, proposed changes and document versions.

## Core annotation fields

1. `episode_id`: stable episode identifier.
2. `issue_ids`: source issue records associated with the episode.
3. `concerns`: distinct technical concerns within the episode.
4. `arguments`: concern, supporting argument, objection, counterargument, proposal, response, clarification or decision.
5. `events`: dated events in chronological order.
6. `relationships`: typed links between issues, messages, pull requests, commits and document changes.
7. `dispositions`: evidence-supported documented outcomes.
8. `uncertainties`: unresolved ambiguities.

## Relationship basis

- `explicit`: a source directly states the relationship.
- `documented`: multiple documentary records support the relationship, but there is no single direct link.
- `inferred`: the annotator proposes the relationship from contextual or semantic evidence.
- `unknown`: evidence is insufficient.

## Evidence levels (provisional)

- E1: explicit source cross-reference (e.g. fixes, split-from, related issue field).
- E2: explicit decision or relationship recorded in meeting minutes, review comments or change notes.
- E3: textual correspondence established by comparing document versions.
- E4: inferred relationship requiring researcher interpretation.

Evidence level and relationship basis are different concepts; do not conflate them.

## Disposition labels

- `documented_change_incorporated`: a relevant change is documented in a later specification; this does not assert that every aspect of the concern was fully resolved.
- `partially_addressed`: evidence indicates some, but not all, aspects were addressed.
- `explicitly_rejected`: a source explicitly records rejection.
- `deferred`: a source explicitly records postponement.
- `explicitly_unresolved`: a source explicitly records that the concern remains unresolved.
- `unclear`: evidence is contradictory or insufficient to determine outcome.
- `not_traceable`: the available search has not established a supported document relationship. This is not equivalent to unresolved.

## Evidence requirements

Every non-trivial claim and relationship should have a source ID and precise locator. Verbatim excerpts must be copied exactly from original source content. Researcher paraphrases must be marked as summaries, not verbatim evidence.

## Ambiguity

Do not force a single episode assignment when boundaries are unclear. Record competing interpretations and refer uncertain cases for adjudication. Preserve disagreements between annotators rather than silently resolving them.
