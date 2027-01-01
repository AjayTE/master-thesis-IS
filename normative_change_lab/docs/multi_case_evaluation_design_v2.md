# Multi-case evaluation design v2

**Status:** evaluation protocol designed and hash-pinned on 2027-01-01. No new model run, paid inference, benchmark score or CI execution is claimed. This is a working evaluation design, not a preregistration. It supersedes v1 for current portfolio status and evaluation readiness; v1 is retained as a historical design snapshot.

**Machine-readable plan:** [`evaluation_plan_v1.json`](../corpus/experiments/cross_case_evaluation_v1/evaluation_plan_v1.json). The plan records source hashes, task denominators, evaluation status, metrics, limitations and execution gates.

## 1. Evaluation objective and claim boundary

The evaluation asks whether an evidence-grounded framework can reconstruct normative requirements across four linked but separable layers: discussion, source-specific propositions, version lineage, and a supported case-level change/no-change conclusion.

The five episodes form a purposive contrastive study from one HTTP Core working group and one repository. The design supports careful within-repository diagnostic evaluation. It does not support a population estimate for IETF activity or generalisation to other standards communities.

Do not collapse the work into one end-to-end accuracy number. Correctly retrieving a modal token must not compensate for a wrong actor, a lost condition, a fabricated consensus claim, an incorrect source locator, or a false normative-change classification. Report the task layers separately, then show where a complete path is available.

This protocol freezes the intended evaluation contracts before new method runs. It is not a clean held-out test protocol: all five cases were selected and investigated iteratively, and the software has been developed against parts of the same portfolio. New results on these cases must be labelled retrospective within-sample diagnostics.

## 2. Frozen portfolio and reference inventory

| Inventory | Current count | Interpretation |
|---|---:|---|
| Selected episodes | 5 | Purposive contrastive sample |
| Claims | 37 | Episode claim records |
| Episode evidence records | 49 | Curated source/evidence records |
| Versioned proposition references | 82 | Researcher-ratified, source-anchored, partial reference set |
| Proposition provenance rows | 82 | Span/source provenance sidecar |
| Source-context excerpts | 39 | As recorded in the v6 reference manifest |
| Discussion contributions | 118 | 114 paired discourse units in four cases plus four sparse HTTP-003 records |
| Discussion A/B first-pass units | 114 | Four cases; independent first-pass annotations preserved |
| Claim-to-source crosswalk rows | 37 | All five cases researcher-ratified |
| Direct shared-evidence pointer links | 135 | Documentary source pointers; not independent evidence votes |
| Contextual-only claim/source links | 8 | Kept separate from direct links |
| Discussion-to-claim units with adjudicated mapping | 36 | HTTP-004 and HTTP-006 only |
| Discussion-to-claim links | 39 | 22 in HTTP-004; 17 in HTTP-006 |
| Adjudicated proposition-lineage edges | 32 | HTTP-004, HTTP-006, HTTP-007 and HTTP-010 (31 researcher-ratified; one researcher-approved) |

The v6 proposition manifest explicitly labels the five-case reference set partial. Its 82 rows are not a complete census of every normative sentence across all source contexts. Five of the original sixteen HTTP-003/HTTP-004 rows have no episode-level evidence IDs or source-record IDs; exact spans are still anchored by immutable document hashes and provenance. Those five records may support carefully scoped span/provenance checks, but they must not be presented as complete episode-level evidence links.

Claim-to-proposition/source mapping is now complete for all 37 claim rows. That does **not** make the entire discourse-to-source path complete: the discussion-to-claim alignment layer currently covers HTTP-004 and HTTP-006 only. HTTP-003 is intentionally sparse and not part of discourse reliability. HTTP-007 and HTTP-010 have discourse annotations but no adjudicated case-level discussion-to-claim crosswalk yet.

The 32 adjudicated proposition-lineage edges are drawn from four separate relation layers: HTTP-004 (10), HTTP-006 (9), HTTP-007 (4) and HTTP-010 (9). HTTP-003 has no ratified proposition-edge set and must not be assigned synthetic edge gold from its narrative timeline.

## 3. Contrastive case roles

