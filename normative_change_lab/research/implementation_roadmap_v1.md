# Research and engineering roadmap — end-to-end normative change reconstruction

**Working research question**

How reliably can an evidence-grounded computational framework reconstruct the evolution of normative requirements from distributed technical standards-development discussions and document histories?

**Ambition:** a research-grade software framework, a carefully curated and independently evaluated dataset/benchmark, and a substantial empirical paper. The target remains approximately 30–50 well-evidenced episodes if source verification supports that scale. It is not a quota.

## 1. Why this is a substantial research programme

The project is not simply extracting modal keywords or summarising issue threads. It studies a difficult traceability problem across different genres and time scales: a proposal in an issue, objections in comments, review requests, meeting decisions, commits, successive draft text and a published standard may all encode different parts of the history.

The principal contribution should be empirical and methodological: establish which parts of this reconstruction can be automated reliably, under what evidence conditions, and where models fail. The software is the instrument that makes those claims testable and reproducible.

## 2. Current evidence and asset inventory

The following are real repository assets, not claims that the final research is complete:

| Asset | Current state | Limitation to retain |
|---|---|---|
| HTTP Core history census | Earlier scan reports 5,227 XML commits, 433 PR integration candidates and 433 PRs with net spec XML changes | Counts are inherited and must be reproduced from manifests/raw history before publication |
| Candidate review frame | 48 candidate/issue records in the current screening frame; 40 provisional linkage groups reported | Neither 48 nor 40 is a validated count of independent episodes |
| Structured corpus | 9 episode bundles; 45 claims; 49 evidence records; 12 proposed changes | Structural validity is not semantic validation |
| Additional prospects | 7 separate prospect memos (HTTP-P010–P016) | Not yet complete dossiers |
| HTTP-001 raw discussion collection | 127 GitHub records across 8 record types; 9 target-file PR commit rows; patch files for PR #250/#300 | Source collection is not human-validated; commit lineage in parts of the structured dossier remains inherited |
| Existing methods | BM25, keyword extraction, structural evidence graph, basic metrics and CLI scripts | Baselines only; no model-effectiveness result exists |
| Annotation work | Codebook and templates, collaborative pilot and separate second-annotator work documented | Current pilot does not establish clean two-human inter-annotator reliability |
| Research design | Research protocol, experiment plan, literature map, quality gates and claim ledger | Must be reconciled and versioned as the experiment design is refined |

The current readiness profile contains 33 primary-source-viewed records (including five newly added HTTP-003/004 commit-patch records), 5 final-standard records, 1 participant-reported account and 10 inherited records. The inherited 10 still require renewed verification. The 10 inherited items require renewed source verification before being used as final evidence.

## 3. Workstreams

### Workstream A — source and corpus integrity

**Goal:** a defensible, versioned empirical corpus with explicit inclusion/exclusion logic.

1. Reproduce the inherited candidate census and record code/version/input hashes.
2. Recover metadata for the candidate register and resolve duplicate issue/PR references into independent episode streams.
3. Apply the same source-quality gate to all candidates: initiating discussion, substantive debate/counter-evidence, recoverable document history, before/after normative text, and traceable evidence.
4. Include positive changes, semantic/non-keyword changes, clarification/editorial cases, no-change controls and unresolved cases.
5. Build complete dossiers in batches rather than conducting one case-at-a-time user reviews.
6. Aim for 30–50 verified episodes only if enough candidates meet the quality gate. Record exclusions and boundary decisions.

**Exit gate:** each included episode has source inventory, source verification, documentary timeline, before/after text, atomic claims, counter-evidence, uncertainty and a documented screening decision.

### Workstream B — annotation and construct validity

**Goal:** define what the system is expected to reconstruct before comparing models.

The annotation framework should distinguish:

- discourse segmentation and atomic proposition boundaries;
- discourse function (proposal, support, objection, counterargument, clarification, decision, report);
- stance and its target;
- record author, quoted/attributed actor and actor role;
- requirement dimensions (actor, force, action, object, scope, condition, polarity and exception);
- temporal status and relation to a document version;
- evidence role, including support, contradiction, context and process-only evidence.

Existing pilot labels are valuable as development material, but the benchmark must have a frozen codebook and a clearly documented human reference process. A fresh subset should be independently double-coded by humans. The collaborative human–LLM condition must remain separate from independent human annotations. Adjudicate disagreements only after preserving both original annotations.

**Exit gate:** codebook versioned; sampling and adjudication rules frozen; independent annotations retained; agreement and disagreement reported by field; unclear cases documented rather than forced into categories.

### Workstream C — computational pipeline

**Goal:** implement an auditable workflow from raw sources to evidence-grounded reconstruction.

The components should be independently testable and then composed:

1. ingestion and source normalization;
2. source linking and provenance-aware retrieval;
3. discussion segmentation and proposition extraction;
4. actor, stance and argument identification;
5. normative proposition extraction and dimension decomposition;
6. cross-version requirement alignment and change classification;
7. evidence-grounded synthesis with citations to source IDs;
8. traceability graph construction and quality checks.

Develop simple baselines first, then LLM and hybrid conditions. Preserve the existing BM25 and rule-based systems as reproducible baselines. Do not make an LLM the only path through the pipeline.

