# HTTP-P011 — Clarifying Vary and cache-key operation

**Screening status:** candidate_pending_lineage  
**Prospect type:** semantic_clarification_candidate  
**Priority:** medium

## Source-supported issue summary

The issue says the cache overview confuses readers. A later comment reproduces the distinction between the primary key (method and target URI) and secondary differentiation by request header fields used in content negotiation.

## Published-text check

RFC 9111 §2 explains the minimum cache key (method and target URI) and describes incorporating original request header fields using Vary; §4.1 specifies the match condition for nominated fields.

## Analytical value and current interpretation

Potential case where clarity and structure are changed without an obvious deontic-modal edit. It may be primarily explanatory rather than a normative force change; useful as a boundary/control for discourse-to-document mapping.

## Required next verification

Recover closed issue event, any linked PR/commit and before/after cache draft; compare wording and structure to determine whether there is an actual semantic delta.

## Sources

- https://github.com/httpwg/http-core/issues/28
- https://www.rfc-editor.org/rfc/rfc9111.html#section-2
- https://www.rfc-editor.org/rfc/rfc9111.html#section-4.1

## Inclusion rule

Do not count this prospect as a validated episode until the source pathway and before/after document evidence meet the corpus quality gate.
