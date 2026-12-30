# HTTP-P010 — Scope of Retry-After

**Screening status:** candidate_pending_lineage  
**Prospect type:** scope_clarification_candidate  
**Priority:** medium

## Source-supported issue summary

The issue records competing interpretations of Retry-After scope: entire server, current request, resource, or connection. The author argues that the protocol can definitively define scope at most as the responding request or resource, potentially narrowed by method.

## Published-text check

RFC 9110 §10.2.3 describes Retry-After as indicating how long the user agent ought to wait before a follow-up request; it distinguishes 503 unavailability from a 3xx minimum wait before issuing the redirected request.

## Analytical value and current interpretation

Strong construct-validity example for scope extraction. The issue is marked closed, but the currently inspected issue page exposes no PR link. Do not claim that the final RFC wording was caused by this issue without recovering intervening draft history.

## Required next verification

Find issue timeline and associated change-note/draft versions; determine whether the final request/redirect distinctions reflect this issue or pre-existing text.

## Sources

- https://github.com/httpwg/http-core/issues/99
- https://www.rfc-editor.org/rfc/rfc9110.html#section-10.2.3

## Inclusion rule

Do not count this prospect as a validated episode until the source pathway and before/after document evidence meet the corpus quality gate.
