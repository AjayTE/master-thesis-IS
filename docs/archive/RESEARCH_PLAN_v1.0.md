# NormTrace-Evo — fixed research plan v1.0

**Version:** 1.0  
**Date:** 2027-01-02  
**Status:** scope baseline for the first paper  
**Applies to:** `research/normtrace-evo-backbone`

This plan fixes the first paper's research question, contribution, experiment sequence and scope. It is meant to prevent hidden scope changes and repeated preparation work. Changes require an explicit discussion and a new version of this document.

## 1. Research question — locked

> **How reliably can computational systems reconstruct the evolution of normative knowledge from distributed, conflicting and versioned evidence, including how requirements emerge, change, persist, split, merge and acquire new conditions?**

Working paper title:

**Reconstructing the Evolution of Normative Knowledge: LLM-Based Evidence Fusion, Proposition Lineage and Temporal Graphs**

The paper is about the computational reconstruction problem. It is not a paper about annotation labour, generic summarisation or defending a particular data source.

## 2. Main claim to test

> Jointly reasoning over discussion content, versioned normative documents and explicit temporal lineage can improve the reconstruction of normative proposition states and their evolution over single-source and text-only methods, particularly when histories contain implicit, ambiguous, conflicting or branching evidence.

This is a hypothesis, not a result assumed in advance. The experiments below are designed to test it.

## 3. What the system reconstructs

The main unit is a **versioned normative proposition**, represented through:

- actor and actor role;
- deontic force (obligation, prohibition, recommendation, permission, and defined variants);
- action and object;
- scope and applicability;
- condition, polarity and exception;
- exact source text, offsets, document version and timestamp;
- discussion positions (proposal, support, objection, clarification, decision/report of decision);
- links to evidence for and against an interpretation.

Across versions, the system reconstructs proposition identity and semantic transitions: addition, narrowing, broadening, conditioning, strengthening, weakening, repeal, replacement, split, merge, contradiction, clarification and persistence.

The output is a temporal evidence graph connecting actors, contributions, proposals, decisions, propositions, document versions, revisions and evidence passages.

## 4. Research components

1. **NLP and LLM extraction:** propositions, discourse moves, stance, actors, normative force, conditions and exceptions.
2. **Semantic version alignment:** identify the same evolving requirement across edits and paraphrases; retain split/merge lineage.
3. **Evidence retrieval and fusion:** connect discussions and document passages to each proposed interpretation; compare source-only and fused methods.
4. **Temporal knowledge graphs:** represent proposition versions, revisions, actors, discussions, decisions and typed temporal relations.
5. **Computational social science:** analyse how proposals, objections, responses and decision signals relate to subsequent documentary changes.
6. **Quantitative evaluation:** field-level quality, change classification, evidence retrieval, lineage, temporal consistency, calibration and transfer.

## 5. First-paper scope

The first paper uses **NEH-8D v2.0.0** as the controlled, multi-domain experimental benchmark and the existing real HTTP Core material as a grounded standards-development application and integration test.

NEH-8D contains 1,200 histories, 4,800 proposition families, 19,200 discussion threads, 83,200 messages and 19,200 revision events across eight domains. Each proposition family has four sequential transitions. The generator records the underlying event structure so recovery can be scored.

The real HTTP Core portfolio remains important, but it is not the scale or sole empirical foundation of the paper. It is not expanded through more user-led manual annotation.

**Domains for the first paper are fixed:** technical standards, public policy, scientific guidelines, software governance, organisational procedures, clinical guidelines, platform governance and environmental regulation. Additional domains are spin-off work, not new first-paper workstreams.

## 6. Experiment matrix

### E1 — Existing NLP baselines (already executed; reproduce before relying on them)

- document-only;
- discussion-only;
- concatenated document + discussion (early fusion);
- uncertainty-gated source fusion.

Current benchmark snapshot:

| Method | Accuracy | Macro-F1 |
|---|---:|---:|
| Document only | 0.728 | 0.711 |
| Discussion only | 0.721 | 0.769 |
| Early fusion | 0.867 | 0.868 |
| Uncertainty-gated fusion | 0.852 | 0.891 |

The ambiguous-history subset currently reports 0.496 macro-F1 for early fusion and 0.594 for uncertainty-gated fusion. Mean leave-one-domain-out early-fusion macro-F1 is 0.779. These are NLP baseline results on NEH-8D, not LLM results.

### E2 — LLM reconstruction comparisons (not yet run)

Run the same structured reconstruction task under four conditions:

1. **Document-only LLM:** versioned normative documents without discussion.
2. **Discussion-only LLM:** discussion history without the final document lineage.
3. **Evidence-fusion LLM:** discussion and document versions together.
4. **Temporal-graph LLM:** evidence fusion plus the explicit temporal proposition graph.

All conditions use the same output schema, decoding configuration and evaluation split. Record raw responses, prompt/model identifiers, input hashes, token use, failures and exact evidence references.

### E3 — Graph and temporal reasoning

Compare text-only reconstruction with graph-assisted reconstruction. Measure whether graph structure improves:

- proposition identity across revisions;
- temporal ordering and version consistency;
- split/merge and supersession recovery;
- completeness and correctness of lineage edges;
- evidence-supported change explanations.

### E4 — Ablations

Remove one information source or capability at a time:

- no discussion;
- no document version history;
- no temporal order;
- no graph/lineage edges;
- no exact-evidence constraint;
- no uncertainty/abstention mechanism.

The same holdout and scoring rules must be used for full and ablated systems.

### E5 — Robustness and transfer

