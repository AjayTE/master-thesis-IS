# NormTrace-Evo — research plan v1.1

**Version:** 1.1  
**Date:** 2027-01-02  
**Status:** restored core research framing and clarified the reusable-backbone programme  
**Applies to:** research/normtrace-evo-backbone

This version restores the original research question and its five original subquestions as the centre of the first paper. Version 1.0 is preserved at docs/archive/RESEARCH_PLAN_v1.0.md. The broader framework and follow-on directions are retained, but they no longer replace the original research problem.

## 1. Core research question — first paper

> **How reliably can an evidence-grounded computational framework reconstruct the evolution of normative requirements from distributed technical standards-development discussions and document histories?**

Working paper title:

**Reconstructing the Evolution of Normative Requirements in Technical Standards Development: Evidence Retrieval, LLM-Assisted Extraction and Temporal Reconstruction**

The first paper investigates a concrete standards-development problem. Its technical contribution should also establish a reusable computational backbone for later research in other information-intensive domains.

### Broader research programme

The longer-term ambition is to develop reusable computational methods for reconstructing how evidence-linked claims, requirements, decisions and interpretations emerge and change across distributed, heterogeneous and versioned records.

That broader ambition is the programme around the paper, not a replacement for the first paper's research question. Later applications may include digital twins, digital humanities, scientific knowledge, policy and software governance. Each application will have its own domain-specific research question and evaluation.

## 2. Original subquestions and hypotheses — retained

### RQ1 — Evidence retrieval

How well do lexical, metadata-aware and hybrid retrieval methods identify the source records needed to reconstruct a normative-change episode?

**H1 (exploratory):** Source metadata and links among issues, PRs and commits improve recall over BM25 alone, especially when wording differs between discussion and specification text.

### RQ2 — Normative proposition extraction

How accurately can rule-based and LLM-assisted methods identify normative propositions and recover actor, modal force, action, object, scope and conditions from heterogeneous standards-development records?

**H2 (exploratory):** LLM-assisted extraction may improve recall of non-canonical and context-dependent propositions over keyword rules, but may increase unsupported inference and attribution errors.

### RQ3 — Requirement evolution reconstruction

How accurately can systems align discussion propositions with document revisions and classify changes in normative force, actor, action, object, scope and conditions?

**H3 (exploratory):** Combining discussion evidence with versioned specification diffs will outperform text-diff or keyword-diff baselines on change attribution and scope/condition changes.

### RQ4 — Evidence-grounded reconstruction

To what extent can a system produce a temporally coherent reconstruction whose individual claims are supported by traceable source spans?

**H4 (exploratory):** Explicit claim-to-span verification and contradiction retrieval will reduce unsupported historical claims relative to unconstrained LLM summarisation.

### RQ5 — Robustness and transfer

How stable are extraction and reconstruction results across episodes, years, technical topics and types of normative change?

**H5 (exploratory):** Systems will perform less reliably on semantic changes without uppercase BCP 14 edits, broad/multi-issue episodes, and unresolved or contradictory discussions than on direct modal substitutions.

These hypotheses are expectations to test, not findings. Baselines, splits and evaluation rules must be frozen before final held-out evaluation.

## 3. Additional backbone questions — extensions, not replacements

The following questions extend the programme. They do not displace RQ1–RQ5.

### RQ6 — Temporal knowledge representation

How effectively can temporal knowledge graphs represent proposition identity, semantic change, lineage, branching and merging across document versions?

This is a technical extension of the shared backbone. Graph representations can support the first paper's reconstruction experiments, with graph-versus-non-graph comparisons treated as a method component rather than a new domain focus.

### RQ7 — Cross-domain transfer

To what extent can the framework transfer to other domains of institutional or technical knowledge, such as digital twins, digital humanities, policy, scientific guidelines and software governance?

This is the follow-on research direction. Each domain should be a substantive application, not merely a relabelling of the standards dataset.

## 4. Main contribution to establish

The first paper should make a substantive methodological contribution: an evidence-grounded computational framework that connects distributed discussions and versioned documents, extracts structured normative propositions, aligns them through time, reconstructs semantic changes and supports each reconstructed claim with traceable evidence.

The reusable backbone is central to the contribution. It should not be an incidental implementation detail or a standards-only pipeline with hard-coded assumptions.