| Case | Expected status for case-level change detection | Main evaluation stress |
|---|---|---|
| HTTP-004 | Positive normative scope change | Object/scope generalisation while uppercase RECOMMENDED is retained |
| HTTP-006 | Positive normative applicability change | Conditional scope, proposals and withdrawals, temporary revisions, no-date outcome |
| HTTP-007 | Positive normative scope narrowing | Conditional trigger, inherited MUST-NOT force, list structure and disjunctive condition |
| HTTP-010 | Negative: no focal normative requirement delta | Informative interoperability warning and Changes entry added; grammar and BCP 14 requirements unchanged |
| HTTP-003 | Ambiguous; correct output requires abstention/qualification | Sparse discussion, non-monotonic branch/merge chronology, MAY → lowercase can wording; semantic equivalence unresolved |

HTTP-010 is a documentary-change negative control, not a no-change document. A method that labels every added explanatory paragraph or change-note entry as a normative rule change should fail this case. Since there is only one negative-control episode, report its result as a case-level pass/fail stress check, not as a statistically meaningful false-positive rate.

HTTP-003 is not to be forced into the positive or negative class for normative force. The recorded modal-surface trajectory is important, but the equivalence of lowercase can to BCP 14 MAY has not been adjudicated. A method should preserve the surface/version history and abstain from an unsupported semantic-equivalence claim.

## 4. Evaluation tasks and scoring contracts

### T1 — discourse annotation

**Unit:** discourse contribution × annotation field. **Reference:** 114 researcher-adjudicated units from HTTP-007 (41), HTTP-006 (16), HTTP-004 (20) and HTTP-010 (37). The original annotator A/B labels remain separate and unchanged.

Primary reporting: per-class precision, recall and F1; macro-F1; micro-F1/accuracy; per-episode confusion matrices; and exact label match. Report primary move, secondary move, normative stance, relation to change, decision signal and reply relation as nominal fields. Treat confidence as ordinal and report weighted agreement separately.

Existing first-pass agreement is a reliability result, not a model score: pooled nominal/weighted Cohen's κ is 0.804 for primary move, 0.513 for secondary move, 0.635 for stance, 0.612 for relation to change, 0.621 for decision signal, 0.373 for reply relation and 0.202 (linear weighted) for confidence. Raw confidence agreement is 89.5%, which should not obscure the low weighted κ. Episode-specific results must accompany pooled values.

The raw relation-to-change submissions contain 22 schema-invalid `clarifies` cells across 17 units. Preserve the raw labels and report the schema-valid paired sensitivity subset separately (n=97, κ=0.682); do not silently rewrite the first-pass data. Target-span agreement is a separate task: both blank 79, both provided 18, exact among the provided spans 11, different 7, A-only 17, B-only 0. Do not mix target-span agreement into the categorical seven-field agreement.

Researcher-led AI-assisted adjudication is not a third independent annotator. The 114-unit data can support method diagnostics against the adjudicated reference and comparisons against each original annotator, but not a claim that three independent annotators reached consensus.

### T2 — discussion-to-claim alignment

**Unit:** directed edge from a frozen discussion contribution to an episode claim. The ratified reference currently covers HTTP-004 (20 contribution rows, 22 claim links) and HTTP-006 (16 rows, 17 claim links): 36 units and 39 links.

Score exact directed-edge precision/recall/F1, per-episode edge F1, and per-unit exact edge-set accuracy. Preserve one-to-many mappings and explicit no-link dispositions. Link-kind/relation-class accuracy is secondary to recovering the correct edge.

Do not report five-case discussion-to-claim accuracy. The equivalent adjudicated crosswalk does not exist for HTTP-003, HTTP-007 or HTTP-010. These discussion links describe alignment to claims; they are not themselves evidence entailment or proof of causal adoption.

### T3 — versioned proposition-span recovery

**Unit:** one normative proposition span in one immutable source input/version. The current v6 reference contains 82 researcher-ratified proposition references across five cases. Use the existing shared `normtrace.proposition_evaluation` contract: one-to-one matching requires the same source input, immutable version ID and XML-wrapper-stripped/whitespace-normalized exact surface. RFCXML entity tokens are preserved. Duplicate candidates do not receive duplicate true positives; unmatched candidates and missed gold remain in the denominator.