- explicit, implicit and ambiguous histories;
- distractor and irrelevant messages;
- conflicting or withdrawn proposals;
- paraphrase and surface-form variation;
- missing or incomplete evidence;
- leave-one-domain-out transfer across the eight fixed domains;
- multiple grouped random seeds;
- a shortcut/leakage audit for templates, repeated phrase patterns, IDs, timestamps and target-label cues.

## 7. Metrics

Report task layers separately; do not collapse everything into one accuracy number.

| Task | Primary metrics |
|---|---|
| Proposition field extraction | Per-field precision/recall/F1; macro-F1; exact match for force and key fields |
| Discourse/stance extraction | Macro-F1; confusion matrices; actor/target attribution accuracy |
| Change classification | Macro-F1; per-class F1; confusion matrix; calibration/abstention |
| Evidence retrieval | Recall@1/5/10/50, MRR, nDCG where relevance grades exist |
| Proposition lineage | Edge precision/recall/F1; family identity accuracy; split/merge accuracy |
| Temporal consistency | Order violations, invalid references, contradictory states, chronology accuracy |
| End-to-end reconstruction | Exact family/history reconstruction and evidence-supported transition accuracy |
| Transfer/robustness | Per-domain and per-difficulty results; mean and standard deviation across seeds |

## 8. Execution sequence and deliverables

### M0 — Integration and scope lock (current milestone)

**Deliverables:** clean GitHub branch; unpackable benchmark source package; data release manifest; this fixed plan; preserved real HTTP Core seed material.  
**Exit condition:** branch has a single project entry point and the plan is versioned.

### M1 — Reproducibility and benchmark validity

**Work:** unpack the committed source bundle; reproduce the corpus audit, graph materialisation and baseline metrics; verify data hashes; inspect grouped splits and run the shortcut/leakage audit.  
**Deliverables:** reproducibility log, updated data audit, split manifest and any identified generator fixes.  
**Exit condition:** results reproduce from documented commands; any generator repair gets a new benchmark version while v2.0.0 remains preserved.

### M2 — Stronger NLP baselines

**Work:** add transparent lexical and semantic retrieval/classification baselines; repeat grouped holdout across seeds; produce per-domain/per-class reports and confidence intervals.  
**Deliverables:** baseline comparison tables, confusion matrices, transfer plots and error inventory.  
**Exit condition:** a stable non-LLM baseline suite with leakage controls.

### M3 — LLM reconstruction experiment

**Work:** run the four E2 conditions against the frozen task schema and grouped evaluation split. Begin with a small technical dry-run, then batch-run the benchmark.  
**Deliverables:** model outputs, model/run manifests, structured predictions and LLM-versus-NLP comparisons.  
**Exit condition:** all four conditions have completed runs or explicitly recorded failures and comparable scores.

**Inference gate:** no paid model calls or credentials are assumed. Before any paid inference, the provider, model, input volume and maximum spend must be presented for approval. Token estimation and a dry-run come first. No LLM performance score is claimed until calls actually complete.

### M4 — Graph, ablation and robustness experiments

**Work:** E3–E5, including graph/no-graph comparisons, component ablations, ambiguity analysis, seed variance, leave-one-domain-out transfer and shortcut tests.  
**Deliverables:** complete ablation/robustness tables, graph results, error analysis and figures.  
**Exit condition:** the main hypothesis is tested across the full experimental matrix.

### M5 — Real-world standards application

**Work:** apply the same extraction/reconstruction pipeline to the existing HTTP Core source histories; use automated source acquisition and LLM-assisted processing to expand real documentary coverage where accessible. No user-led annotation campaign is part of the plan.  
**Deliverables:** real-source reconstruction outputs, case-level examples, evidence-linked graphs and a clear comparison with controlled-benchmark behaviour.  
**Exit condition:** the paper includes an actual standards-development application rather than only generated histories.

### M6 — Paper and release

**Work:** write the final paper from completed experiments; produce publication-quality figures/tables, methods, results and error analysis; freeze code, prompts, benchmark versions, model/run manifests and reproducibility instructions.  
**Deliverables:** complete paper draft, source release, benchmark release, result archive and replication guide.  
**Exit condition:** every reported result traces to an executed, versioned experiment.

## 9. No-surprise rules

1. **Research question stays fixed.** It does not get replaced by a smaller or generic project without an explicit decision.
2. **First-paper scope stays fixed.** No unrelated domains or new paper direction silently added.
3. **No manual annotation work is assigned to the user.** Existing human references remain useful; model-generated labels and controlled benchmark ground truth power scaling.
4. **No paid inference without approval.** Provider/model, volume and cost ceiling are decided before calls.
5. **No invented experiment results.** NLP, LLM and real-data results are clearly identified by the method actually run.
6. **No destructive repository changes.** The historical branch remains untouched; no merge to main; no deletion of source/reference data.
7. **No data overwrites.** NEH-8D v2.0.0 is frozen. New data versions get a new version number, manifest and changelog.
8. **No CI runs.** Commit messages use `[skip ci]`; this branch does not add a CI workflow.
9. **No new workstream without scope review.** Any material change is recorded here in a new plan version before implementation.
10. **No preparation loops.** Work should produce executable code, a dataset, an experiment, a result, a figure or a paper section—not another round of planning infrastructure.

## 10. Change control

This is v1.0 of the first-paper plan. A proposed change must identify:
- what changes;
- why the current plan cannot accommodate it;
- what deliverable or experiment it replaces or adds;
- any effect on data, compute cost, results and paper scope.

The plan changes only after the user explicitly agrees. Until then, M1–M6 above are the agreed sequence.
