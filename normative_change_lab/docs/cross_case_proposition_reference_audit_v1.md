# Cross-case proposition and evidence-link reference audit v1

**Analysis ID:** `CROSS-CASE-PROPOSITION-REFERENCE-AUDIT-V1`  
**Status:** source/reference inventory completed; five new proposition candidates are awaiting researcher review.  
**Portfolio:** five HTTP Core cases, 37 claims, 49 evidence records, 34 exact version contexts.

## 1. Why this audit comes before the next experiment

The flagship question asks whether a computational framework can reconstruct how normative requirements evolve across distributed discussion and document histories. The discourse annotation work is now complete, but those 114 discourse labels are not a substitute for versioned normative-proposition references or evidence-chain references.

This audit therefore separates four things that were previously easy to conflate:

1. **Source-verified version contexts:** exact commit-pinned document excerpts and locators.
2. **Case-level claims and evidence:** claims about proposals, discussions, document deltas and final standards, each linked to evidence records.
3. **Adjudicated proposition spans:** exact proposition records with provenance and researcher ratification.
4. **Machine-candidate extraction seeds:** useful development fixtures that are explicitly not human gold.

## 2. Five-case coverage inventory

| Episode | Claims | Evidence | Exact version contexts | Proposition gold now | Main reference role |
|---|---:|---:|---:|---:|---|
| HTTP-003 | 7 | 12 | 9 | 9 records (8 provisionally focal) | Non-monotonic `MAY → can → MAY → can` trajectory; semantic force of lowercase `can` unresolved |
| HTTP-004 | 8 | 9 | 8 | 7 records (3 provisionally focal) | `RECOMMENDED` retained while URI recommendation scope generalises |
| HTTP-006 | 9 | 13 | 11 | 0 | Applicability condition and explicit no-modification-date outcome |
| HTTP-007 | 8 | 8 | 3 | 0 | Status-code-understanding requirement narrowed by a conditional list item |
| HTTP-010 | 5 | 7 | 3 | 0 | Negative control: informative warning added, focal grammar and BCP 14 rules unchanged |
| **Total** | **37** | **49** | **34** | **16** | Five contrasting case roles |

There are four explicit change records (HTTP-003/004/006/007). HTTP-010 has no `changes.json` record because its role is a negative control; its claims explicitly record a zero focal normative-rule delta and a positive informative-documentary delta. The negative-control reference is now made explicit in `negative_control_reference_v1.json`.

## 3. What the existing 16 proposition references actually cover

The current adjudicated file contains 16 versioned proposition records from HTTP-003 and HTTP-004 only. All 16 have span-provenance sidecars and exact-match alignment to pinned raw RFCXML. A provisional case-focus audit separates them into:

- **11 focal propositions:** eight from the HTTP-003 cache-validation passage across four version checkpoints, and three from the HTTP-004 URI-length recommendation (HTTP, HTTPS, and the general URI-in-protocol-elements formulation).
- **Five adjacent/control propositions:** one general cache-storage permission in HTTP-003, one IANA registry instruction in HTTP-004, and three security-considerations recommendations reconstructed from surrounding context in HTTP-004.

This focality split is an audit classification, not a new gold label. It is stored as a provisional crosswalk in `proposition_scope_crosswalk_v1.jsonl` for researcher confirmation.

The 16 records have different provenance routes: some were selected independently by both span annotators, some had one annotator's span combined with an adjudicated passage-positive label, one was reconstructed by the researcher from inherited context, and one involved coordinated span recombination. These routes must remain visible. In particular, three context-inherited propositions have no direct annotator-span evidence.

**Evidence-link completeness is uneven.** The 11 provisionally focal proposition records have both episode evidence IDs and canonical source-record IDs. The five adjacent/contextual records have empty `evidence_ids` and `source_record_ids`, despite their exact span provenance. They can support extraction/control analyses, but they are not yet evidence-chain-complete references.

## 4. How to interpret the existing baseline

The current proposition-level rule baseline has 16 adjudicated propositions, 12 system candidates, 11 exact matches, one false positive and five false negatives (precision 91.7%, recall 68.8%, F1 78.6%). Normative-force accuracy on matched spans is only 36.4%.

These figures are a small purposive development diagnostic across HTTP-003 and HTTP-004, not a result for the five-case portfolio. The gold mix includes adjacent/contextual propositions; the HTTP-003 examples also include successive versions of the same evolving text. The next comparison must therefore report focal versus ancillary/context-inherited performance and episode-level results separately.

