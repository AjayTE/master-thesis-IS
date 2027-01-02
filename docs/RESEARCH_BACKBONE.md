# Research backbone

## Central question

How reliably can computational systems reconstruct the evolution of normative knowledge from distributed, conflicting and versioned evidence?

A normative proposition is a structured, temporally situated object rather than a sentence or modal keyword. Its identity can persist across paraphrase; its actor, action, force, scope, condition, polarity or exception can change independently.

## Shared computational task

Given chronological discussions, documents, revisions and decisions, reconstruct proposition families, their versioned states, the transition events between them, the discussion and documentary evidence supporting or challenging each transition, and a temporal graph connecting the entire history.

## Pipeline

1. **Source adapters:** standards repositories, issue trackers, peer review, policy consultations, document histories and structured knowledge sources.
2. **LLM/NLP extraction:** propositions, actors, roles, claims, dialogue acts, positions, force, actions, scopes, conditions, exceptions and exact quotations.
3. **Version alignment:** proposition identity across document revisions, including paraphrase and split/merge cases.
4. **Change reconstruction:** addition, narrowing, broadening, conditioning, strengthening, weakening, repeal, replacement, split, merge, contradiction and persistence.
5. **Evidence resolution:** retrieve and rank supporting, opposing and contextual sources; validate quotations and locators.
6. **Temporal graph:** proposition lineage and relations among messages, actors, documents, revisions and decisions.
7. **Evaluation:** field-level extraction, macro-F1, retrieval Recall@k/MRR, lineage accuracy, temporal consistency, calibration, robustness and domain transfer.

## First study

The first study uses NEH-8D, a controlled multi-domain benchmark with 1,200 longitudinal histories and known transition records. Core comparisons are document-only versus discussion-only, early versus uncertainty-gated fusion, within-history versus corpus-wide retrieval, text-only versus temporal-graph-enhanced reconstruction, difficulty-stratified results and leave-one-domain-out transfer.

## Domain spin-offs

- Technical standards and protocol governance.
- Public policy and regulatory change.
- Scientific peer review and research guidelines.
- Software/API governance and design decisions.
- Clinical guidelines.
- Platform governance.
- Environmental regulation and compliance standards.

A new domain should require a source adapter and any domain-specific vocabulary, not a second architecture.

## Real standards bridge

The included HTTP Core histories connect the general framework to the original standards-development setting. They provide source-derived proposition versions, discussion material, evidence locators and adjudicated references. They are a real-data anchor and integration test, not the scale of the multi-domain benchmark.