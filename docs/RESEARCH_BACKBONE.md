# NormTrace-Evo — reusable research backbone

## Programme structure

NormTrace-Evo has two connected layers:

1. **A focused first investigation:** reconstruct the evolution of normative requirements from technical standards-development discussions and document histories.
2. **A reusable computational backbone:** generalise the source, evidence, version, identity, temporal, graph and evaluation machinery so it can be adapted to other domains.

The backbone is the long-term technical asset. The first standards study is its first substantive application and evaluation—not a constraint that every later paper must study standards.

## Core research question for the first paper

How reliably can an evidence-grounded computational framework reconstruct the evolution of normative requirements from distributed technical standards-development discussions and document histories?

## General computational problem

Given heterogeneous and versioned records, reconstruct the relevant claims or knowledge objects, identify how their states and relationships change over time, connect each inferred event to source evidence, and preserve the lineage needed to explain the reconstruction.

The general representation must support more than normative requirements. Different adapters may supply requirements, claims, asset states, archival descriptions, decisions or policy clauses as domain-specific object types.

## Shared representation

- **Source:** original record, repository object, document, discussion contribution, event or media item.
- **Version:** a source or knowledge object's state at a particular point in time.
- **Actor:** person, organisation, system or institutional role associated with an assertion or event.
- **Claim or knowledge object:** a typed, structured item whose identity can be followed across versions.
- **Evidence span:** exact text or source location supporting, challenging or contextualising an interpretation.
- **Event:** proposal, revision, decision, observation, correction, replacement, split, merge or other domain-specific change.
- **Relation:** typed links such as supports, contradicts, revises, supersedes, derived-from, responds-to, narrows, broadens and refers-to.
- **Time and provenance:** timestamps, ordering constraints, source identifiers, derivation history and confidence.

Not every domain needs every field. The adapter defines its typed schema while the shared machinery handles identity, evidence, versioning, lineage and evaluation.

## Shared pipeline

1. **Source adapters:** acquire native data from repositories, issue trackers, document systems, APIs, archives, digital-twin platforms or other domain sources.
2. **Normalisation and provenance:** preserve native identifiers, source URLs/locators, versions, timestamps and acquisition metadata.
3. **Retrieval and evidence alignment:** combine lexical, metadata-aware and semantic retrieval; return exact source spans and linked records.
4. **LLM/NLP interpretation:** extract typed claims, actors, entities, states, relations, events, stance and uncertainty into domain schemas.
5. **Identity and temporal alignment:** match evolving objects across paraphrases, revisions and source types.
6. **Change and graph reconstruction:** identify state transitions and construct a temporal graph with evidence-backed lineage.
7. **Evaluation and analysis:** compare against baselines and references; measure extraction, retrieval, alignment, event classification, support, calibration, temporal coherence and robustness.

## First instantiation: technical standards

Standards development provides a well-defined first task because requirements are discussed across multiple records and then expressed in evolving specification documents.

The first study focuses on:
- retrieving the discussions and document versions needed for a normative-change episode;
- extracting actor, modal force, action, object, scope and conditions;
- aligning discussion propositions with specification revisions;
- classifying semantic requirement changes;
- reconstructing a coherent timeline;
- supporting each reconstructed claim with traceable source spans.

The HTTP Core application now contains 14 source-derived episode bundles: five seed histories plus nine additional cases (HTTP-011–019), including eight issue-to-merged-PR specification-change histories and one discussion-only control. The nine new collections include 345 public source records, AI-assisted proposition/change records, exact XML patch histories and reproducible pipeline outputs. The first Stage 3 experiments compare text-only with fielded BM25 on 31 claim queries, test rule-based cue recovery against 82 proposition references, and measure lexical alignment candidate recall against 22 adjudicated lineage edges. Further coverage can be added as later experiments reveal gaps; the five-case seed corpus is no longer the sole real-data application.

The first M4 baseline now classifies dimension-level changes across versioned proposition pairs and was executed against those 22 adjudicated HTTP-006/007/010 lineage edges. Its output distinguishes stable, changed and underdetermined states; the initial run returned 9 changed, 2 stable and 11 underdetermined pairs. This is an executable diagnostic, not yet a semantic-change accuracy evaluation. Contextual LLM classification, split/merge reconstruction and temporal graph evaluation remain future M4/M5 work.

## Domain adapters and potential papers

### Digital twins

Map asset records, configuration requirements, design decisions, observed states, maintenance logs and operational events into the shared source/version/event/evidence representation. A research paper could investigate how reliably a digital twin's documentary and event history supports reconstruction of state changes, design rationale or requirement compliance.

### Digital humanities

Map archival objects, collection metadata, descriptions, scholarly interpretations, citations and provenance relations. A research paper could investigate how interpretations and archival descriptions evolve, how records are connected and how reconstructed claims remain grounded in primary sources.

### Policy and governance

Map consultation submissions, policy clauses, amendments, decisions, implementation records and regulatory versions to study how obligations and institutional commitments evolve.

### Scientific knowledge

Map manuscripts, reviews, author responses, published versions, corrections, guidelines and cited evidence to reconstruct the development of claims and recommendations.

### Software and API governance

Map issues, proposals, pull requests, commits, design decisions, specifications and release notes to trace changing technical commitments and behavioural requirements.

## What should remain invariant

A new domain should reuse the common source-ingestion, evidence, version, identity, temporal-lineage, graph and evaluation services. It should add:
- a source adapter for the domain's records;
- a typed schema or ontology for its objects and relations;
- prompts or models suited to the domain's language;
- task-specific reference construction and evaluation metrics.

This avoids both extremes: rebuilding an entire pipeline for every paper, or forcing different domains into an overly narrow normative-requirement schema.

## Role of NEH-8D

NEH-8D is a controlled generated benchmark for scalable experiments with known proposition transitions. It supports baseline comparisons, ablations, stress tests and controlled transfer analysis. It is a method-evaluation asset, not a substitute for the real standards-development application.

## First-paper boundaries

The primary research question and original five subquestions are recorded in docs/RESEARCH_PLAN_v1.md. Temporal graph methods support the reconstruction task and form the RQ6 extension. Cross-domain transfer is the RQ7 programme direction and should lead to separate substantive application papers rather than dilute the first paper.
