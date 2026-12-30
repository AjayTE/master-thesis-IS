# HTTP-P016 — TE: trailers and recipient expectations

**Screening status:** high_priority_lineage_pending  
**Prospect type:** normative_scope_candidate  
**Priority:** high

## Source-supported issue summary

Issue #18 questions how much a sender can infer from TE: trailers, whether user agents and intermediaries should announce it routinely, and what the signal implies about downstream clients or buffering. The issue links PR #341.

## Published-text check

RFC 9110 §6.5 describes trailer fields as separate from header fields, explains their potential uses and limits, states the semantics of TE: trailers, and retains a SHOULD NOT recommendation against generating trailer fields considered necessary for the user agent to receive.

## Analytical value and current interpretation

A strong candidate for modelling actors, downstream representation, intermediary commitments and conditions. The final formulation is richer than a binary accept/reject interpretation; exact PR #341 and draft chronology must be checked.

## Required next verification

Recover PR #341 changed files, review discussion and commit sequence; compare old RFC 7230 trailer rules with draft and RFC 9110 §§6.5/10.1.4.

## Sources

- https://github.com/httpwg/http-core/issues/18
- https://github.com/httpwg/http-core/pull/341
- https://www.rfc-editor.org/rfc/rfc9110.html#section-6.5
- https://www.rfc-editor.org/rfc/rfc9110.html#section-10.1.4

## Inclusion rule

Do not count this prospect as a validated episode until the source pathway and before/after document evidence meet the corpus quality gate.
