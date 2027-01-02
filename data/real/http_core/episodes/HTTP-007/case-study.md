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
- Five focal proposition-level records for the status-understanding condition have now been researcher-ratified with AI assistance across RFC 7234, PR base, PR head, merge result and RFC 9111. They are not independent dual-annotated proposition spans, do not exhaust all normative propositions in the episode, and remain distinct from the 41-unit discourse annotation track.

## Sources

- Issue #120: https://github.com/httpwg/http-core/issues/120
- PR #241: https://github.com/httpwg/http-core/pull/241
- PR base RFCXML: https://github.com/httpwg/http-core/blob/ddc769a6954324e481a49bf6a04692eb8c4763c4/draft-ietf-httpbis-cache-latest.xml#L331-L369
- PR head RFCXML: https://github.com/httpwg/http-core/blob/93f0cace285ab9496d09ca4ec9e6a89a69268055/draft-ietf-httpbis-cache-latest.xml#L331-L370
- Merged RFCXML: https://github.com/httpwg/http-core/blob/cd4b9f59c7642bf3aacc2abb418ee9462ec9c750/draft-ietf-httpbis-cache-latest.xml#L331-L370


## Proposition-level contextual-force reference set

On 2027-01-01, five version-specific propositions for the status-code-understanding condition were researcher-ratified. The shared requirement family is `HTTP-007-FAM-CACHE-STATUS-UNDERSTANDING-GATE`. The version sequence is RFC 7234 §3 (predecessor), PR #241 base, PR #241 head, PR merge result and RFC 9111 §3.

Each focal item is represented as a local target span with prohibitive force inherited from the enclosing “A cache MUST NOT store ... unless” paragraph. The full list is retained as context rather than copied into each proposition. Its top-level conditions are conjunctive, while the nested freshness/cacheability alternatives are disjunctive. The earlier RFC 7234 structure is preserved as six top-level conditions, not normalised to the later seven-condition list. The set also makes explicit that satisfying the unless-conditions does not independently create a positive permission to store.

The adjudicated records and lineage are available in:
- `corpus/annotations/adjudicated_propositions_v3.jsonl` (five HTTP-007 records among 34 cumulative propositions);
- `corpus/annotations/http007_adjudicated_source_provenance_v1.jsonl` (five source-provenance records);
- `corpus/annotations/http007_proposition_relations_v1.jsonl` (four version-relation edges);
- `corpus/annotations/http007_researcher_decisions_v1.jsonl` (five approved decisions).

The PR base/head/merge records are pinned to immutable RFCXML sources. The RFC 7234 and RFC 9111 records use RFC Editor text-extraction references and do not claim Git blob hashes or full-document byte offsets. This focused five-record set covers one focal requirement family; it is not an exhaustive proposition inventory for HTTP-007. The adjudication is researcher-led and AI-assisted, not independent span-annotator agreement.
