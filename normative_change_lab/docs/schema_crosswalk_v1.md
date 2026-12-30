# Schema crosswalk and canonical storage decision — version 1

**Status:** design decision for the next implementation milestone. No existing records are migrated by this document.

## Decision

Keep the existing normative_change_lab episode-bundle layout as the **canonical persistence format**, and evolve it additively. Treat src/schemas/traceability.py as a richer legacy/prototype model whose concepts must be mapped through an explicit adapter; it is not currently used by the research-lab loader.

Reasons:

1. The nine extant episodes, 45 claims, 44 evidence items and 12 change records already live in the bundle format.
2. The lab loader, exports, audit, retrieval and evidence-graph code operate on that format.
3. The root Pydantic model is not a drop-in replacement: it lacks the current historical-claim object and does not model normative propositions or before/after requirement transitions.
4. Promoting a Pydantic aggregate now would require lossy mappings or a large migration before the research pipeline can operate.
5. The bundle format can keep raw source records, selected evidence, human annotations, historical claims, requirement propositions, changes and model predictions as separate versioned collections.

This is a storage-contract decision, not a rejection of typed validation. The canonical bundle should receive explicit versioned validation before additional large-scale annotation or model inference.

## Current bundle format

Current episode folders contain:

- episode.json — episode identity, repository, topic, issue/PR references, screening status, evidence coverage and provenance note.
- claims.json — historical/interpretive claims with claim_id, claim_type, status, text and evidence IDs.
- evidence.jsonl — curated evidence with source locator, date, author, text/paraphrase, verification status, notes and supports/contradicts claim links.
- changes.json — proposed or observed transitions with from/to claim IDs, dimensions, status, label, evidence IDs and notes.

This format is compact and already populated, but it does not yet separately represent every research construct. Do not overload claims.json with discourse segmentation or structured normative propositions.

## Crosswalk from the Pydantic prototype

| Pydantic concept in src/schemas/traceability.py | Closest bundle representation | Mapping decision |
|---|---|---|
| TraceabilityEpisode | episode.json plus child collections | Aggregate wrapper only; preserve episode metadata and treat child records as separate bundle files. |
| SourceRecord | New source_records.jsonl | Map source identity, source type, canonical URL, source date, acquisition/verification state, content hash and notes. Preserve raw payload and repository record type in source metadata. |
| EvidenceItem | Existing evidence.jsonl | Map evidence ID, source locator, evidence kind, excerpt/summary, verification and notes. Preserve supports_claim_ids and contradicts_claim_ids explicitly; resolve source-record identity through provenance links, not guessed source names. |
| IssueRecord | Current issue references in episode.json; future issues.json or structured issue entities | Do not reduce issue scope history or parent/split relations to a flat ID list. Add issue entities when needed for cross-issue episodes. |
| ScopeEvent | Process/event records plus issue scope history | Retain dated scope changes and their evidence; do not infer scope changes from issue titles alone. |
| ArgumentRecord | New annotations.jsonl / discourse-unit collection | An atomic argument/discourse unit is not the same as a historical claim. Preserve source span, record author, attributed speaker, discourse function, stance target and argument role. |
| EpisodeEvent | Source-record event / curated process-event collection | Separate raw GitHub events from researcher-interpreted episode events. A timeline event is not automatically a decision. |
| RelationshipRecord | New relationships.jsonl | Preserve typed relations, relation basis, confidence, rationale and evidence IDs. Do not infer a process relation merely from temporal proximity. |
| DocumentChange | Existing changes.json | Map shared IDs, document source, version/section, summary and evidence. Extend the bundle change object to retain before/after proposition IDs, dimensions, direction, status, counter-evidence and confidence. |
| IssueDisposition | Future issue disposition field/collection; sometimes related to a historical claim | Keep disposition distinct from a participant's stance and from a document-change event. |
| Confidence, RelationshipBasis, acquisition/verification enums | Corresponding typed status fields in bundle records | Adopt explicit enumerations with documented unknown/not_assessed values; do not coerce missing values into certainty. |

## Constructs missing from both existing models