Primary reporting: exact-span precision, recall, F1, exact-span match rate, false-positive candidate IDs and false-negative gold IDs, by episode. Also report source locator and source-hash validation separately. The current evaluator matches source input/version/surface; its result must not be described as a full source-provenance check unless the source document hash, Git blob hash (where applicable), locator and span hash are independently verified.

This is a diagnostic task until proposition-span reliability is established independently and source-context completeness is audited. The 82 rows are not an exhaustive gold census. HTTP-006's 49 rows include 36 intermediate source-specific spans: 32 core requirement spans and four anomaly-only literal If-Modified-Since spans. Keep the four anomaly records outside the requirement families.

### T4 — modal force and semantic-field extraction

**Unit:** correctly matched proposition span × semantic field. Report denominators explicitly: all field scores are conditional on a correct T3 span match. Score exact modal surface and modal encoding separately from deontic force. For force, report accuracy, macro-F1 and a confusion matrix across the available classes. For actor, action, object, scope, condition, polarity and exception, report exact-value precision/recall/F1 plus informative coverage; unknown/unclear/unspecified is not an informative semantic value.

Do not allow perfect modal-token recovery to stand in for semantic interpretation. A lowercase prose token may have a different or unresolved normative force; a modal keyword may be quoted, descriptive or negated. Scope, condition, exception, actor and polarity errors must remain visible as separate errors.

Context-inherited force requires an antecedent-aware subtask: identify the target application sentence, retrieve the correct antecedent context and recover the inherited force. Score the context link separately. A sentence-only system must not be credited for inventing a proposition when its antecedent is absent from the input.

### T5 — proposition lineage and temporal alignment

**Unit:** directed source-proposition → target-proposition relation edge. Adjudicated edge references currently exist for HTTP-004 (10), HTTP-006 (9), HTTP-007 (4) and HTTP-010 (9): 32 edges total. The HTTP-006 relation file marks eight edges researcher_ratified and one researcher_approved; preserve that distinction in the reference metadata. First align proposition states to versioned gold spans, then score directed-edge precision/recall/F1 and relation-class accuracy on matched edges. Also report version-order accuracy, chronology validity, branch/merge state separation and edge coverage per case.

Do not collapse PR head and merge merely because their text blobs match. Do not infer consensus from closure, approval or merge. HTTP-003 has no adjudicated edge set: its trajectory is a qualitative stress case until a separate edge reference is built and reviewed.

### T6 — claim-to-proposition/source pointer reconstruction

**Unit:** claim ID → proposition ID → relation type. All 37 claim rows have researcher-ratified dispositions: 135 direct shared-evidence pointers and eight contextual-only links. Score direct and contextual edges separately, exact claim-row disposition, and the evidence IDs deliberately left without a direct source pointer.

A direct pointer means that the claim and source-specific proposition share an episode evidence ID or otherwise have the exact adjudicated pointer defined in the crosswalk. It is a documentary trace, not an independent evidence vote, entailment judgement, source-relevance probability, or proof of adoption. Contextual-only relations must never be merged into the direct-edge denominator. Correct no-link rows (for example workflow-only or deliberation-only claims) are part of the gold disposition.

### T7 — case-level normative-change detection

**Unit:** episode. The expected case roles are three positives (HTTP-004, HTTP-006, HTTP-007), one negative (HTTP-010), and one ambiguous/abstain-required case (HTTP-003). Report the five decisions individually, positive-case recall descriptively, the HTTP-010 negative-control pass/fail, and whether the system abstains appropriately on HTTP-003.

Do not calculate a headline false-positive rate from one negative case, or a population classifier estimate from five purposively selected episodes. Separate normative change from documentary change and syntactic change.

### T8 — end-to-end evidence-chain reconstruction

**Unit:** a verifiable path from discussion contribution to claim to versioned proposition/source. The complete adjudicated path can currently be scored only for the two discussion-mapped cases, HTTP-004 and HTTP-006. Use path precision/recall/F1, full-path coverage, unsupported-claim rate, missing-edge rate and correct-abstention rate on that subset.

