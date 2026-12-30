# HTTP-005 — Last-Modified validation and the scope of cache updates

**Status:** promising candidate; issue #839 is linked to PR #892 and the final caching specification is visible, but the exact relationship between this issue and individual final-text clauses needs a before/after draft comparison.

## Problem and proposal

Issue #839 (opened 28 April 2021) identifies a potential interaction between two rules: cache validation could apply across multiple stored responses for a URI, while a Last-Modified timestamp might be treated as a strong validator under certain clock-related conditions. The issue gives the example of a 304 response carrying metadata for one content language updating cached responses for other languages. It discusses whether Last-Modified should be prevented from being promoted to a strong validator when used by a cache, while noting that strong Last-Modified behavior is needed for If-Range.

The issue is closed and links PR #892. RFC 9111 §4.3.4's final selection rules distinguish strong-validator matching, weak-validator matching and a no-validator fallback. This is relevant context, but the present workspace does not yet have sufficient intermediate-version evidence to say exactly which final clauses were introduced by PR #892.

## Why it is useful

This is a non-trivial semantic-scope case. It concerns which stored representations a validation response is allowed to update, how validator strength is context-dependent, and how one mechanism must serve different uses (cache validation and range selection). It offers rich evidence for argument extraction and scope/condition modelling, even if the final change proves partly editorial or distributed across related issues.

## Research handling

Keep it as a high-priority candidate, not a fully validated positive instance. Resolve its connection with issue #832 (which the issue body itself cites), issue #510 (also cited), PR #892 and the relevant RFC 9111 change notes before final inclusion.

## Sources

- Issue #839: https://github.com/httpwg/http-core/issues/839
- Linked PR #892: https://github.com/httpwg/http-core/pull/892
- RFC 9111 §4.3.4: https://www.rfc-editor.org/rfc/rfc9111.html