The main claim to test is:

> Combining discussion evidence, versioned documents, semantic proposition alignment and explicit temporal lineage can improve the reconstruction of normative requirements over single-source, text-diff and unconstrained-summary approaches, especially for implicit, ambiguous, conflicting and branching histories.

This remains a hypothesis until the experiments have been run.

## 5. Shared computational backbone

The architecture should separate reusable infrastructure from domain-specific semantics.

### Shared infrastructure

1. **Source ingestion and versioning:** acquire documents, discussions, revisions, decisions, metadata and timestamps while preserving original identifiers and source locations.
2. **Evidence retrieval:** retrieve lexical, metadata-aware and semantic matches; preserve exact source spans and links.
3. **LLM/NLP extraction:** identify claims or propositions, actors, actions, force, scope, conditions, stance, decisions and uncertainty.
4. **Identity and alignment:** recognise the same evolving proposition or knowledge object across paraphrases, revisions and different source types.
5. **Change and event reconstruction:** represent additions, removals, strengthening, weakening, narrowing, broadening, conditioning, replacement, contradiction, split, merge and persistence.
6. **Temporal graph and provenance:** link objects, versions, actors, discussions, revisions, events and evidence, with explicit temporal and provenance relations.
7. **Evaluation and analysis:** measure extraction, retrieval, alignment, change classification, lineage, grounding, temporal consistency, calibration and robustness.

### Domain adapters

A domain adapter maps native records and concepts onto the shared representation. It defines the relevant object types, relationships, terminology, event classes, source connectors and evaluation criteria. The backbone must not assume that every domain contains normative requirements in exactly the same form.

Examples:
- Technical standards: requirements, proposals, objections, decisions, specifications and revisions.
- Digital twins: assets, configurations, constraints, observed states, maintenance events, design decisions and their evidence.
- Digital humanities: archival objects, descriptions, interpretations, provenance, references and revisions to scholarly or collection metadata.
- Policy and governance: clauses, obligations, consultation positions, amendments, decisions and implementation records.

The invariant is shared evidence, version, time, identity, relation and provenance machinery. The ontology and research task are adapted to each domain.

## 6. First-paper data and evaluation design

The first paper remains centred on technical standards-development records.

### Real standards material

The source-derived HTTP Core histories already in the repository are the seed application corpus, not the intended scale or the paper's headline contribution. The next data work is reproducible expansion of real standards-development coverage through automated source acquisition and LLM-assisted processing of discussions, issues, pull requests, commits and specification versions. All outputs should retain source references and version context.

The user is not assigned manual annotation work. Existing adjudicated references can support initial evaluation; additional labels and structured candidates may be generated with the LLM pipeline and checked through automated consistency and evidence-grounding procedures.

### Controlled benchmark

NEH-8D is a controlled, generated multi-domain benchmark with known transition histories. It is useful for scalable experiments, ablations, stress tests and controlled transfer comparisons. It supplements the real standards application; it does not replace the first paper's standards-development focus.

Keep benchmark-generated records, model-generated outputs and source-derived standards records distinguishable in the experiment manifests and results.

### Experiment sequence

- **E1 — Retrieval:** BM25/lexical, metadata-aware, semantic and hybrid retrieval; measure episode-level recall and ranking.
- **E2 — Extraction:** rule-based versus LLM-assisted extraction; evaluate actor, modal force, action, object, scope and condition fields.
- **E3 — Alignment and change:** align discussion propositions to specification revisions; compare semantic alignment and change classification against text-diff and keyword-diff baselines.
- **E4 — Evidence grounding:** compare unconstrained reconstruction with claim-to-span verification and contradiction retrieval; evaluate citation coverage, support and temporal coherence.
- **E5 — Robustness:** stratify by episode, period, technical topic and change type; test implicit changes, multi-issue histories, contradictory discussions and non-canonical language.
- **E6 — Temporal graph support:** compare reconstruction with and without explicit proposition lineage and temporal graph relations. This is the first evaluation of the RQ6 backbone extension.

NEH-8D can supply controlled large-scale comparisons and known transition structures across E1–E6. The real standards application tests the framework against documentary evidence from the target research setting.

## 7. Metrics