The seven-row `normative_propositions.jsonl` file is a separate machine-candidate seed fixture (four HTTP-003 and three HTTP-004 records). It is not gold, has no negative controls, and must not be counted as seven more adjudicated references.

## 5. New exact-text review queue

Five candidate propositions are now prepared from source-verified contexts:

| Candidate | Episode | Comparison role | Why it matters |
|---|---|---|---|
| HTTP-006-REF-CAND-001 | HTTP-006 | Pre-change prohibition | Baseline scope for the If-Unmodified-Since condition |
| HTTP-006-REF-CAND-002 | HTTP-006 | PR merge prohibition | Explicit selected-representation modification-date condition |
| HTTP-006-REF-CAND-003 | HTTP-006 | Published-standard outcome | Explicit MUST-ignore rule when no modification date is available |
| HTTP-007-REF-CAND-001 | HTTP-007 | PR-base list item | Status-code-understanding item under an enclosing MUST-NOT list |
| HTTP-007-REF-CAND-002 | HTTP-007 | PR-head/merge list item | Conditional must-understand / 206 / 304 formulation under the same enclosing prohibition |

Each queue record preserves the exact source span, commit/version locator, blob SHA where available, evidence IDs, proposed semantic structure, and specific adjudication questions. The two HTTP-007 items deliberately preserve the enclosing `MUST-NOT` context: the bullet itself has no standalone modal token, but inherits its force from the list-opening prohibition.

**None of these five candidates is gold.** They are marked `pending_researcher_review_not_gold` and must be ratified before being moved into the adjudicated proposition dataset.

## 6. Negative-control reference: HTTP-010

HTTP-010 now has an explicit machine-readable reference specification:

- The `WWW-Authenticate = #challenge` grammar is unchanged in PR base, head and merge.
- The server `MUST`, server `MAY`, and proxy `MUST NOT` requirements are unchanged.
- The informative interoperability warning is added in the head and retained in the merge and RFC 9110.
- Expected output: **no focal normative-rule delta; an informative/documentary delta is present.**

This is a necessary false-positive test. A framework must not classify every new sentence or Changes-section entry as a new normative requirement.

## 7. Repository consistency repair

The HTTP-006 `episode.json` still described its 16-unit annotation batch as pending even though the A/B submissions, first-pass agreement report and researcher-adjudicated exports had been completed. That stale status is corrected in this audit commit. The change record itself remains labelled as a candidate lineage because the mapping from the issue author's 412 proposal to the final published wording should not be overclaimed.

## 8. What is required before end-to-end scoring

1. Researcher-review the five queued HTTP-006/HTTP-007 candidates; only ratified records become adjudicated proposition references.
2. Build the three unchanged HTTP-010 normative proposition pairs (base/head/merge) and retain the informative warning as a separate documentary delta.
3. Confirm the provisional focality classification of the existing 16 propositions.
4. Attach evidence IDs and source-record IDs to any retained ancillary/contextual proposition references or explicitly exclude them from evidence-chain scoring.
5. Create a claim-to-proposition-to-version-to-source crosswalk for all five cases, with unsupported and unresolved links represented rather than guessed.

Only then should we calculate a full end-to-end evidence-chain score. This audit is the reference-set map and queue, not yet that score.

## HTTP-006 calibration draft

The HTTP-006 proposition representation has been analysed in a separate researcher-review draft: [proposition graph analysis](../corpus/experiments/proposition_reference_audit_v1/http006_proposition_adjudication_analysis_v1.md) and [machine-readable proposition graph](../corpus/experiments/proposition_reference_audit_v1/http006_proposition_graph_draft_v1.json). The draft distinguishes the focal applicability condition from companion obligations, a temporarily implemented then withdrawn unsafe-method limitation, the intermediate field-name mismatch, and the later RFC MUST-ignore formulation. It does not promote any candidate to gold.

## 9. Reproducibility files

- [Machine-readable coverage audit](../corpus/experiments/proposition_reference_audit_v1/coverage.json)
- [Provisional proposition focality crosswalk](../corpus/experiments/proposition_reference_audit_v1/proposition_scope_crosswalk_v1.jsonl)
- [Five-record researcher review queue](../corpus/experiments/proposition_reference_audit_v1/candidate_review_queue_v1.jsonl)
- [HTTP-010 negative-control reference](../corpus/experiments/proposition_reference_audit_v1/negative_control_reference_v1.json)
- [Experiment README](../corpus/experiments/proposition_reference_audit_v1/README.md)

Input blob SHAs and exact version-context references are recorded in `coverage.json`. The candidates and focality labels remain provisional until researcher review.
