> **Historical snapshot notice (2027-01-01):** this v1 design is retained for research history and should not be used as the current status record. It predates the final HTTP-010 proposition ratification, the complete five-case claim-to-proposition/source crosswalks, and the 82-row v6 proposition reference. The current protocol and machine-readable evaluation plan are in [multi_case_evaluation_design_v2.md](multi_case_evaluation_design_v2.md) and [evaluation_plan_v1.json](../corpus/experiments/cross_case_evaluation_v1/evaluation_plan_v1.json).

# Multi-case evaluation design v1

**Status:** working research design informed by completed source inspections. This is not a preregistration: the cases were selected and analysed iteratively. The design makes the current sampling logic and its limits explicit before any pooled performance claims are made.

## 1. Why the study needs contrastive cases

The research question is whether an evidence-grounded computational framework can reconstruct how normative requirements evolve across distributed discussion and document histories. A convincing pilot cannot consist only of examples where a clear modal keyword changes and a PR merges. It must include cases that stress different failure modes:

- scope changes where the modal token remains constant;
- changes where proposals are contested, withdrawn or reformulated;
- non-monotonic branch histories and merge effects;
- informative/documentary additions that do not alter normative requirements.

The current set is a purposive contrastive sample from the HTTP Core repository. It is not a random sample of all IETF activity.

## 2. Case portfolio

| Episode | Analytical role | Text-bearing units | Exact version contexts | Annotation status |
|---|---|---:|---:|---|
| HTTP-007 | Positive, discourse-rich anchor: status-code understanding scope narrowed | 41 | 3 | 41 discourse units dual annotated; five focal proposition references researcher-ratified across five versions |
| HTTP-006 | Positive discourse-rich contrast: If-Unmodified-Since applicability when no modification date exists | 16 | 11 | Dual annotated; researcher-led, AI-assisted adjudication complete |
| HTTP-004 | Positive scope-generalisation case: HTTP/HTTPS URI recommendation generalised to URI-bearing protocol elements, with `RECOMMENDED` retained | 20 | 8 | Dual annotated; researcher-led, AI-assisted adjudication complete |
| HTTP-010 | Negative control for normative-rule-change detection: informative warning added, grammar and BCP 14 obligations unchanged | 37 | 3 | Dual annotated; researcher-led, AI-assisted adjudication complete |
| HTTP-003 | Sparse-discourse version-history stress case: non-monotonic `MAY → can → MAY → can` trajectory | 4 | 9 | Not included in discourse-reliability sample |

The four discourse-rich cases contain 114 contributions, and all 114 now have completed independent A/B annotation and researcher-led, AI-assisted adjudication: HTTP-007 (41), HTTP-006 (16), HTTP-004 (20) and HTTP-010 (37). HTTP-003 adds a further four text-bearing records but is intentionally not counted as a discourse-reliability case because its captured discussion is too sparse.

Across the five cases, 39 source-context excerpts are now represented: 37 immutable commit-pinned version-context rows plus two published-standard text excerpts (the RFC 7234 predecessor for HTTP-007 and the RFC 9110 outcome for HTTP-010). The RFC 9111 outcome is represented in the contextual-force candidate record using RFC Editor HTML line references; it is not counted as a separate version-context JSONL row.

## 3. What each case tests

**HTTP-007 — explicit proposal-to-document reconstruction.** This is the anchor case. It contains an explicit proposal, explicit discussion of normative impact, rationales for the 206/304 exception and a verified PR-base/head/merge change. It tests whether discourse functions can be connected to the exact final rule.

**HTTP-006 — competing proposals and revision.** The initial unsafe-method restriction is challenged and withdrawn. An intermediate no-date sentence is added and later removed as redundant. The final RFC's explicit MUST-ignore formulation is related to, but not verbatim identical with, the PR's conditional text. This tests proposal tracking, retraction, condition/scope modelling and honest handling of non-identical draft/final formulations.

**HTTP-004 — same modal, changed scope.** The uppercase `RECOMMENDED` surface is retained while separate HTTP and HTTPS scheme recommendations are replaced by one recommendation for URI lengths in protocol elements. This tests whether the framework can detect meaningful semantic scope changes without relying on modal-token substitutions.

**HTTP-010 — informative-only negative control.** The PR adds an interoperability warning and change-log entry, but the `WWW-Authenticate = #challenge` grammar and the existing BCP 14 MUST/MAY/MUST NOT requirements remain unchanged. This tests whether the framework falsely labels every addition to a specification as a normative rule change. It is a negative case for normative-rule change, not a case with no documentary change.

**HTTP-003 — version-history stress test.** A two-parent merge reintroduces `MAY` after an earlier change to prose `can`; a later review revision changes it back. The sequence tests commit ancestry and non-monotonicity. The exact normative equivalence of lower-case `can` to BCP 14 `MAY` is deliberately left unresolved. This case is not used to estimate discourse classification agreement.

## 4. Annotation protocol and completed annotation set

