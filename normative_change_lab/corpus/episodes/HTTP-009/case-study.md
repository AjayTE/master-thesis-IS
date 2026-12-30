# HTTP-009 — Normalisation of identical repeated Content-Length values

**Status:** high-priority candidate. A public HTTP WG digest identifies PR #343 as “Adjust multiple Content-Length handling”. The prior RFC 7230 and final RFC 9112 texts show a specific difference in how identical comma-separated Content-Length values can be handled. The exact relationship between PR #343 and the final wording still requires the PR patch and draft history.

## Before / after comparison

RFC 7230 §3.3.2 explicitly handles multiple Content-Length fields with identical decimal values, or a single field containing a list of identical values, by requiring the recipient either to reject the message or replace the duplicated values with one valid field before determining body length or forwarding.

RFC 9112 §6.3 includes an exception for an otherwise invalid Content-Length field when it can be parsed as a comma-separated list whose values are all valid and identical; in that case, the message is processed with that single value. The later text embeds this tolerance into the invalid-field framing rule and makes the list parsing condition explicit.

## Analytical interpretation

This is not a simple modal-strength change: the key difference is an exception and parsing condition embedded in a MUST-level error rule. It has security and interoperability relevance because inconsistent message framing is a request-smuggling risk. The case tests whether a system can compare compound conditions and exceptions rather than only modal tokens.

## Limits and next verification

The 3 May 2020 activity digest names PR #343, and the two RFCs provide the before/after text. The PR-level link remains unverified. We must recover the exact PR base/head diff, its discussion and intermediate draft text before calling this a causal reconstruction or attributing the rationale to contributors.

## Sources

- HTTP WG activity summary, 3 May 2020: https://lists.w3.org/Archives/Public/ietf-http-wg/2020AprJun/0069.html
- RFC 7230 §3.3.2–3.3.3: https://www.rfc-editor.org/rfc/rfc7230.html
- RFC 9112 §6.3: https://www.rfc-editor.org/rfc/rfc9112.html
- PR #343: https://github.com/httpwg/http-core/pull/343 (exact patch pending)