| Task | Primary metrics |
|---|---|
| Proposition fields | Per-field precision, recall and F1; macro-F1; exact match for key fields |
| Evidence retrieval | Recall@1/5/10/50, MRR and nDCG where relevance grades exist |
| Proposition alignment | Pairwise precision/recall/F1; family identity accuracy |
| Change classification | Macro-F1; per-class F1; confusion matrix; calibration and abstention |
| Evidence grounding | Evidence-span precision/recall; claim support rate; unsupported-claim rate |
| Lineage and graphs | Edge precision/recall/F1; split/merge accuracy; lineage completeness |
| Temporal consistency | Chronology violations; invalid references; inconsistent proposition states |
| Robustness | Per-episode, period, topic and change-type results; confidence intervals |
| Transfer extension | Per-domain performance and leave-one-domain-out comparisons |

Report task layers separately. Do not collapse the framework into a single accuracy score.

## 8. Execution order

### M1 — Verify the existing research assets

**Status: completed on 2027-01-02.**

The NEH-8D source package restored and passed all 5 package tests. The 1,200-history corpus regenerated from seed 20270102 and passed its integrity audit with zero errors. The 148,000-node/292,000-edge temporal graph was rebuilt. The NLP classification and global retrieval baselines were reproduced. The updated NormTrace suite passed all 56 tests. The deterministic baseline pipeline ran on HTTP-004 (54 source records, 9 curated evidence items, 8 claims, 1 change), with valid structural validation and a 73-node/95-edge evidence graph.

The validation also fixed the `changes.json` Path-reading bug, replaced stale HTTP-001/002 integration tests with an HTTP-004 integration test, restored the proposition-extraction test fixture, and clarified the provenance interpretation note.

**Deliverable:** [Stage 1 reproducibility report](../results/STAGE1_REPRODUCIBILITY_2027-01-02.md), including exact commands, counts, metrics, pipeline output and the outstanding benchmark difficulty-pattern audit.

### M2 — Build the real standards evidence corpus

**Status: initial expansion batch completed on 2027-01-02.**

The real HTTP Core corpus now contains 14 episode bundles: the five seed histories (HTTP-003, 004, 006, 007 and 010) plus nine newly acquired cases (HTTP-011–019). The new batch includes eight issue-to-merged-PR specification-change histories and one discussion-only no-change control.

The nine new source collections contain 345 flattened public records, 31 AI-assisted structured claims, 43 evidence locator records, 13 change records, 21 selected immutable specification commit patches and 57 patch-derived before/after contexts. The final execution ran 56 tests and all nine episode pipelines. All nine bundles passed structural validation; all 43 evidence locators matched a unique collected source record; no selected patch had an inventory-size mismatch.

**Deliverables:** the [real HTTP Core corpus guide](../data/real/http_core/README.md), [Stage 2 corpus and execution report](../results/STAGE2_REAL_HTTP_CORE_CORPUS_2027-01-02.md), nine runnable episode bundles and a per-episode execution artifact. This is the first expanded research corpus, not yet the held-out evaluation set or final retrieval/extraction benchmark.

### M3 — Run retrieval and extraction experiments

**Status: initial deterministic baseline experiments executed on 2027-01-02; LLM-assisted comparison remains pending.**

The final Stage 3 run passed 62 tests, reran all nine expanded source pipelines, and executed three diagnostics:

- **Evidence retrieval:** 31 claim queries over episode-local source pools, comparing text-only BM25 with fielded BM25 using title/body/metadata weights. Text BM25 achieved MRR 0.378 and Recall@5 0.242; fielded BM25 achieved MRR 0.387 and Recall@5 0.218. The metadata weighting improved the first-ranked recovery slightly but reduced recall at deeper cutoffs.
- **Rule-based proposition cues:** the 82-row researcher-ratified proposition set was used in a positive-span-conditioned diagnostic. BCP 14 plus lowercase/prose cues achieved exact-span F1 0.893; uppercase BCP 14 only achieved 0.892, with a different precision/recall balance. This is not a full-document extraction score, and the rule baseline does not fill semantic fields such as actor, action, object or scope.
- **Version alignment candidates:** the lexical aligner generated 144 candidates and recovered 11 of the 22 currently stored adjudicated lineage edges at candidate depth 5 (recall 0.50). Candidate precision and semantic change-classification accuracy are not yet available because the non-edge and change-label references are incomplete.