For each discourse-rich case, two annotators independently labelled the same text-bearing units. Preserve the A/B submissions without modification. First-pass agreement was computed and frozen before adjudication, by episode and by annotation dimension:

- raw agreement and Cohen's `κ` for nominal labels;
- weighted `κ` for ordinal confidence;
- category prevalence and confusion matrices;
- exact target-span agreement and span-selection asymmetry.

Do not pool all 114 contributions into a single agreement statistic without also reporting episode-specific results. The cases differ in discourse density and topic. An aggregate may conceal a weak dimension or a case-specific codebook problem.

After first-pass metrics were frozen, researcher-led, AI-assisted adjudication was conducted for all four discourse-rich cases. Do not describe that adjudication as an independent third annotator or independent consensus. Original A/B labels remain intact and separate from the final reference layer.

**Current annotation status:** all 114 contributions across the four discourse-rich cases have independent first-pass A/B labels, episode-specific agreement reports and researcher-led, AI-assisted adjudication exports. The original A/B labels remain separate and unchanged. These adjudications are not independent third-annotator passes. All case files are under each episode's `annotation_batches/<episode>-discourse-v1/` folder.

**Completed cross-case first-pass analysis:** the 114 original A/B pairs have now been analysed together, with episode-specific results preserved. Pooled nominal/weighted Cohen's κ ranges from 0.804 for primary discourse move to 0.373 for reply relation; confidence has 89.5% raw agreement but only 0.202 weighted κ. The case-level results show meaningful heterogeneity. The analysis also identifies 22 schema-invalid `clarifies` cells in `relation_to_change` across 17 units and a consistent target-span selection asymmetry (17 A-only selections, 0 B-only). Original labels remain untouched. See [cross-case annotation analysis](cross_case_annotation_analysis_v1.md), the [machine-readable summary](../corpus/experiments/discourse_annotation_cross_case_v1/summary.json), and the [98-row disagreement inventory](../corpus/experiments/discourse_annotation_cross_case_v1/disagreement_inventory_v1.jsonl).

## 5. Evaluation architecture

The framework should be evaluated as several linked tasks rather than one opaque end-to-end score.

| Evaluation layer | Core question | Possible measures |
|---|---|---|
| Source retrieval and provenance | Did the system retrieve the right source and preserve exact locators? | source coverage, exact link resolution, missing/unsupported evidence rate |
| Discourse reconstruction | Did it identify proposals, rationale, objections, clarifications and decisions? | per-label precision/recall/F1, macro-F1, κ against human labels |
| Version lineage | Did it recover the correct versions, ancestry and order? | exact revision identification, edge precision/recall/F1, chronology validity |
| Normative proposition extraction | Did it recover the correct version-specific span and modal surface? | exact/relaxed span precision/recall/F1; modal encoding accuracy |
| Semantic interpretation | Did it recover actor, action, object, scope, condition, polarity and exception? | field-level precision/recall/F1; informative coverage; confusion matrices |
| Discourse-to-text linkage | Did it connect the right argument or decision to the corresponding document delta? | evidence-link precision/recall, traceability and adjudicated completeness |
| End-to-end reconstruction | Is each claim supported by a verifiable chain from discussion to versioned outcome? | claim coverage, unsupported-claim rate, missing-link rate, calibrated abstention |

A change in normative applicability can occur without a modal-token change. A modal token can also change in wording while its deontic equivalence remains uncertain. Therefore, normative force, scope, semantic dimensions and surface form must be evaluated separately.

For negative controls, report the false-positive rate for normative-change classification alongside recall on positive cases. HTTP-010 is particularly important here: a method that treats any added explanatory paragraph or change-note entry as a normative change should fail this test.

## 6. Method comparison and data leakage

The existing shared extraction protocol remains in force:

- The deterministic cue baseline is implemented and has diagnostic pilot results.
- A conventional NLP comparator is not yet implemented.
- The structured LLM runner is implemented, but no real model inference has been run and there is no live LLM score.

The current pilot is not large enough for a credible supervised train/test split. Do not randomly split utterances or adjacent version snapshots: that leaks topic, thread, document wording and near-identical text across train and test. When a larger labelled corpus exists, hold out whole episodes (and, where feasible, entire later documents or repositories) from system development.

For any actual method comparison, use the same frozen source windows, schemas, one-to-one matching rules and evaluation code. Record malformed or rejected outputs in the denominator. Model output must not receive gold IDs, source sampling strata or researcher-only lineage keys.

## 7. What would make the study stronger still?

The present portfolio is a substantially better exploratory design than the original positive-only set: three positive cases with different change structures, one informative-only negative control, and one sparse but difficult version-history case. It still tests only one working group and one repository.

