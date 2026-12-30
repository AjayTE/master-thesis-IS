# HTTP-007 — Status-code understanding as a cache-storage prerequisite

**Status:** high-priority candidate. The issue's problem statement, the old RFC 7234 rule, and the final RFC 9111 rule have all been source-checked. The issue page links PR #241, but that PR's exact patch and intervening draft text still need line-level verification before assigning causal lineage.

## Problem and proposed clarification

Issue #120 (opened 5 July 2018) questions RFC 7234 §3, which required a cache to understand a response status code before storing the response. The issue asks whether that condition is correct and initiates investigation of unknown status-code handling.

## Before / after text-level comparison

- **RFC 7234 §3 (2014):** the general storage precondition says the response status code must be understood by the cache.
- **RFC 9111 §3 (2022):** the cache must understand the status code only when it is 206 or 304, or when the `must-understand` response directive is present. The general rule otherwise requires a final status code, subject to the other storage conditions.

This is a narrowing of the *scope* of the cache's status-code-understanding prerequisite, not simply a change in a modal token. It is a useful semantic-change case for evaluating whether the framework can track the object and conditions of an obligation.

## Current interpretation

The old and new published standards show a substantive difference in the applicability condition. The issue page links PR #241 and is marked closed, which gives a plausible contribution path. However, the available evidence does not yet show that PR #241 alone introduced the final formulation; later draft edits could have intervened. Therefore this remains a high-priority candidate, not a fully validated causal reconstruction.

## Research value

This case tests extraction of actor (cache), action (store response), object (response), condition (understanding of status code), and exception structure (206, 304, `must-understand`). It also offers a clean contrast with token-only detection: `MUST NOT` remains prominent in the final rule, while the key change concerns where the understanding condition applies.

## Sources

- Issue #120: https://github.com/httpwg/http-core/issues/120
- PR #241: https://github.com/httpwg/http-core/pull/241 (patch pending)
- RFC 7234 §3: https://www.rfc-editor.org/rfc/rfc7234.html
- RFC 9111 §3: https://www.rfc-editor.org/rfc/rfc9111.html

## Open verification tasks

1. Recover PR #241 title, author, timestamps, changed files, commits and review conversation.
2. Compare the exact PR base and head XML, then compare the nearest published drafts.
3. Determine whether the revised condition came from PR #241 or later editorial work.
4. Check for related discussion that interprets the intended treatment of unknown extension status codes.
