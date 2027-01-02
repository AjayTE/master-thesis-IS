# NormTrace-Evo — first-paper research framing

## Working title

**Reconstructing the Evolution of Normative Requirements in Technical Standards Development: Evidence Retrieval, LLM-Assisted Extraction and Temporal Reconstruction**

## Primary research question

How reliably can an evidence-grounded computational framework reconstruct the evolution of normative requirements from distributed technical standards-development discussions and document histories?

## Original subquestions

1. **Evidence retrieval:** How well do lexical, metadata-aware and hybrid retrieval methods identify the source records needed to reconstruct a normative-change episode?
2. **Normative proposition extraction:** How accurately can rule-based and LLM-assisted methods identify normative propositions and recover actor, modal force, action, object, scope and conditions from heterogeneous standards-development records?
3. **Requirement evolution reconstruction:** How accurately can systems align discussion propositions with document revisions and classify changes in normative force, actor, action, object, scope and conditions?
4. **Evidence-grounded reconstruction:** To what extent can a system produce a temporally coherent reconstruction whose individual claims are supported by traceable source spans?
5. **Robustness and transfer:** How stable are extraction and reconstruction results across episodes, years, technical topics and types of normative change?

These are the original first-paper subquestions. The accompanying exploratory hypotheses are preserved in docs/RESEARCH_PLAN_v1.md.

## Methodological contribution

The first paper develops and evaluates a reusable, evidence-grounded computational framework that connects:
- distributed technical discussions and linked records;
- versioned normative specification documents;
- LLM/NLP proposition extraction;
- semantic proposition identity and revision alignment;
- change-event classification;
- evidence retrieval, contradiction handling and source-span verification;
- temporal graphs and proposition lineage;
- quantitative evaluation, robustness and error analysis.

The framework is the central technical contribution. The standards-development study is its first rigorous application.

## Data strategy

The empirical design has two complementary parts.

**Real standards-development material:** the existing HTTP Core histories are source-derived seed material. The real-data application should be expanded through reproducible acquisition of discussions, issues, pull requests, commits, specification revisions and linked source passages. LLM-assisted processing is used to scale structured extraction while retaining source-level evidence and provenance.

**Controlled multi-domain benchmark:** NEH-8D provides generated histories with known transitions for scalable method comparisons, ablations and stress testing. It complements the real standards application; it does not replace it.

Do not describe generated benchmark results as real standards findings. Do not report any stored baseline score as a result until the corresponding run has been reproduced. The current repository does not establish a completed live LLM inference experiment.

## Supporting backbone extensions

- **RQ6 — Temporal knowledge representation:** how effectively temporal knowledge graphs represent identity, change, lineage, branching and merging across document versions.
- **RQ7 — Cross-domain transfer:** how well the shared framework adapts to domains such as digital twins, digital humanities, policy, science and software governance.

RQ6 supports the technical architecture and can be evaluated as a graph-assisted reconstruction component. RQ7 defines the follow-on paper programme. Neither replaces the original first-paper question or subquestions.

## First-paper outline

1. Introduction: distributed standards discussions and evolving normative requirements.
2. Related work: normative language processing, retrieval, discourse/argument mining, document evolution, temporal knowledge graphs and evidence-grounded LLMs.
3. Task and representation: normative propositions, source evidence, change events and proposition identity.
4. Reusable architecture: source adapters, retrieval, LLM/NLP extraction, alignment, temporal graph and provenance.
5. Data: real standards-development records and the controlled NEH-8D evaluation benchmark.
6. Experiments: retrieval, proposition extraction, discussion-to-document alignment, change reconstruction and evidence grounding.
7. Temporal graph comparisons, ablations and robustness analysis.
8. Real standards application and case-level reconstructions.
9. Error analysis, implications and limits of transfer.
10. Conclusion and follow-on domain applications.
