# HTTP-007 — Narrowing the cache status-code-understanding prerequisite

**Status:** source-verified positive normative scope-change case with completed 41-unit researcher-led, AI-assisted discourse adjudication and a first empirical reconstruction analysis. The issue, PR discussion, exact PR base/head RFCXML and merged result have been inspected. This is strong evidence for a substantive textual change and a deliberative pathway; it is not a claim that PR closure alone proves consensus.

## Problem and early positions

Issue #120 (opened 5 July 2018) questions RFC 7234's general condition that a cache must understand a response status code before storing the response. Early discussion exposes competing concerns: unknown status codes can have explicit freshness information, but a cache may not know whether an unknown status is cacheable by default or carries connection-level semantics. Alternative designs, including a proposed `ignore` directive, are discussed before a concrete `must-understand` proposal appears.

On 5 July 2019, the proposer advances a mechanism under which all response status codes can be cached when explicit freshness information is present, but a response carrying `Cache-Control: must-understand` must not be stored unless the cache understands and implements the relevant status-code semantics. A reviewer asks whether this is a new normative requirement; the proposer explicitly answers yes.

## PR #241 and the review process

PR #241, “Change response cacheability to only require understanding in certain circumstances,” was opened on 2 September 2019 and merged on 3 February 2020. Its source snapshot contains 101 normalized records; 41 non-empty discussion contributions were selected for annotation: 17 issue-thread units and 24 PR units. The annotation covers the issue opening/comments, PR description/comments, reviews and inline review comments.

The PR review does not consist of simple approval. Reviewers question why 206 and 304 need special treatment, whether the conditional list is understandable, how the boolean grouping should be expressed, and whether the change is correctly documented as normative. The proposer explains that partial-content and validation responses need special handling because otherwise caching can cause problems, while those responses often carry caching metadata. The PR evolves through multiple wording and structure revisions. The adjudicated discourse dataset contains 41 units; primary-move agreement in the original A/B first pass is 80.5% (κ = 0.777), while decision-signal agreement is 68.3% (κ = 0.2331). These are first-pass agreement statistics, not results from the adjudication.

## Exact before / after source verification

The key comparison is in the `response.cacheability` section of the same XML document at immutable Git revisions.

- **PR base** `ddc769a6954324e481a49bf6a04692eb8c4763c4` — line 339 states the general condition: the response status code is understood by the cache.
- **PR head** `93f0cace285ab9496d09ca4ec9e6a89a69268055` — line 341 replaces it with a conditional clause: when the `must-understand` directive is present or the response status is 206 or 304, the cache understands the status code.
- **Merged result** `cd4b9f59c7642bf3aacc2abb418ee9462ec9c750` — line 341 retains the same captured section text as the PR head.
- **Published standard** RFC 9111 (June 2022), §3, retains the same logical condition, listing 206/304 before the `must-understand` directive. The disjunction is equivalent to the PR-head formulation: https://www.rfc-editor.org/rfc/rfc9111.html#section-3.

This is a substantive narrowing of the applicability of the status-code-understanding prerequisite, not simply deletion of a MUST keyword. The overall MUST-NOT-store rule remains; what changes is the condition under which status-code understanding is required.

## Empirical reconstruction analysis

The 41 contribution annotations are now finalized through **researcher-led, AI-assisted adjudication**: 38 provisional recommendations accepted, three edited, none deferred. The original annotator submissions and first-pass agreement results remain preserved separately. The adjudicated set is a researcher-approved reference dataset, not an independent third annotation or independent consensus.

The descriptive analysis finds 16/41 contributions tagged as revising wording and 11/41 as explaining the change. Explicit local decision signals are sparse: 35/41 contributions have no signal, three are labelled accept, two reject and one defer/open. These are utterance-level labels, not votes on the overall proposal. The sequence analysis links the early alternatives, the July 2019 normative proposal, the 206/304 rationale, later wording/scope negotiations and the final text anchors.

See `analysis/case_study_analysis_v1.md` for the detailed reconstruction, agreement analysis, formal statement of the changed condition and limits. Machine-readable outputs are `analysis/discourse_label_summary_v1.json`, `analysis/reconstruction_timeline_v1.jsonl` and `analysis/http007_timeline.mmd`.

## Evidentiary limits

- A PR merge and review approvals are workflow evidence, not by themselves a formal consensus record.
- Some comments are editorial/readability discussions rather than substantive changes to normative force.
- The exact before/head/merge text lineage is verified. Intermediate commit-level rule transitions and broader mailing-list or meeting context are not fully reconstructed here.
- The 41-unit annotation is one case, not a representative sample of IETF activity; cross-episode generalisation has not been tested.
- The A/B first-pass agreement statistics remain separate from the researcher-led, AI-assisted adjudication.
- Proposition-level labels for this episode have not yet been independently annotated or adjudicated; discourse labels should not be confused with proposition-level gold data.

## Sources

- Issue #120: https://github.com/httpwg/http-core/issues/120
- PR #241: https://github.com/httpwg/http-core/pull/241
- PR base RFCXML: https://github.com/httpwg/http-core/blob/ddc769a6954324e481a49bf6a04692eb8c4763c4/draft-ietf-httpbis-cache-latest.xml#L331-L369
- PR head RFCXML: https://github.com/httpwg/http-core/blob/93f0cace285ab9496d09ca4ec9e6a89a69268055/draft-ietf-httpbis-cache-latest.xml#L331-L370
- Merged RFCXML: https://github.com/httpwg/http-core/blob/cd4b9f59c7642bf3aacc2abb418ee9462ec9c750/draft-ietf-httpbis-cache-latest.xml#L331-L370
