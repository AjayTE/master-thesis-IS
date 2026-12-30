# HTTP-006 — If-Unmodified-Since when the resource has no modification date

**Status:** high-priority candidate; issue #326 links to PR #348 and the final RFC 9110 requirement is visible. The exact PR patch and discussion response are still needed to reconstruct the causal pathway.

## Problem and proposal

Issue #326 (opened 7 March 2020) asks what a server should do when a request includes If-Unmodified-Since but the target resource has no known modification date. The issue author's intuition is that the server should return 412 Precondition Failed, to protect against a lost update when freshness cannot be established.

The issue page is closed and links PR #348. RFC 9110 §13.1.4 now says that a recipient **MUST ignore** If-Unmodified-Since if the resource does not have a modification date available. The final normative direction is therefore materially different from the issue author's proposed default: rather than fail the precondition, the conditional field is ignored in that situation.

## Why it is useful

This is a strong proposition-level contrast: a proposal to treat uncertainty conservatively by failing the request versus a final rule to ignore the condition when the required metadata is absent. It tests extraction of actor, condition, action, deontic force and technical purpose (lost-update prevention) rather than mere modal-word matching.

## Limits

Only the issue body, linked PR identifier and final RFC text are currently verified. Do not attribute the final rule to a specific participant or assert that the issue author's proposal was directly rejected until PR #348 and its associated draft revisions are inspected.

## Sources

- Issue #326: https://github.com/httpwg/http-core/issues/326
- Linked PR #348: https://github.com/httpwg/http-core/pull/348
- RFC 9110 §13.1.4: https://www.rfc-editor.org/rfc/rfc9110.html
