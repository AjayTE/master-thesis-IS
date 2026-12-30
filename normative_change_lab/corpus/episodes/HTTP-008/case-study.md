# HTTP-008 — Relocation and generalisation of the definition of a complete message

**Status:** boundary / semantic-generalisation candidate. A public HTTP working-group activity digest lists PR #345 as “Move definition of complete to semantics”. The earlier and later RFC texts show a meaningful contextual change, but the exact PR patch has not yet been recovered; inclusion as a normative-change positive is not established.

## Documentary basis

The 3 May 2020 HTTP Working Group activity summary lists PR #345 with the title “Move definition of complete to semantics”. RFC 7230 §3.4 described message completeness in the context of HTTP/1.1 message framing: a message is complete when all octets indicated by framing are received before the connection closes. RFC 9110 §6.1 places the notion in general HTTP semantics, discusses HTTP/0.9 and early HTTP/1.0 closure-delimited responses, and says such a response is considered complete even though that can be indistinguishable from an incomplete response unless a transport error indicates otherwise.

## Why it matters

The case is a test of whether a system can distinguish (a) moving a definition between documents, (b) broadening its applicability across HTTP versions, and (c) changing the operational treatment of closure-delimited responses. The modal surface does not provide a useful signal here. This could be a semantic generalisation, a clarification of an existing behaviour, or a restructuring that leaves the relevant concept unchanged; the PR diff and surrounding deliberation decide which interpretation is justified.

## Current coding recommendation

Retain as a boundary candidate until the PR patch establishes the exact delta. Annotate document placement, protocol-version scope, the completion condition, and the caveat that close-delimited responses are difficult to distinguish from incomplete ones.

## Sources

- HTTP WG activity summary, 3 May 2020: https://lists.w3.org/Archives/Public/ietf-http-wg/2020AprJun/0069.html
- RFC 7230 §3.4: https://www.rfc-editor.org/rfc/rfc7230.html
- RFC 9110 §6.1: https://www.rfc-editor.org/rfc/rfc9110.html
- PR #345: https://github.com/httpwg/http-core/pull/345 (exact patch pending)
