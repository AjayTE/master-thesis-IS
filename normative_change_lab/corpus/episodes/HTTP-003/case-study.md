# HTTP-003 — Cache validation failures and the transformation of a MAY into prose

**Status:** strong candidate; issue, linked PR identifier and final RFC wording are visible. Exact PR #468 diff and all intermediate draft snapshots remain to be reopened for a fully versioned change trace.

## Problem and proposal

Issue #462 (opened 8 October 2020) concerns the behavior of a cache that receives a 5xx response while attempting to validate a stored response. The existing text described two alternatives: forward the 5xx response, or act as if the server failed to respond and potentially serve a previously stored response. The issue author proposes that the uppercase `MAY` be rendered as prose and that retrying the validation request be added as another option.

The issue page is closed and links PR #468. The published RFC 9111 §4.3.3 now says that, in the latter case, the cache *can* send a previously stored response subject to its constraints, or retry the validation request. The final formulation thus changes the surface form from the BCP 14 keyword `MAY` to ordinary-language `can`, and adds an explicit retry path.

## Why it is analytically useful

This case tests whether a system can detect normative-semantic changes that are not simple uppercase-token edits. A keyword-only method might classify the change as removal of a MAY; a surface-semantic method might see an unchanged permission; a careful reconstruction must inspect the full sentence and the added option. The intended change may be partly clarification/expansion rather than a categorical strengthening or weakening of force.

It is also a useful contrast with HTTP-002: both involve modal vocabulary and security/interoperability considerations, but here the issue explicitly proposes moving a BCP 14 modal into prose while expanding the permitted cache behavior.

## Current interpretation (provisional)

- **Surface change:** `MAY` → prose `can` in the relevant sentence.
- **Action-space change:** explicit retry of the validation request is added as an alternative.
- **Likely change type:** permission clarification / option expansion; requires human adjudication as to whether ordinary-language `can` carries the same normative permission in context.
- **Actor:** cache.
- **Condition:** receipt of a 5xx while attempting validation; specifically the branch where the cache acts as if the server failed to respond.
- **Outcome:** reflected in RFC 9111 §4.3.3; issue page links PR #468.

## Limits

The issue description and final text provide a strong before/after hypothesis, but exact wording and document movement should be verified against PR #468 and adjacent draft snapshots. Do not equate `can` mechanically with BCP 14 MAY; the intended semantics must be inferred from context and corroborating discussion.

## Sources

- Issue #462: https://github.com/httpwg/http-core/issues/462
- Linked PR #468: https://github.com/httpwg/http-core/pull/468
- RFC 9111 §4.3.3: https://www.rfc-editor.org/rfc/rfc9111.html
