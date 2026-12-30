# Phase 2 — Batch 1 corpus and evidence report

**Workspace:** Normative Change Lab  
**Report version:** 1.0  
**Date:** 2026-12-30  
**Scope:** first structured batch plus expanded candidate screening frame

## Executive summary

The first research batch now contains **nine structured episode dossiers** and a **48-record screening frame**. The frame comprises nine existing dossiers, 14 previously shortlisted pull requests, ten additional PR identifiers retained from the inherited top-20 shortlist, and 15 issue leads. Provisional linkage grouping reduces these 48 source/candidate records to **40 candidate streams**, but that figure is not a validated independent-episode count: several issue/PR references are duplicates or may overlap, and ten PR records still need title/metadata recovery.

The nine structured dossiers contain **45 claims, 44 evidence records and 12 proposed change records**. The seven prospect memos add a separate 14-record issue/final-text screening layer, which is not yet merged into the structured episode corpus. A structural/referential audit found all nine bundles internally valid, with zero structural errors and zero warnings. This checks identifier consistency and links; it does not establish that the source evidence entails every linked claim.

The evidence-status inventory is:

| Status | Records | Interpretation |
|---|---:|---|
| `primary_source_viewed` | 28 | Issue, meeting, mailing-list, digest or other primary record viewed in the research workflow. |
| `final_standard_viewed` | 5 | Published specification text viewed. |
| `participant_report_primary_source_viewed` | 1 | Participant-reported implementation observation in a primary discussion; not independently verified population evidence. |
| `inherited_prior_session` | 10 | Commit/PR-level facts from the previous local Git reconstruction; original bundle is not mounted in this workspace and these items must be rechecked before final analysis. |

## Current dossier status

| Episode | Topic | Current screening judgement | Principal remaining gate |
|---|---|---|---|
| HTTP-001 | GET and DELETE request content | Source-supported anchor; mixed provenance | Recheck inherited commit and PR chronology against original Git bundle. |
| HTTP-002 | Transfer-Encoding, HTTP/1.0 and request smuggling | High-priority candidate | Recover exact PR #905 patch and align discussion proposals to draft revisions. |
| HTTP-003 | Cache validation failures | High-priority candidate | Verify PR #468 and decide whether `MAY` to prose is force-preserving, alongside added retry option. |
| HTTP-004 | 8,000-octet length recommendation | High-priority candidate | Verify PR #243 diff; distinguish semantic scope change from relocation. |
| HTTP-005 | Last-Modified validator and cache update scope | Provisional candidate | Resolve related issues #832/#510 and PR #892 lineage. |
| HTTP-006 | If-Unmodified-Since with unknown modification date | High-priority candidate | Verify PR #348 and intermediate text behind the different proposal/final rule. |
| HTTP-007 | Cache status-code understanding | High-priority candidate; lineage pending | Verify PR #241 and when the narrowed condition entered draft text. |
| HTTP-008 | Definition of complete message | Boundary candidate | Verify PR #345; establish whether relocation also changed applicability/semantics. |
| HTTP-009 | Identical repeated Content-Length values | High-priority candidate; lineage pending | Verify PR #343 and the exact exception logic in the target draft. |

These labels are **screening judgements**, not final corpus labels. In particular, an episode does not become a positive normative-change example merely because the issue is closed or a PR is merged.

## What the public source checks added

### HTTP-002 is a particularly useful reconstruction case

Issue #879 records a detailed disagreement about whether the existing `ought` language was sufficient, whether a stronger `SHOULD`/`MUST` requirement would change deployed behaviour, and whether the safer response was to reject messages or process them while closing the connection and refusing subsequent requests. The mailing-list message from 13 July 2021 explicitly requested implementer input on strengthening or qualifying the `ought` language. The issue links PR #905. The final RFC's framing provisions therefore need to be interpreted as a structured change in actor, condition, option, sequencing and connection-lifecycle requirements—not as a single modal-token substitution. The implementer observations in the discussion are participant reports, not a representative measurement study.