The following must be first-class records before serious model evaluation:

### 1. Discourse unit / annotation

One atomic move in a source record. Required dimensions include:

- exact source span and character offsets where feasible;
- source-record ID and unit order;
- record author and separately attributed speaker;
- discourse function;
- stance and stance target;
- target method/topic;
- proposition relation;
- confidence, annotator ID, annotation mode and codebook version.

Multiple discourse units may derive from one source record. A source may produce no annotatable unit.

### 2. Normative proposition

A requirement statement at a particular document version. Required dimensions:

- stable proposition ID and episode ID;
- exact text and document/version/section locator;
- normative actor;
- force/modality and exact modal surface;
- action and object;
- scope, condition, polarity and exception;
- temporal validity;
- attribution and source evidence IDs;
- review/verification status.

The representation must permit implicit normativity and preserve noncanonical modal wording. Keyword detection is only a candidate-generation step.

### 3. Normative change event

A transition between two proposition states, not merely a textual diff. Required dimensions:

- before and after proposition IDs (either may be absent for introduction/removal);
- changed dimensions: actor, force, action, object, scope, condition, polarity, exception, rationale or structure;
- direction where interpretable: strengthen, weaken, broaden, narrow, clarify, relocate, reverse or unresolved;
- documentary/process event and timestamps;
- evidence and counter-evidence IDs;
- status, confidence and adjudication notes.

### 4. Model prediction and run provenance

Predictions must never be written into reference fields. Each prediction must point to a run ID, model/provider/version, prompt/configuration hash, input packet hash, code revision, output hash and timestamp. Retrieval results, extracted units, proposition predictions and reconstructions remain separate output types.

## Target bundle layout

The following is an additive target; optional collections are introduced only when their semantics and validators are ready.

| File | Meaning | Status |
|---|---|---|
| episode.json | Episode scope, sampling and metadata | Existing |
| source_records.jsonl | Normalized source records, preserving raw acquisition payload and hashes | Adapter/CLI implemented; reproducible export smoke test added |
| evidence.jsonl | Research-curated excerpts/locators and verification state | Existing; source locator linking now separate |
| annotations.jsonl | Frozen human discourse-unit annotations and annotator provenance | Not yet populated by the new independent batch |
| claims.json | Historical/interpretive claims with evidence references | Existing |
| normative_propositions.jsonl | Versioned structured requirement states | Not yet implemented |
| changes.json | Historical/documentary and normative transition records | Existing; needs richer proposition alignment |
| relationships.jsonl | Typed issue/PR/commit/document/claim relations | Not yet implemented |
| predictions/ | Model outputs, separated by task and run | Not yet implemented |
| runs/ | Immutable run manifests, configs, metrics and logs | Experiment plan exists; no model runs yet |

## Migration and validation rules

1. Preserve all current JSON/JSONL files as immutable inputs during migration.
2. Never map claim_type=proposal directly to an author's stance without reading the annotated source unit.
3. Never treat a source-record match as proof that the source entails a claim.
4. Never equate PR merge, issue closure or a participant's meeting report with formal consensus.
5. Never infer normative_force solely from the presence of a BCP 14 string.
6. Keep record-author, attributed speaker, normative actor and author of a specification distinct.
7. Make all lossy mappings explicit in a migration report; unresolved fields remain unresolved.
8. Add tests for referential integrity, round-trip stability, stable IDs and migration counts before any bulk migration.
9. Store schema version per bundle and per annotation/prediction collection.
10. Freeze human references before generating model predictions; model output never overwrites annotation rows.

## Immediate implementation sequence

1. Keep the current bundle format in place and add the source-record collection as an optional bundle child.
2. Add strict validation for source-record and evidence-source references.
3. Build a loss-aware adapter from the legacy Pydantic object to the bundle format; do not delete the prototype.
4. Add the annotation collection and import frozen human submissions.
5. Add normative proposition and change-event records, anchored to exact document versions.
6. Only then compose model outputs and evaluation over the canonical bundle.

This decision avoids a third competing episode schema while retaining the richer concepts needed by the research design.
