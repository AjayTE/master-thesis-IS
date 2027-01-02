# NormTrace-Evo — research framing

## Working title

**Reconstructing the Evolution of Normative Knowledge: LLM-Based Evidence Fusion, Proposition Lineage and Temporal Graphs**

## Central question

How reliably can computational systems reconstruct the evolution of normative knowledge from distributed, conflicting and versioned evidence?

## Main contribution

A reusable computational framework that jointly represents normative propositions, discussions, documentary revisions and temporal lineage, then evaluates whether NLP/LLM systems can reconstruct how those propositions evolve.

## Research questions

1. How accurately can models recover actors, actions, objects, deontic force, scope, conditions, exceptions and polarity?
2. Do discussions and document versions provide complementary information, and when does combining them improve reconstruction?
3. Can systems identify addition, narrowing, broadening, conditioning, strengthening, weakening, repeal, replacement, split, merge, contradiction and persistence?
4. Can proposition-version graphs preserve identity and represent branching, merging and supersession?
5. Can inferred changes be linked to exact discussion and documentary evidence?
6. Which parts of the reconstruction task transfer across standards, policy, science, software and other governance domains?

## Current experimental story

On the controlled NEH-8D benchmark, early fusion reaches 0.868 macro-F1 and uncertainty-gated fusion reaches 0.891 macro-F1 overall. On the deliberately ambiguous subset, the respective scores are 0.496 and 0.594. Leave-one-domain-out transfer averages 0.779 macro-F1 for early fusion. Global discussion-to-revision retrieval reaches 0.00229 Recall@1 across 19,200 candidates, about 44 times the uniform-random baseline.

These are benchmark NLP results, not live LLM scores and not estimates of accuracy on IETF or other real-world corpora. The next major empirical result is the LLM-versus-NLP comparison.

## Paper outline

1. Introduction and problem statement.
2. Related work: normative language processing, argument/discourse mining, temporal knowledge graphs, evidence-grounded LLMs and software/policy evolution.
3. Normative proposition and change-event representation.
4. Multi-source reconstruction architecture.
5. NEH-8D benchmark and real HTTP Core integration corpus.
6. NLP baseline and evidence-fusion experiments.
7. LLM reconstruction protocol and model comparison.
8. Temporal graph and lineage experiments.
9. Cross-domain transfer, robustness and error analysis.
10. Discussion and follow-up domain studies.