# Research Decisions

## Decision 001 — Unit of analysis
**Date:** 2026-12-29  
**Decision:** Use the technical issue episode as the primary unit.  
**Rationale:** An issue may evolve across multiple messages, arguments and document revisions.

## Decision 002 — Traceability structure
**Date:** 2026-12-29  
**Decision:** Support many-to-many relationships between issue episodes and document changes.  
**Rationale:** One issue may lead to multiple modifications; one modification may address multiple related concerns.

## Decision 003 — Primary research contribution
**Date:** 2026-12-29  
**Decision:** Focus on evidence-grounded reconstruction of technical issue evolution.  
**Rationale:** Dialogue-act classification, issue-to-commit recovery and RFC knowledge extraction already have substantial precedents.

## Decision 004 — Evaluation design
**Date:** 2026-12-29  
**Decision:** Compare pairwise message-to-change matching with episode-level traceability.  
**Rationale:** Test whether episode representations improve reconstruction of documented evolution.

## Decision 005 — Initial empirical setting
**Date:** 2026-12-29  
**Decision:** Use HTTP Core as the primary pilot and TLS 1.3 as a possible secondary case.  
**Rationale:** HTTP Core has a promising issue-splitting example with explicit issue/PR links and versioned specification changes.

## Decision 006 — Raw data versus summaries
**Date:** 2026-12-29  
**Decision:** Preserve original source records separately from researcher summaries, annotations and model outputs.  
**Rationale:** Avoid treating summaries as evidence and maintain reproducibility.
