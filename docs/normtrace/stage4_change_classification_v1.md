# Stage 4 implementation note — proposition change classification

**Status:** first M4 implementation increment. The classifier and its test suite are executable; no empirical score is claimed in this note.

## What this adds

The existing adjacent-version aligner proposes candidate proposition pairs and compares populated dimensions. This increment adds a separate, deterministic classification function that consumes two canonical proposition records and emits:

- version/proposition identifiers and a reproducible classification ID;
- changed, unchanged and unassessed proposition dimensions;
- a dimensional status (changed, stable, or underdetermined);
- a change class and a direction where the available fields support one;
- a flag for whether the exact surface text changed;
- explicit method and interpretation metadata.

The function requires the same episode and a strictly later after-version. It allows a lineage edge to cross document boundaries, which is necessary when a draft proposition continues into a published RFC; both document identifiers are preserved in the output. It validates both inputs against the existing proposition schema.

## Conservative directional rules

The initial baseline uses only a coarse, explicit force hierarchy:

| Force class | Baseline level |
|---|---:|
| obligation / prohibition | 3 |
| recommendation / recommendation against | 2 |
| permission / permission or option | 1 |

A move to a higher level is reported as strengthening; a move to a lower level is reported as weakening. Transitions within a level, and transitions involving descriptive or unclear force, remain unresolved. The ranking is intentionally coarse and does not order obligation against prohibition, or recommendation against recommendation.

All other populated dimension changes (actor, action, object, scope, condition, polarity and exception) are reported as changes without an inferred direction. In particular, a null value is treated as **unassessed**, not as evidence that the requirement has no condition or exception. A change in the wording of a condition or scope is not enough by itself to infer narrowing or broadening.

The classifier also does not infer split/merge lineage from pairwise similarity or candidate degree. Those require a multi-proposition, multi-version decision.

## Why this is a useful first baseline

It makes a distinction that the previous candidate aligner could not make: a candidate link can now be accompanied by an explicit, inspectable dimension-change diagnosis. The baseline is intentionally limited enough to compare fairly against later contextual LLM classification and, eventually, learned temporal-graph methods.

## Tests

The test module covers stable paraphrase, force strengthening/weakening, unresolved scope/condition changes, null-dimension handling, multi-axis changes and invalid temporal comparisons.

The next empirical step is to connect this output to the adjudicated relation set and evaluate change-class and direction predictions. No precision, recall, F1 or accuracy is claimed until proposition identifiers and gold relation endpoints can be joined without ambiguity.