The run also extracted 148 lexical candidates from 57 before/after patch contexts. This is a descriptive output, not a scored gold task. The complete Stage 3 protocol, report and aggregate output are linked below. No live LLM inference or paid API call was used.

**Deliverables:** [Stage 3 protocol](../docs/normtrace/stage3_experiment_protocol_v1.md), [Stage 3 results report](../results/STAGE3_EXPERIMENTS_2027-01-02.md), [machine-readable aggregate](../results/stage3_2027-01-02/summary.json), and [successful reproducibility run](https://github.com/AjayTE/master-thesis-IS/actions/runs/53342457991).

The next M3 increment is a broader relevance-evaluation pool and a context-aware extraction comparison. The structured LLM condition remains unexecuted until a no-cost inference route is available; no paid inference is assumed.

### M4 — Reconstruct requirement evolution

**Status: first deterministic change-classification baseline executed on 2027-01-02; contextual semantic classification and full reconstruction remain in progress.**

A conservative classifier now compares actor, force, action, object, scope, condition, polarity and exception fields across proposition versions. It distinguishes dimensionally stable pairs, observed populated-field changes and underdetermined pairs. It permits cross-document lineage so draft requirements can continue into published standards. Null fields remain unassessed rather than being interpreted as absent. The initial direction heuristic only compares a coarse force hierarchy; other dimension changes remain direction-unresolved.

The first run applied this baseline to the 22 stored adjudicated lineage pairs across HTTP-006, HTTP-007 and HTTP-010. It passed 72 tests and returned 9 pairs with populated-dimension changes, 2 dimensionally stable pairs and 11 underdetermined pairs. Six pairs crossed document boundaries into published RFCs. Eight of the changed pairs involved condition-field differences and one involved multiple dimensions. No pair in this sample exercised the force-direction heuristic. These are descriptive baseline outputs, not accuracy or F1 scores: the current gold lineage labels do not map one-to-one onto this coarse classification taxonomy.

**Next M4 work:** add contextual LLM classification on a no-cost inference route, distinguish semantic narrowing/broadening from merely different condition wording, represent proposition persistence/replacement and split/merge lineage, and compare against stronger lexical and document-diff baselines. Then evaluate evidence-linked event reconstruction and temporal graph structure. Do not treat the current diagnostic as a completed M4 evaluation.

**Deliverable:** proposition histories, evidence-linked transition records and change-reconstruction results.

See the [Stage 4 implementation and diagnostic report](../results/STAGE4_CHANGE_CLASSIFICATION_2027-01-02.md) and [successful M4 Actions run](https://github.com/AjayTE/master-thesis-IS/actions/runs/53350882924).

### M5 — Evaluate temporal graph, robustness and controlled transfer

Compare graph-assisted and non-graph reconstruction, run component ablations and robustness analyses, and use NEH-8D for controlled large-scale stress and transfer experiments.

**Deliverable:** graph/lineage comparisons, ablation tables, robustness results and interpretable visualisations.

### M6 — Complete the first paper and establish spin-off templates

Write the standards paper from completed experiments. Extract the general source-adapter, schema-mapping and evaluation interfaces that make the backbone reusable. Define a digital-twin or digital-humanities follow-on only after the shared interfaces have been exercised in the standards study.

**Deliverable:** a complete evidence-backed paper, reproducible code/data release and a reusable domain-adaptation template.

## 9. Operating constraints

1. Do not replace the original core research question or its five subquestions without an explicit decision.
2. Do not let the generated benchmark become a substitute for the standards-development application.
3. Do not assign manual annotation work to the user.
4. Do not make paid model calls without approval of provider, model, input volume and spend ceiling.
5. Do not report baseline, LLM or real-data results until the relevant runs have actually been executed and reproduced.
6. Preserve original source records, provenance and benchmark versions.
7. Keep later domain papers as applications of the shared backbone, each with a genuine domain-specific question and evaluation.
8. Avoid preparation-only deliverables: work should produce executable code, source data, experiment outputs, figures or paper sections.

## 10. Version history

- **v1.0:** broadened the main question to normative knowledge reconstruction and replaced the original subquestion set. Preserved at docs/archive/RESEARCH_PLAN_v1.0.md.
- **v1.1:** restores the original standards-development research question and five subquestions, and makes the reusable backbone and cross-domain programme explicit extensions.
