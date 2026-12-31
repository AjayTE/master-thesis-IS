# HTTP-007 — Narrowing the cache status-code-understanding prerequisite

**Status:** source-verified positive normative scope-change candidate. The issue, PR discussion, exact PR base/head RFCXML and merged result have been inspected. This is strong evidence for a substantive textual change and a deliberative pathway; it is not a claim that PR closure alone proves consensus.

## Problem and early positions

Issue #120 (opened 5 July 2018) questions RFC 7234's general condition that a cache must understand a response status code before storing the response. The early discussion exposes competing concerns: unknown status codes can have explicit freshness information, but a cache may not know whether an unknown status is cacheable by default or carries connection-level semantics. One participant initially questions the value of allowing unknown status codes to be cached; another records that no conclusion was reached at a meeting.

By 5 July 2019, the proposer advances a concrete mechanism: status codes may be cached when explicit freshness information is present, while a response carrying the must-understand directive triggers a MUST NOT store rule unless the cache understands the status-code semantics. A reviewer explicitly asks whether this is a new normative requirement. The proposer answers that it is, and that this is where the discussion led.

## PR #241 and the review process

PR #241, “Change response cacheability to only require understanding in certain circumstances,” was opened on 2 September 2019 and merged on 3 February 2020. Its source snapshot contains 101 normalized discussion records: issue body/comments/timeline, PR description/comments, reviews, inline review comments and commit records.

The PR review does not consist of simple approval. Reviewers question why 206 and 304 need special treatment, whether the conditional list is understandable, how the boolean grouping should be expressed, and whether the change is correctly documented as normative. The proposer explains that partial-content and validation responses need special handling because otherwise caching can cause problems, while those responses often carry caching metadata. The PR evolves through multiple wording and structure revisions. These exchanges are valuable evidence for proposal, objection, rationale, clarification and editorial-revision tasks.

## Exact before / after source verification

The key comparison is in the response.cacheability section of the same XML document at immutable Git revisions.

- **PR base** ddc769a6954324e481a49bf6a04692eb8c4763c4 — line 339 states the general condition: “the response status code is understood by the cache”.
- **PR head** 93f0cace285ab9496d09ca4ec9e6a89a69268055 — line 341 replaces it with a conditional clause: when the must-understand directive is present or the response status is 206 or 304, the cache understands the status code.
- **Merged result** cd4b9f59c7642bf3aacc2abb418ee9462ec9c750 — line 341 retains the same conditional clause as the PR head.

The exact RFCXML section excerpts for all three versions are preserved in versioned_requirement_contexts_v1.jsonl, with commit-pinned blob URLs, version order and line locators.

This is a substantive narrowing of the applicability condition, not simply deletion of a MUST keyword. The overall MUST-NOT-store rule remains; what changes is the condition under which status-code understanding is required.

## Why this case is valuable

The episode supplies both a verifiable before/after rule and a rich discussion trail. It tests whether a computational framework can connect a problem statement, competing technical positions, an explicit proposal, normative-impact discussion, review objections, rationale, wording revisions and the final merged text.

It is a third episode with a source-verified positive normative scope change. Its proposition-level labels have **not** yet been independently annotated or adjudicated. The new 41-unit discourse batch is therefore an annotation input, not a gold dataset.

## Evidentiary limits

- The source snapshot is a normalized public-source collection, not a byte-for-byte raw API archive.
- A PR merge and review approvals are workflow evidence, not by themselves a formal consensus record.
- Some comments are editorial/readability discussions rather than substantive changes to normative force.
- The exact before/head/merge text lineage is verified. Broader mailing-list or meeting context is not fully integrated here.
- The episode has not yet been subjected to independent human proposition or discourse-move adjudication.

## Sources

- Issue #120: https://github.com/httpwg/http-core/issues/120
- PR #241: https://github.com/httpwg/http-core/pull/241
- PR base RFCXML: https://github.com/httpwg/http-core/blob/ddc769a6954324e481a49bf6a04692eb8c4763c4/draft-ietf-httpbis-cache-latest.xml#L331-L369
- PR head RFCXML: https://github.com/httpwg/http-core/blob/93f0cace285ab9496d09ca4ec9e6a89a69268055/draft-ietf-httpbis-cache-latest.xml#L331-L370
- Merged RFCXML: https://github.com/httpwg/http-core/blob/cd4b9f59c7642bf3aacc2abb418ee9462ec9c750/draft-ietf-httpbis-cache-latest.xml#L331-L370
