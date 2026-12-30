# HTTP-004 — Relocating and generalising the 8,000-octet length recommendation

**Status:** strong candidate; issue and final RFC wording are visible; the exact PR #243 patch and old/new draft lineage remain to be inspected.

## Problem and proposal

Issue #169 (opened 11 November 2018) notes that RFC 7230's recommendation concerns support for request-line lengths of at least 8,000 octets, while its primary purpose is to encourage support for longer URIs. The issue author proposes moving the guidance into HTTP Semantics and phrasing it in terms of HTTP(S) URIs.

The issue page links PR #243 and is closed. RFC 9110 §2.3 now states: “It is RECOMMENDED that all senders and recipients support, at a minimum, URIs with lengths of 8000 octets in protocol elements.” It also explains that the request line can necessarily be larger than the URI itself.

## Analytical interpretation

This is not just relocation. The recommended capability's object changes from a request-line length to URI lengths across protocol elements. The final wording is more general than the issue's initial HTTP(S)-URI formulation. The recommendation retains uppercase `RECOMMENDED` surface form, so a keyword-only method might classify it as no modal change; a semantic comparison must capture the change in object, scope and protocol layer.

## Limits

The visible issue body and final RFC wording support a high-quality candidate dossier. The precise edit path, contributors' discussion and whether the final generalisation was introduced in PR #243 or during later editorial work should be verified from the PR patch and versioned drafts.

## Sources

- Issue #169: https://github.com/httpwg/http-core/issues/169
- Linked PR #243: https://github.com/httpwg/http-core/pull/243
- RFC 7230: https://www.rfc-editor.org/rfc/rfc7230.html
- RFC 9110 §2.3: https://www.rfc-editor.org/rfc/rfc9110.html
