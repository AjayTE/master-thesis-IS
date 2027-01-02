# NormTrace pipeline architecture — version 1.1

**Status as of 2027-01-02:** the reusable foundation is implemented in several layers, but the full research system is not complete. The research branch contains 14 HTTP Core episode bundles. Nine new real-source episodes (HTTP-011–019) were successfully run through the deterministic baseline in [Stage 2 validation run 53337556244](https://github.com/AjayTE/master-thesis-IS/actions/runs/53337556244); all 56 tests passed. Stage 3 then passed 62 tests and executed initial retrieval, rule-based cue and proposition-alignment diagnostics in [run 53342457991](https://github.com/AjayTE/master-thesis-IS/actions/runs/53342457991).

Stage 2 added 345 public source records, 31 AI-assisted structured claims, 43 evidence locators, 13 change records, 21 selected immutable specification commit patches and 57 patch-derived before/after contexts. Stage 3 added a fielded BM25 implementation, binary ranking metrics, a reproducible experiment harness, and a complete 82-row v6 proposition provenance sidecar on the clean research branch. The first retrieval comparison used 31 queries; the first cue diagnostic covered 82 propositions; and the lexical aligner recovered 11/22 currently stored adjudicated lineage edges at candidate depth 5.

Implemented components include a GitHub discussion/source adapter, selected Git patch-history ingestion, provenance/locator linking, a structured proposition contract, a provider-neutral LLM extraction adapter and CLI, deterministic rule-based, text BM25 and fielded BM25 baselines, conservative lexical proposition-alignment candidates, an evidence/provenance graph builder, ranking/span/evidence metrics, and reproducible run manifests.

Not yet demonstrated are live LLM inference, dense embeddings or learned hybrid retrieval, exhaustive retrieval relevance evaluation, reliable semantic proposition identity and before/after change classification, full temporal proposition-graph reconstruction, graph learning, and held-out task-level generalization. Stage 3 used no paid model calls; the provider-neutral LLM adapter exists but was not invoked. The Stage 3 GitHub Actions run was executed from a temporary validation branch based on the research branch; no permanent CI workflow is included.

**Purpose:** connect source collection, evidence and annotation records, computational tasks and evaluation without collapsing their distinct epistemic status.
## 1. Design principle

The unit of analysis is a **standards-development episode**: a bounded sequence of discussion and document events concerning a technical requirement or interpretation. The system reconstructs what changed, when, who argued what, what the documentary record establishes, and how confident the reconstruction should be.

The pipeline must keep five objects distinct:

1. **Source record:** an item returned by a source system (issue, comment, review, commit, meeting minute, mailing-list post, draft or RFC).
2. **Evidence item:** a researcher-selected passage or locator from a source record, with verification status and notes.
3. **Reference claim / annotation:** a human-reviewed interpretation of one or more evidence items.
4. **Normative proposition and change event:** structured representations of requirement meaning at a particular document version and the transition between versions.
5. **Model prediction:** an output generated under a recorded model/prompt/configuration condition.

A source record is not automatically evidence for a claim. A link between evidence and a claim is not proof of entailment. A GitHub merge or issue closure is a process event, not an automatic consensus label. A BCP 14 keyword is a retrieval signal, not a complete definition of normativity.

## 2. Layered architecture

| Layer | Canonical object | Input | Output | Status |
|---|---|---|---|---|
| L0 — source acquisition | Immutable source collection | Public GitHub issues, comments, PRs, reviews and selected Git history | Captured source objects, discussion records, commit metadata, source manifests | Implemented for the current HTTP Core episode set; mailing lists, meeting records and general RFC/version acquisition remain incomplete |
| L1 — source normalization | Source record / document-change record | Captured GitHub objects and selected immutable commit patches | Stable IDs, actors, timestamps, URLs, raw object payloads, commit parents, patch hashes and changed lines | Implemented for the current GitHub adapter and selected patch inventories; Stage 2 exercised nine new episodes |
| L2 — evidence curation/linking | Evidence item and source link | Source records and selected primary-document locators | Evidence IDs, exact source locators, verification status and source-link records | Exact URL and unique commit-prefix locator linking implemented; 43/43 Stage 2 locators matched a unique source record. This is locator resolution, not semantic entailment |
| L3 — discourse annotation | Annotation unit | Issue/PR contributions and evidence passages | Span, discourse function, stance/target, actor/role, argument relation, confidence | Structured source collections exist; a systematic discourse/stance extraction model and scored benchmark are not yet implemented |
| L4 — requirement representation | Normative proposition | Versioned specification text and discussion | Actor, force, action, object, scope, condition, polarity, exception, temporal validity | Versioned proposition schema, deterministic candidate extraction and provider-neutral LLM extraction runner implemented; no live LLM inference run yet |
| L5 — historical alignment | Proposition identity and change event | Proposition versions, exact document diffs and discussion timelines | Before/after links, changed dimensions, split/merge lineage, supporting/counter evidence | Candidate proposition alignment and source-linked change records exist; current lexical aligner is a review-candidate generator, not a semantic identity/change classifier |
| L6 — computational tasks | Prediction records | Frozen source/evidence packets and task configuration | Retrieval, extraction, classification and reconstruction predictions | Deterministic BM25/rule/graph pipeline runs end-to-end; provider-neutral LLM runner exists but has not been executed against a live model; dense/hybrid retrieval and end-to-end reconstruction remain pending |
| L7 — evaluation and release | Evaluation run | Frozen references and predictions | Metrics, error analysis, model/run manifest, benchmark release | Structural validation, test suite and metric utilities implemented; the Stage 2 pipeline passed, but held-out retrieval/extraction/change scores are not yet established |

### Data flow

`raw discussion + Git/document history → normalized source and patch records → evidence items + locator links → working annotations (human-reviewed or AI-assisted, origin recorded) → versioned propositions + alignment candidates → task packets → model predictions → evaluation`

Each arrow is a versioned transformation with an input hash, output hash and code revision. The pipeline must permit re-running a transformation without modifying the source collection or human reference labels.

## 3. Canonical episode representation

The existing episode bundle remains the first-level research unit. The current real HTTP Core corpus contains 14 episode bundles: five seed cases plus HTTP-011–019. The nine new bundles include eight issue-to-merged-PR specification-change histories and one discussion-only no-change control. Each is stored independently from the generated NEH-8D benchmark:

- `episode.json`: identity, scope, dates, candidate links, sampling stratum, screening decision, provenance summary and status.
- `evidence.jsonl`: evidence records with stable IDs, source identifiers, URLs, dates, author/attributed actor where known, evidence status, excerpt/paraphrase, and explicit claim links.
- `claims.json`: atomic historical or interpretive claims, each with a status and evidence IDs.
- `changes.json`: proposed requirement/document changes, each with before/after state and supporting evidence where available.

The GitHub adapter writes an intermediate **discussion source-record layer**. The Git-history adapter separately loads the selected commit inventory and exact patch files, preserving commit parents, author/date/subject, patch hashes, changed lines and RFCXML-aware normative surface candidates. The provenance linker produces a separate evidence-to-source link table using exact canonical URLs or unique abbreviated commit-SHA prefixes. It does not silently append collected or patch records to `evidence.jsonl`: curation, semantic support, and claim relevance remain explicit. Ambiguous and unmatched locators remain unresolved.

### Normative proposition fields

The target proposition representation separates:

- **actor:** who is obligated, permitted, or advised;
- **force:** obligation, prohibition, recommendation, recommendation against, permission, or other explicitly defined category;
- **action:** the governed action or behaviour;
- **object:** the entity the action applies to;
- **scope:** applicability boundary;
- **condition:** triggering or qualifying condition;
- **polarity:** positive/negative construction;
- **exception:** explicit exception or carve-out;
- **temporal validity:** draft/version in which the proposition applies;
- **surface form:** exact text and modal expression;
- **attribution:** source author versus person whose position is represented;
- **discourse status:** proposal, support, objection, counterargument, clarification, decision, or report of a decision.

Do not reduce these dimensions to one modal label. A change to actor, scope, condition or exception may materially change a requirement even when its modal keyword stays constant.

### Change-event fields

Each candidate change should record:

- stable `change_id`, episode and requirement IDs;
- before/after proposition IDs and exact document-version locators;
- dimensions changed (actor, force, action, object, scope, condition, polarity, exception, or no semantic change);
- direction where interpretable (strengthening, weakening, broadening, narrowing, relocation, clarification, reversal, or unresolved);
- documentary event and timestamps;
- evidence IDs, counter-evidence IDs and rationale;
- inclusion/status label and confidence.

The change label is an analytical judgement, not a direct output of a text diff.

## 4. Computational tasks and baselines

### Task A — evidence retrieval
Given a reconstruction question or a target requirement, rank source records likely to support or challenge a specific historical claim.

Baselines: keyword/lexicon search and text-only BM25. Fielded BM25 over title/body/metadata is implemented and has an initial diagnostic comparison; dense retrieval and hybrid fusion remain future extensions.  
Metrics: Recall@k, Precision@k, MRR, MAP and nDCG. Stage 3 currently scores recovery of curated positive evidence links, not exhaustive human-labelled relevance judgments. Relevance means evidential usefulness for the question, not merely topical similarity.

### Task B — discourse and proposition extraction
Identify atomic units and classify discourse function, stance target, stance, actor and relevant argument relation. Separately extract candidate normative propositions and their dimensions.

Baselines: deterministic rules and BCP 14 surface detection.  
Model conditions: structured LLM extraction and a hybrid rule-plus-LLM condition.  
Metrics: span exact/overlap precision, recall and F1; per-field macro-F1; actor/stance attribution accuracy; attribute completeness. Report results per label, not only one aggregate score.

### Task C — temporal requirement alignment
Align requirement propositions across draft versions and identify meaningful changes. Compare a lexical diff, modal-keyword diff and proposition-level alignment. Include negative controls where wording moves or changes editorially without changing normative meaning.

Metrics: change detection P/R/F1, dimension accuracy, direction accuracy, before/after alignment accuracy and false-positive rate on controls.

### Task D — evidence-grounded reconstruction
Given a fixed, recorded evidence packet, generate atomic historical claims with explicit source-record/evidence IDs, dates, attribution and uncertainty. Require counter-evidence and unresolved alternatives to be reported.

Human evaluation: support/entailment, source validity, attribution, temporal order, coverage, treatment of counter-evidence and calibrated uncertainty. A plausible statement without valid evidence is unsupported.

## 5. Experimental controls and leakage prevention

- Split by episode, never by individual comments from the same episode.
- Group sibling episodes that share a parent issue, identical requirement text, PR lineage or near-duplicate evidence; record these groups in a frozen split manifest.
- Do not provide future document versions to a model reconstructing an earlier state.
- Keep human reference annotations separate from model outputs and adjudication.
- For retrieval, record the candidate pool and relevance labels. For generation, freeze the exact evidence packet supplied to each model.
- Record model provider, exact model/version, prompt version/hash, input hash, output hash, decoding parameters, date, code commit, token use/cost where available, and any retries.
- Include positive cases, semantic/non-keyword cases, editorial/no-change controls, unresolved cases and difficult multi-actor cases.
- Report per-episode outcomes, per-class results, uncertainty intervals where justified, and an error taxonomy. Do not treat all comments or all episodes as statistically independent.

## 6. Existing implementation and known gaps

**Implemented in the repository:**
- structured episode bundle loader/exporter and a 14-episode real HTTP Core corpus;
- text-only and fielded BM25 retrieval baselines, binary ranking metrics and a reproducible 31-query Stage 3 experiment harness;
- complete consolidated provenance sidecar for all 82 researcher-ratified v6 proposition references;
- public GitHub source collections with issue/PR discussion, review contributions and commit metadata;
- selected immutable Git patch inventories with parent links, patch hashes and RFCXML-aware normative-surface candidates;
- exact-URL/unique-commit-prefix evidence locator linking;
- versioned normative-proposition schema and proposition validation;
- deterministic BCP 14/rule-based candidate extraction and a BM25 source-record retriever;
- provider-neutral OpenAI-compatible structured LLM extraction adapter, prompt contract, CLI, quote-offset validation, run manifests and secret redaction;
- conservative adjacent-version lexical alignment candidate generator;
- provenance/evidence graph construction, including source links and selected Git-parent edges;
- structural validation, source-readiness checks, metric utilities and reproducible per-episode run outputs;
- 62 passing repository tests, a green nine-episode Stage 2 rerun and a green initial Stage 3 experiment execution.

**Not implemented or not yet demonstrated:**
- live LLM inference and measured rule-vs-LLM or hybrid extraction comparisons;
- dense embeddings and learned hybrid retrieval (fielded lexical retrieval is implemented, but not a dense/semantic method);
- an exhaustive query-to-relevant-source benchmark and held-out Recall@k/MRR/nDCG results (Stage 3's 31 queries recover only currently curated positive evidence links);
- robust proposition identity across paraphrase, relocation, split and merge;
- semantic before/after change classification and scored temporal-lineage reconstruction;
- discourse segmentation, stance, argument and actor-attribution evaluation at scale;
- full temporal knowledge graph modelling and graph-learning experiments (the current evidence graph is a provenance/lineage graph, not a trained graph model);
- held-out model comparisons, calibrated uncertainty, ablations and cross-domain performance on real data.

The structural audit checks identifier integrity and referential consistency only. The Stage 2 source-link audit confirms that each evidence locator resolves to a captured source record; it does not prove that the linked passage entails the claim. The readiness profiler exposes recorded provenance and lineage flags. Neither validates source completeness or historical causality. Patch-level BCP 14/RFCXML matches are lexical change candidates, not semantic normative-change labels. AI-assisted claims are working annotations linked to source material; they are not outputs of the live LLM extraction runner, and their epistemic origin must remain explicit.

## 7. Schema governance

The canonical persistence contract is the existing versioned episode-bundle layout in `normative_change_lab`. The Pydantic model in root `src/schemas/traceability.py` is retained as a richer legacy/prototype representation and will be connected through a loss-aware adapter; it is not the active lab storage contract. The field-by-field decision is recorded in `docs/schema_crosswalk_v1.md`.

Do not add a third competing episode schema. The canonical bundle will be extended additively with separate source-record, annotation, normative-proposition, relationship, prediction and run collections. Do not overload historical claims or evidence records to represent discourse units or requirement propositions.

Before bulk migration:
1. preserve stable IDs and existing labels;
2. document every mapping and any lossy conversion;
3. add round-trip and referential-integrity tests;
4. leave uncertain or unmapped fields explicit;
5. preserve raw sources and original human labels as immutable inputs.

No source data or human reference label should be overwritten during migration.

## 8. Ethical and data stewardship constraints

The research corpus consists primarily of public standards-development records, but public availability does not remove privacy and attribution responsibilities. Preserve provenance for audit, avoid collecting unnecessary profile metadata, do not include email addresses or unrelated profile details in model prompts or public benchmark exports, and document redistribution/licensing constraints. Attribute a position to a person only when the source makes that attribution clear. Participant-reported implementation experience must not be presented as population-level evidence.
