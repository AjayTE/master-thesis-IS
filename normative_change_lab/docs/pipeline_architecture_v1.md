# NormTrace pipeline architecture — version 1

**Status:** target architecture; implementation is partial. The HTTP-001 and HTTP-002 deterministic baselines now join discussion records, curated evidence, and selected Git patch history. A versioned proposition record contract and conservative adjacent-version lexical aligner have been added. CI execution remains pending.

**Status:** target architecture; implementation is partial. The HTTP-001 deterministic baseline now joins discussion records, curated evidence, and selected Git patch history; RFCXML BCP 14 entities are recognized. CI execution is pending.  
**Purpose:** connect source collection, human reference data, computational tasks and evaluation without collapsing their distinct epistemic status.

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
| L0 — raw acquisition | Immutable collection | GitHub API, Git history, IETF minutes, mailing lists, draft/RFC versions | Original API payloads, patch files, source manifests | Partly implemented |
| L1 — source normalization | Source record / document-change record | GitHub discussion JSONL and selected Git commit patches | Stable IDs, author/event actor, timestamps, URLs, full raw payload, commit parents, patch hashes and changed lines | GitHub source adapter and selected Git patch-history adapter implemented for HTTP-001; snapshot integration tests added |
| L2 — evidence curation | Evidence item | Source records and primary documents | Exact excerpt/locator, source verification, provenance, relevance decision | Conservative locator linker maps exact URLs/unique commit prefixes; unmatched primary-document locators remain explicit; semantic review remains manual |
| L3 — discourse annotation | Annotation unit | Evidence passages | Span, discourse function, stance/target, actor/role, argument relation, confidence | Codebook/templates exist; benchmark not frozen |
| L4 — requirement representation | Normative proposition | Versioned specification text and discussion | Actor, force, action, object, scope, condition, polarity, exception, temporal validity | Target model; current keyword baseline only |
| L5 — historical alignment | Change event | Proposition versions and documentary timeline | Before/after alignment, change dimensions, status, supporting/counter evidence | Partly represented by current change records; alignment not implemented |
| L6 — computational tasks | Prediction records | Frozen source/evidence packets and task configuration | Retrieval, extraction, classification and reconstruction predictions | Not yet implemented end-to-end |
| L7 — evaluation and release | Evaluation run | Frozen references and predictions | Metrics, error analysis, model/run manifest, benchmark release | Basic metric functions exist; no model scores yet |

### Data flow

`raw discussion + Git/document history → normalized source and patch records → curated evidence + locator links → human reference annotations → requirement propositions/change alignment → task packets → model predictions → evaluation`

Each arrow is a versioned transformation with an input hash, output hash and code revision. The pipeline must permit re-running a transformation without modifying the source collection or human reference labels.

## 3. Canonical episode representation

The existing episode bundle remains the first-level research unit:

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

Baselines: keyword/lexicon search and the existing BM25 implementation.  
Candidate extensions: metadata-aware BM25, dense retrieval and hybrid fusion.  
Metrics: Recall@k, Precision@k, MRR, MAP and nDCG on human-labelled relevance judgments. Relevance means evidential usefulness for the question, not merely topical similarity.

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

**Implemented in the repository:** structured episode bundle loader/exporter; structural evidence graph; basic BM25; basic classification/span/evidence-link metrics; BCP 14 surface and RFCXML entity candidate extraction; structural and corpus-readiness audits; nine working episode bundles; 127-record HTTP-001 discussion collection; selected 16-commit Git history and patch adapter; provenance-preserving source adapters/CLIs; exact-URL and unique-commit-prefix evidence locator linker; deterministic HTTP-001 baseline runner with hashed inputs/outputs, retrieval, patch-level normative candidates and graph; 44-record independent annotation packet built from frozen v2.2.

**Not implemented or not yet demonstrated:** full source/version history ingestion across all episodes; stable cross-version proposition IDs and semantic before/after alignment; automated discourse segmentation and stance/argument extraction; dense/hybrid retrieval; LLM provider adapters and structured generation; semantic entailment evaluation; completed independent multi-annotator benchmark; model comparisons; held-out results; robustness/generalization. The HTTP-001 discussion+patch-history baseline and corpus-readiness profiler have committed integration tests, but no green CI result is claimed until GitHub Actions completes.

The structural audit checks identifier integrity and referential consistency only. The readiness profiler exposes recorded provenance and lineage flags. Neither validates claim entailment, source completeness or historical causality. Patch-level BCP 14/RFCXML matches are lexical change candidates, not semantic normative-change labels.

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
