# Research protocol

**Version:** 1.1-working
**Date:** 2026-12-30
**Design:** computational social science / empirical NLP benchmark with process reconstruction

## 1. Research question

How reliably can an evidence-grounded computational framework reconstruct the evolution of normative requirements from distributed technical standards-development discussions and document histories?

## 2. Research objectives

1. Retrieve relevant deliberative and documentary evidence for a candidate normative change.
2. Segment discussion into atomic claims, proposals, objections, justifications, decisions and clarifications.
3. Extract normative propositions with actor, deontic modal, action, object, conditions, scope and polarity.
4. Reconstruct how a proposition changes between proposal, deliberation, draft revision and adopted specification text.
5. Link each reconstructed change to supporting and contradicting source spans.
6. Evaluate automated components against human-validated references, including failure modes and uncertainty.

## 3. Unit of analysis

The primary unit is an **episode of normative change**, defined as a bounded sequence of records concerning a specification requirement or candidate requirement whose wording, scope, force, actor, condition, interpretation or status is proposed, disputed, clarified, adopted, rejected or left unresolved.

Nested units:

- source record: issue, comment, review, pull request, commit, meeting note, draft snapshot or RFC passage;
- discourse unit: one atomic contribution or proposition within a record;
- normative proposition: actor + modal/force + action + object + conditions/scope + polarity;
- change event: a supported difference between two proposition states;
- evidence link: a directed relation from a claim/change to a source span.

A PR is not automatically an episode, and a single issue can split into multiple episodes where the deliberation separates into distinct normative questions (as happened in the GET/DELETE case).

## 4. Corpus and sampling strategy

### Target

Aim for 30–50 episodes if source-level verification supports that breadth. Retain all 433 previously identified PR integration candidates as the screening frame, not as the final corpus. Re-verify the inherited census and preserve the original sampling seed and manifests.

### Sampling strata

Select across:

- explicit uppercase BCP 14 modal edits;
- semantic normative changes without uppercase modal edits;
- changes in actor, scope, exception, condition, or obligation target;
- changes driven by security/interoperability considerations;
- clarification or interpretation changes without intended normative force change;
- editorial-only and no-change controls;
- unresolved, reverted or split-decision episodes.

### Selection principles

1. Candidate screening must not rely solely on keyword deltas.
2. Include positive, negative and boundary cases.
3. Prefer cases with recoverable discussion + document history.
4. Avoid over-sampling a single RFC section, contributor, year or issue type.
5. Record every exclusion and the reason.
6. Do not select only easy, clearly signalled modal edits.
7. A candidate only enters the validated set once the relevant source history and target-document diff have been inspected.

### Unit separation and leakage

All records and revisions belonging to one episode must remain in the same data split. Train/dev/test splits are grouped by episode (and preferably by time window) to avoid near-duplicate leakage. If a second working group or corpus is available, treat it as external validation rather than mixing it into a random split.

## 5. Constructs and operational definitions

### Normative proposition

A proposition with an identifiable actor/role, deontic force or normative status, action, object, and relevant conditions/scope. Some propositions are expressed without BCP 14 keywords; annotators must capture candidate normative meaning without assuming every imperative is formally normative.

### Normative force

Record the exact expression and a normalized category separately. Categories include: obligation/prohibition, recommendation/recommendation against, permission/option, capability/possibility, descriptive/non-normative, unclear/contested. Preserve uppercase vs lowercase form. Under RFC 8174, the uppercase BCP 14 terms have special defined meanings only when the specification's applicability conditions are met; surface form alone does not settle context.

### Change dimensions

- modal force;
- actor/role;
- action/predicate;
- object/target;
- scope or applicability;
- condition/exception;
- polarity;
- rationale/technical constraint;
- placement/structure;
- status (proposed, contested, accepted, rejected, superseded, unresolved).

### Discourse function

Separate the function of a contribution (proposal, support, objection, rationale, clarification, question, decision/report, implementation evidence, editorial suggestion) from the author's stance toward the proposition. This avoids conflating "this comment proposes X" with "the author endorses X".

### Stance reference

Stance must identify its target: (a) a proposed normative change, (b) a technical proposition, or (c) a process/decision. Use supports, opposes, qualifies/mixed, asks/unclear, or not applicable.

### Consensus and decision evidence

Distinguish a recorded chair/working-group decision or meeting-minute decision from an individual participant's characterization, issue closure, PR merge, or silence. The latter are procedural events, not automatic consensus evidence.

## 6. Annotation plan