Sources: [Issue #879](https://github.com/httpwg/http-core/issues/879), [13 July 2021 mailing-list message](https://lists.w3.org/Archives/Public/ietf-http-wg/2021JulSep/0042.html), [RFC 9112](https://www.rfc-editor.org/rfc/rfc9112.html), [PR #905](https://github.com/httpwg/http-core/pull/905).

### The candidate pool now contains important controls and ambiguous cases

Issue #235 is explicitly labelled as an erratum-related semantics issue and identifies a potentially incorrect `MUST generate Content-Length: 0` statement for empty responses. It should be treated as an erratum/boundary control, not automatically mixed with ordinary draft-evolution cases. Issue #1111 remains open and describes an unresolved interpretation problem involving `If-Match` and caches. Issue #1113, opened in 2024, concerns an interpretation of invalid `Content-Length` alongside valid `Transfer-Encoding`; it is a post-publication clarification lead, not evidence of a change to the original 2022 drafting episode. Issue #99 offers a scope question for `Retry-After`; issue #46 challenges wildcard use in `Accept-*`; issue #28 asks for clearer description of `Vary`. Each is useful only after tracing whether a corresponding document change exists.

Sources: [#235](https://github.com/httpwg/http-core/issues/235), [#1111](https://github.com/httpwg/http-core/issues/1111), [#1113](https://github.com/httpwg/http-core/issues/1113), [#99](https://github.com/httpwg/http-core/issues/99), [#46](https://github.com/httpwg/http-core/issues/46), [#28](https://github.com/httpwg/http-core/issues/28).

## Additional prospect memos created in this batch

Seven additional issue-level screening memos now sit under `corpus/prospects/HTTP-P010` through `HTTP-P016`. These are deliberately kept separate from the nine structured dossiers because their complete document lineage has not yet been established:

| Prospect | Topic | Current use |
|---|---|---|
| HTTP-P010 / #99 | Retry-After scope | Scope/condition extraction candidate; issue-to-draft path pending. |
| HTTP-P011 / #28 | Vary and cache-key operation | Semantic clarification/boundary candidate. |
| HTTP-P012 / #46 | Wildcard in Accept-* | Potential no-change or partial-clarification control. |
| HTTP-P013 / #235 | OPTIONS and empty-response Content-Length | Erratum-path control, separate from ordinary draft evolution. |
| HTTP-P014 / #1111 | If-Match and caching intermediaries | Open interpretive-dispute control at source check. |
| HTTP-P015 / #1113 | Invalid Content-Length with valid Transfer-Encoding | Post-publication interpretation control; no document change observed. |
| HTTP-P016 / #18 | TE: trailers | High-priority normative scope candidate; PR #341 linked, exact patch pending. |

These seven memos enrich the screening pool; they are not yet seven additional validated episodes. The distinction matters because a discussion can be useful for the benchmark even when it produces no normative change.

## Sampling frame

`corpus/register/sampling_frame_v1.csv` stores all 48 source/candidate records, with a provisional deduplication key and a disposition. It should be read as a **screening queue**, not as 48 verified episodes or a final sample. The 40 provisional grouping keys are used to identify likely shared threads; they require source-level adjudication before sampling.

The inherited Phase 1 census reported 433 PR integration candidates. Those counts and its earlier strata are currently recorded as inherited results rather than recomputed from the Git bundle in this workspace. The 14 PR candidates in the current register and ten additional top-20 identifiers preserve the earlier triage work, but several labels and PR titles need recovery from the raw inventory.

## Methodological decisions locked for Batch 1

1. Keep issue, PR, meeting, mailing-list, commit and versioned-document evidence as separate source records; do not flatten them into one narrative text.
2. Record an attributed speaker separately from the author of the record.
3. Keep discourse function separate from stance and identify the target of stance.
4. Model actor, action, object, force, scope, condition, polarity and exception independently.
5. Keep surface BCP 14 expression separate from interpreted force. Lowercase forms and prose equivalents cannot be mechanically mapped to uppercase BCP 14 categories.
6. Treat issue closure and PR merge as process events, not automatic consensus evidence. The repository's contribution guidance expressly warns that closed status does not necessarily reflect Working Group consensus.
7. Keep unresolved, editorial, erratum and clarification records in the screening frame as possible controls; do not force them into the positive class.
8. The previous collaborative human–LLM annotations remain a pilot condition. They are not independent two-human reliability data.

## Quality gate before a case enters the validated corpus

Each included case must have:

- an identifiable initial issue or discussion trigger;
- relevant discussion records, including disagreement/counter-evidence where present;
- a recoverable PR/commit/draft path or a documented reason why no such path exists;
- pre-change and post-change specification text at the correct version boundary;
- atomic proposition-level comparison, not modal-token comparison alone;
- evidence links for historical claims and explicit uncertainty where the source does not establish causal attribution;
- a screening disposition: normative change, clarification, editorial, no-change, unresolved, or excluded.

## What is not claimed yet

- The 40 grouping keys are not 40 validated independent episodes.
- The nine current dossiers are not all complete causal reconstructions.
- No model performance, human agreement or generalisation metric is reported.
- No causal claim is made that a particular comment caused a final normative sentence unless the documentary chain supports it.
- No conclusion is drawn about working-group consensus from PR merges, issue closure or participant summaries alone.

## Immediate next work batch

1. Recover PR metadata, changed-file lists, full comments/reviews and commit/draft boundaries for the highest-priority streams.
2. Promote or demote candidate episodes using the quality gate above; prioritise the cases whose change dimensions are genuinely distinct.
3. Expand the corpus toward 30–50 **verified** episodes; maintain a separate exclusion/control register.
4. Freeze a first annotation batch only after episode-level source evidence and the sampling frame are stable. The intended batch remains around 50 discourse units, delivered as one file for independent annotation.
5. Export the frozen corpus with `python scripts/export_corpus.py` and retain the generated `data_export/` tables as the model input snapshot.

## Reproducibility checks completed in this batch

- Unit tests: **20 passed** (`python -m unittest discover -s tests -v`).
- Structured episode bundles: **9**.
- Corpus graph audit: **9 valid; 0 structural errors; 0 structural warnings**.
- Flat corpus export: **9 episodes, 45 claims, 44 evidence records, 12 change records**.

These are software/data-integrity checks, not research-effectiveness results.