The frozen cross-case discourse-annotation analysis is complete. It shows that primary discourse-move labels are the most reproducible dimension, while reply relations, confidence judgements and target-span inclusion need caution; it also records the exact case-level variation and schema-boundary problems. The cross-case proposition-reference audit now has a cumulative v3 file with 34 researcher-ratified proposition records: the frozen 16-record HTTP-003/HTTP-004 v1 pilot, 13 HTTP-006 propositions across five requirement families, and five HTTP-007 propositions for the focal status-understanding family. The HTTP-006 references preserve the baseline, temporary unsafe-method-only revision, final PR merge and published RFC 9110 no-date outcome, with separate companion MUST-evaluate, MUST-respond and validator clauses. HTTP-007 now preserves five version states from RFC 7234 through the PR base/head/merge to RFC 9111, with inherited MUST-NOT force, exact target list-item spans, full list context, version-specific conjunction/disjunction structure, five researcher decisions and four relation edges. The 34-row set still does not include HTTP-010 proposition-level references for its unchanged normative rules; that is the next reference task. The original focality split for the 16-record v1 set and some evidence-link gaps also remain unresolved. The 34-row cumulative set is not a complete five-case proposition benchmark. Before end-to-end scoring, complete the HTTP-010 unchanged-rule references and the claim-to-proposition-to-version-to-source crosswalks, and resolve the remaining original v1 focality/provenance classifications. The audit is documented in [cross-case proposition reference audit](cross_case_proposition_reference_audit_v1.md), with machine-readable coverage and candidate files under `corpus/experiments/proposition_reference_audit_v1/`. Once those references are ratified and linked to claims, we can evaluate source retrieval, proposition extraction, semantic fields, version alignment and discussion-to-document linkage as separate tasks before reporting any end-to-end score. The discourse labels support the deliberation component but do not substitute for proposition-level or evidence-chain references. After this within-HTTP Core evaluation, the most valuable external-validity step would be **one carefully selected case from a second standards community or repository**, chosen with the same screening rules and source-coverage audit. Do not add a large number of extra HTTP episodes merely to inflate N.

The required size for a broader claim should be informed by the observed prevalence of labels, desired confidence intervals and available annotator capacity. Until that is calculated, avoid arbitrary claims that a particular number of examples is statistically sufficient.

## 8. Claims the current evidence does and does not support

**Supported now:** the framework's source/version data model can represent several distinct kinds of HTTP Core evolution; exact base/head/merge and published-standard excerpts are available for the five selected cases; all four discourse-rich cases have completed dual annotation and researcher-led, AI-assisted adjudication for 114 units in total; the negative control shows how an informative-only change can be distinguished from a normative-rule change.

**Not supported yet:** population-level reliability across IETF; generalisation to other standards communities; model-performance claims on HTTP-006/004/010; a live LLM-vs-baseline comparison; semantic equivalence of HTTP-003's lower-case `can` and BCP 14 `MAY`; or the claim that merge/approval alone proves formal consensus.

## Reproducibility

The machine-readable case selection matrix is `normative_change_lab/corpus/case_selection_matrix_v1.json`. Each episode directory contains its own source snapshots, evidence, claims, exact version contexts, analysis and (where prepared) annotation packets. This design file should be updated only when a new episode is included, excluded or reclassified, with the reason recorded.


**HTTP-007 list-context refinement:** a published predecessor checkpoint from RFC 7234 §3 is now included before the PR-base/head/merge and RFC 9111 states. This matters because the earlier standard has six, not seven, top-level conditions; its method condition is internally conjunctive and its final cacheability condition contains six alternatives. These structural differences must be evaluated per version, while the focal status-understanding condition remains a distinct proposition-family thread.


**HTTP-007 adjudication status:** all five inherited-force candidates have been researcher-ratified. See the [34-record v3 cumulative reference set](../corpus/annotations/adjudicated_propositions_v3.jsonl), [HTTP-007 source provenance](../corpus/annotations/http007_adjudicated_source_provenance_v1.jsonl), [four relation edges](../corpus/annotations/http007_proposition_relations_v1.jsonl), and [five researcher decisions](../corpus/annotations/http007_researcher_decisions_v1.jsonl). No new model performance results are claimed.


**Reference-set status (2027-01-01):** cumulative v3 contains 34 researcher-ratified proposition records across HTTP-003, HTTP-004, HTTP-006 and HTTP-007. The five HTTP-007 inherited-force references cover one focal requirement family over RFC 7234, PR base, PR head, merge result and RFC 9111. HTTP-010 proposition-level unchanged-rule references remain the principal missing case for the five-case evaluation.


**HTTP-010 negative-control reference status (2027-01-01):** twelve version-specific unchanged-rule candidates have been assembled for three BCP 14 requirement families across the PR base, PR head, merge result and RFC 9110 §11.6.1. All twelve are pending researcher review, not gold. The grammar production is a separate syntactic comparison and the informative interoperability warning is a separate documentary-change record. The 34-record cumulative proposition gold v3 remains unchanged; HTTP-010 still has zero adjudicated proposition records. See [the HTTP-010 review brief](http010_proposition_reference_review_v1.md) and its candidate, grammar-comparison and documentary-change files.