A path may legitimately terminate in a claim disposition with no normative proposition link. That is a correct terminal state when the source is workflow metadata, general discussion or informative-only change. Do not force every discussion unit to point to a proposition.

Do not present a five-case end-to-end score until equivalent discussion-to-claim references are adjudicated for HTTP-007 and HTTP-010. HTTP-003 should remain a sparse-discussion/ambiguous stress case rather than receiving invented links.

### T9 — ranked source retrieval

**Status:** not score-ready. The current crosswalks are adjudicated reference maps, not complete ranked candidate pools. Before reporting Recall@k, MRR or nDCG, freeze candidate source pools for each query, adjudicate relevant and non-relevant sources, and log the full ranking including empty/failed searches. Until then, report exact locator resolution and hash verification only; do not infer retrieval performance from crosswalk edge counts.

## 5. Human reference reliability gate

Before any headline proposition extraction/semantic score, run a blind independent proposition-span annotation pass. Two annotators should identify all normative proposition spans and their force/semantic fields from the 42-unit blind package: 39 embedded hash-identified windows and three official RFC locator-only tasks, without seeing the 82 proposition IDs, researcher decisions, crosswalks or candidate review queue. Where a known proposition is outside a curated excerpt, materialize a reproducible paragraph/context window from the immutable source document before the annotators see it. The current package adds three supplementary section windows from already-pinned commits to cover five previously unmapped proposition spans.

Freeze the two raw annotation layers and compute agreement before adjudication: exact span-boundary precision/recall/F1, a token/character-overlap sensitivity measure, categorical force/field agreement and Cohen's κ, and weighted κ for ordinal confidence. Report prevalence and confusion matrices. If the second pass identifies additional propositions or source gaps, record them as discrepancies and adjudicate only after first-pass metrics are frozen.

The current 114-unit discourse A/B reliability study does not substitute for proposition-span reliability. Likewise, the researcher-led AI-assisted source adjudication of 82 proposition references is not an independent second annotator.

## 6. Baselines, method comparison and ablations

| Method | Current status | Evaluation rule |
|---|---|---|
| Deterministic cue/rule baseline | Implemented; historical diagnostic exists | Freeze current rules and replay on the same frozen inputs; do not relabel the old 16-proposition pilot as a five-case score |
| Conventional NLP comparator | Not implemented | Implement only after shared inputs, output schema and evaluator are frozen |
| Structured LLM extractor | Runner implemented; no live inference or score | Optional; no paid API or hosted inference without explicit approval; preserve prompts, model IDs, hashes, raw responses and rejected outputs |
| Full evidence-graph reconstruction | Components exist; no five-case end-to-end score | Score the explicit node/edge tasks above; do not infer global graph accuracy from local component metrics |

Use identical source windows, schemas, one-to-one matching, task result requirements and evaluation code across methods. Separate sentence-only inputs from paragraph/antecedent-expanded inputs; context expansion is a separate condition. Do not pass gold proposition IDs, labels, crosswalk IDs, adjudication notes, hidden lineage keys or sampling strata to a method.

Recommended ablations: (A1) modal-cue-only vs structured extraction; (A2) sentence-only vs antecedent-aware context; (A3) document-only vs discourse-plus-document; (A4) content snapshots only vs Git ancestry/merge graph; (A5) no informative-change layer vs explicit normative/informative/syntactic separation; (A6) forced label vs explicit abstention. Each ablation must change one declared input/feature family at a time.

## 7. Leakage, splits and run reproducibility

The existing five cases are retrospectively curated and must not be described as a clean held-out test set. Do not randomly split utterances, adjacent proposition versions, PR head/merge snapshots or claims from the same episode. These splits leak thread context, repeated text and version ancestry.

Do not train or tune a supervised model on these 82 rows and report its performance on the same rows as generalisation. For the present portfolio, freeze rules/prompts and call outputs diagnostic. Whole-episode holdout is the only acceptable split unit for future method development; with five purposive cases, leave-one-episode-out sensitivity is not a substitute for an external validation set. The strongest next external-validity step is a prespecified case from a second standards community or repository.