**Exit gate:** one command/configuration can reproduce a complete episode-level run; each transformation is versioned; errors are explicit; source and reference data are never overwritten by predictions.

### Workstream D — experimental evaluation

**Goal:** demonstrate what works, where, and why.

| Research task | Baseline comparison | Core evaluation |
|---|---|---|
| Evidence retrieval | Keyword vs BM25 vs metadata/hybrid | Recall@k, Precision@k, MRR, MAP, nDCG |
| Discourse/proposition extraction | Rules vs structured LLM vs hybrid | Span P/R/F1; field-level macro-F1 |
| Actor/stance/argument | Rules or simple classifier vs LLM | Per-class F1; attribution accuracy; confusion analysis |
| Normative structure | Keyword-only vs structured proposition extraction | Actor/force/action/object/scope/condition field scores |
| Temporal change | Text diff vs modal diff vs proposition alignment | Detection F1; change-dimension and direction accuracy |
| Evidence-grounded reconstruction | Fixed evidence packet across model conditions | Claim support, source validity, attribution, temporal order, counter-evidence coverage, unsupported-claim rate |

Ablations should remove or mask specific evidence families (issue links, PR reviews, commit history, meeting records, versioned text, counter-evidence) to quantify which sources actually contribute. Use episode-grouped splits. Sibling or near-duplicate episodes must not cross train/test boundaries. A time-aware task must not expose future document versions to the reconstruction model.

**Exit gate:** model/prompt/input/code versions recorded; held-out results produced; field-level metrics, confidence intervals where defensible, error taxonomy and representative failures documented. No model scores are reported until they are actually run.

### Workstream E — robustness, transfer and publication

**Goal:** establish scope and limits of the method.

1. Stress-test non-keyword normative changes, implicit scope shifts and changes without uppercase BCP 14 terms.
2. Evaluate editorial/no-change controls to measure false positives.
3. Analyse complex cases with multiple actors, separate issue streams, conflicting rationales and partial adoption.
4. Assess source incompleteness, retrieval omissions and uncertainty calibration.
5. Only after the HTTP Core benchmark is stable, test transfer to a second standards-development setting if access and comparable source histories exist.
6. Release software, codebook, dataset documentation, experiment manifests, result tables and an explicit limitations record.

**Exit gate:** claims in the paper match the tested corpus and experimental evidence; all release artefacts are versioned and reproducible.

## 4. Immediate execution order

The work should proceed in substantive batches, with each batch leaving behind working artefacts.

| Batch | Main work | Concrete output |
|---|---|---|
| 0 — engineering baseline | Protect a development branch; CI; correct foundational extraction bugs | Branch-specific commits and passing automated tests |
| 1 — connect existing assets | Build source-record adapter; map raw collector fields to the research bundle; record hashes and collection provenance | Reproducible normalized HTTP-001 source-record export |
| 2 — corpus audit | Profile all nine dossiers and seven prospects; identify inherited evidence, missing sources, duplicate streams and incomplete before/after records | Corpus coverage matrix and prioritized verification queue |
| 3 — candidate expansion | Work through the 48-record frame and wider census in batches; recover source and document lineage | Verified inclusion/exclusion register and additional dossiers |
| 4 — schema and annotation freeze | Reconcile the legacy Pydantic schema with the episode bundle; finalize annotation constructs and independent coding sample | One canonical data contract, frozen codebook and benchmark v1 |
| 5 — integrated baselines | Retrieval, rule-based extraction, proposition alignment and evidence graph in one reproducible runner | End-to-end baseline outputs for pilot episodes |
| 6 — LLM conditions | Add provider-neutral model adapters, constrained output validation and prompt/version logging | Recorded LLM and hybrid experiment outputs |
| 7 — evaluation and ablation | Run grouped held-out experiments, error analysis and robustness checks | Evaluation tables, figures, failure analysis and reproducibility manifest |
| 8 — synthesis and release | Write the paper around demonstrated results; package software/data/documentation | Research paper, software release and dataset/benchmark release |

## 5. Research quality rules

- Never call an episode validated because an issue closed or a PR merged.
- Never infer Working Group consensus from one participant's report of room sentiment.
- Never equate keyword change with semantic normative change.
- Never equate structural link validation with evidence entailment.
- Never use model-generated labels as gold annotations.
- Never use records from one episode on both sides of an evaluation split.
- Never claim cross-standard generalization from an HTTP Core-only study.
- Keep all inherited counts and prior-session reconstructions labelled until reverified.
- Preserve exclusions, failed runs, and negative results.
- Prefer a smaller high-quality benchmark to inflating the episode count, while retaining the ambition to expand substantially.

## 6. What success looks like

A strong MSCA/predoc-facing research portfolio would demonstrate more than a working demo: a clear original research question, a defensible dataset design, an explicit construct and annotation framework, nontrivial NLP/LLM methods, controlled comparative evaluation, a reproducible software artifact, careful source/data stewardship, and a nuanced account of limitations and failure modes.

The headline result should not be "we used an LLM to summarise standards discussions." It should be a precise, evidence-backed account of which traceability and normative-reconstruction tasks can be automated, which evidence types matter, and where model-assisted interpretations remain unreliable.