- Prepare one consolidated packet (target 50 discourse units) only after the first multi-episode batch is source-verified.
- Both annotators code independently on the same frozen subset before adjudication.
- Do not expose one annotator to the other's labels or model suggestions during independent coding.
- Use unitisation and construct coding as separate reliability questions. Establish matching discourse units before computing label agreement.
- Report raw agreement and suitable chance-corrected statistics (Cohen's kappa for two annotators on nominal labels; Krippendorff's alpha if missingness/multiple annotators or suitable unit treatment is needed). Do not compute a single reliability score over heterogeneous fields without defining the unit/field.
- Report prevalence and class imbalance alongside agreement; rare labels can make kappa misleading.
- Adjudicate disagreements with source evidence and keep both original labels plus adjudicated value.
- The earlier collaborative human–LLM pilot is a distinct annotation condition, not independent human-human reliability evidence.

## 7. Computational pipeline

1. Corpus ingestion and normalisation.
2. Episode-level evidence retrieval (lexical/BM25; optional embeddings/hybrid when available).
3. Discussion segmentation into atomic discourse units.
4. Extraction of claims, actors, stance targets and discourse functions.
5. Normative proposition extraction and dimension normalisation.
6. Version/commit alignment and candidate change detection.
7. Evidence graph construction with provenance and contradiction links.
8. Bounded reconstruction generation with citation/quote verification.

## 8. Evaluation

### Retrieval

Precision@k, Recall@k, MAP and nDCG where relevance labels exist. Include candidate-level recall of source records needed to reconstruct an episode.

### Extraction/classification

Per-label precision, recall and F1; macro-F1 as primary when classes are imbalanced; micro-F1 as supplementary. Report exact span match and relaxed overlap for extraction. Keep discourse segmentation metrics separate from classification metrics.

### Normative change reconstruction

Evaluate proposition attribute extraction, change type, direction, status and final-text alignment separately. Use exact/partial proposition matching with explicit adjudication rules.

### Evidence linking and generated narratives

Measure evidence-link precision/recall at claim level. Evaluate whether each factual clause is supported by cited source spans, whether attribution is correct, and whether counter-evidence is omitted. Use a human audit of generated reconstructions; lexical similarity alone is inadequate.

### Baselines

- regex / modal-keyword and diff heuristics;
- BM25 retrieval;
- BM25 + source metadata / issue-link features;
- rule-based proposition extraction;
- LLM extraction with fixed schema and retrieved evidence;
- hybrid pipeline.

### Ablations

Remove (a) issue/PR links, (b) commit ancestry, (c) modal lexicon, (d) document diff features, (e) meeting/minutes sources, and (f) human adjudication to quantify contribution.

### Robustness

Episode-held-out evaluation, time-held-out evaluation, false-positive editorial controls, non-keyword semantic changes, and sensitivity to retrieval depth / context size. Report failure categories and uncertainty, not only aggregate metrics.

## 9. Threats to validity

- Coverage bias: GitHub records and XML drafts do not capture all hallway, mailing-list, meeting or implementation discussions.
- Selection bias: issue-linked, mergeable, keyword-visible changes are easier to detect.
- Construct validity: normative force is not reducible to modal tokens.
- Attribution: comments may quote or paraphrase others; record author and attributed speaker separately.
- Consensus inference: procedural closure is not necessarily consensus.
- Temporal ordering: sync merges, rebases, draft snapshots and editor commits complicate chronology.
- Model leakage: near-identical text across versions and records can contaminate random splits.
- Human reference limitations: segmentation and interpretation can be contestable; preserve disagreement and adjudication.

## 10. Decision gates

- **Gate A — corpus viability:** at least 30 episodes with traceable deliberation and document evidence; otherwise report the verified corpus size and expand source coverage before experiments.
- **Gate B — annotation viability:** codebook stabilised and unitisation/reliability process piloted; do not train/evaluate against unresolved labels.
- **Gate C — pipeline viability:** baselines run end-to-end and tests pass before adding more complex models.
- **Gate D — evaluation viability:** held-out episode split, no record leakage, metrics and errors reproducible.
- **Gate E — paper claims:** every quantitative result reproducible; every historical claim source-linked; limitations explicit.

## 11. Research integrity

Never invent source records, annotations, metrics or tool results. Never present model-generated labels as human-validated ground truth. Report failed experiments and missing evidence. Keep raw source text, normalised records, annotations, predictions and adjudications separate and versioned.

## 12. Data ethics and minimisation

Public availability does not eliminate privacy obligations. The corpus should retain participant identifiers only where analytically necessary to reconstruct attribution or roles. Do not rank individual contributors or infer organisational influence as a side analysis unless separately justified and reviewed. Prefer stable pseudonymous IDs in annotation exports; keep public source links available for audit without reproducing personal contact data. Document the source terms and archive coverage. Follow current IETF privacy guidance and consult applicable ethics advice if the project expands into interview or participant-level research. The active 2026 IRTF draft on analysing Internet standards data highlights privacy risks in deriving individual effectiveness measures and recommends avoiding publication of specific-individual data without consent.