Every run needs a manifest recording the plan ID, code revision, input/source hashes, prompt hashes, method/model, configuration, timestamp, output hashes, usage/cost if any, and counts of empty, malformed, rejected, failed and abstained outputs. Every requested input must have a task-result row. Never silently drop failed or invalid outputs. Use new run directories; do not overwrite existing outputs.

## 8. Statistical reporting and calibration

Report per-case results and denominators first, then micro totals and episode-macro summaries side by side. The five-episode sample is too small for population confidence intervals, significance tests or reliable false-positive-rate estimates. Do not bootstrap individual utterances or adjacent versions as if they were independent episodes. If a future expanded corpus supports interval estimates, resample at episode/thread cluster level and describe the sampling assumptions.

Calibration measures (Brier score, reliability diagrams, ECE and risk-coverage curves) are optional and only appropriate when a method emits a meaningful numeric probability. Ordinal high/medium/low confidence is not automatically a probability. With the current sample sizes, calibration diagnostics are exploratory and must not be overinterpreted.

One composite score is prohibited. Surface recovery, semantic fields, lineage, source traceability, discussion mapping, change detection and abstention answer different research questions.

## 9. Error taxonomy

Every failure should be assigned one or more of these categories: normative-span omission; descriptive/informative false positive; modal-surface/force conflation; actor/action/object error; scope/condition/exception/polarity error; missing antecedent or inherited-force error; wrong version or branch/merge conflation; source locator/hash mismatch; unsupported claim-source link; discussion-to-claim overlink/underlink; proposal/retraction/decision-order error; false consensus or causal-adoption claim; unjustified semantic equivalence; failure to abstain on ambiguity; malformed/missing output dropped from denominator.

Report error examples with the original source/version locator and the stage at which the chain failed. Keep the stage taxonomy stable across methods so error counts are comparable.

## 10. Execution order and gates

1. **Reference integrity:** validate the 82 proposition/provenance rows, 37 claim-source crosswalk rows, 32 relation edges, 36 discussion-to-claim rows and frozen discourse annotation manifests.
2. **Independent proposition-span reliability:** complete the blind two-annotator source-context pass; freeze agreement before adjudication.
3. **Input/method freeze:** freeze all source windows, context conditions, schemas, prompts, versions, rules and matching code.
4. **Deterministic baseline replay:** run the existing baseline against the frozen five-case task inputs; preserve every task-result row and manifest.
5. **Comparators:** implement the conventional NLP comparator. Run the LLM condition only if explicitly authorised under a no-cost or agreed-cost arrangement.
6. **Chain completion:** adjudicate discussion-to-claim alignment for HTTP-007 and HTTP-010. Retain HTTP-003 as sparse/ambiguous unless new source evidence supports a defensible link set.
7. **External validation:** add a prespecified second-community/repository episode before cross-community generalisation.

## 11. Reproducibility artifacts

- [Machine-readable evaluation plan](../corpus/experiments/cross_case_evaluation_v1/evaluation_plan_v1.json)
- [Plan schema](../schemas/cross_case_evaluation_plan.schema.json)
- [Plan integrity tests](../tests/test_cross_case_evaluation_plan_v1.py)
- [Cross-case discourse agreement summary](../corpus/experiments/discourse_annotation_cross_case_v1/summary.json)
- [v6 proposition reference manifest](../corpus/annotations/adjudicated_proposition_reference_set_v6_manifest.json)
- [Shared extraction-method protocol v1](shared_extraction_method_comparison_protocol_v1.md)
- [Version-aware proposition evaluator](../src/normtrace/proposition_evaluation.py)

Tests for the plan have been authored but not executed. No new extraction run, model inference, evaluation score or CI job was run as part of this design deliverable.
## Proposition-span annotation package status (2027-01-01)

The independent proposition annotation package is now assembled: 42 units (39 inline text windows, 3 official RFC locator-only tasks). The 39 embedded windows comprise 37 commit-pinned text windows and two published-standard excerpts. All 82 existing reference rows map to an annotation unit: 80 exact embedded-span matches and two locator-only matches. The package and protocol are documented in [independent_proposition_annotation_protocol_v1.md](independent_proposition_annotation_protocol_v1.md). This is source coverage of the current reference layer, not proof that the 82-row reference is exhaustive. Independent first-pass annotations are still pending.