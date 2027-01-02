# Stage 3 — retrieval and proposition extraction protocol v1

**Date:** 2027-01-02  
**Implementation:** `scripts/normtrace/run_stage3_experiments.py`  
**Execution:** [GitHub Actions run 53342457991](https://github.com/AjayTE/master-thesis-IS/actions/runs/53342457991)  
**Status:** deterministic initial baseline executed; live LLM condition not run.

## 1. Scope

Stage 3 begins the original RQ1–RQ3 empirical work through three independent diagnostics:

1. evidence-source retrieval over the nine newly collected HTTP Core episodes;
2. rule-based normative-cue extraction against the existing 82-row proposition reference set;
3. adjacent-version proposition alignment candidate recall against the available adjudicated relation edges.

Patch-hunk cue extraction is additionally reported as an exploratory coverage diagnostic.

The tasks are not collapsed into one score. Each has a separate input population, reference source, evaluation unit and interpretation boundary.

## 2. Retrieval experiment

### 2.1 Unit and candidate pool

The query unit is one structured claim from an episode bundle. There are 31 queries across HTTP-011–HTTP-019.

For each query, the candidate pool consists of every normalized source record collected for that same episode. Pool sizes range from 9 to 95 records. Cross-episode candidates are not included.

A source record is relevant when it is the source record connected to one of the claim's curated `evidence_ids` through the Stage 2 evidence-to-source locator table. This creates 71 positive claim-to-source links across the 31 queries.

These positive links are inherited from the current evidence curation. The labels are not exhaustive human judgements over every candidate document. The experiment therefore measures recovery of known linked sources inside an episode, not open-world discovery or fully adjudicated retrieval relevance.

### 2.2 Methods

**Text-only BM25** uses the existing `normtrace.retrieval.BM25` implementation over the normalized source-record text.

**Fielded BM25** uses the new `normtrace.metadata_retrieval.FieldedBM25` implementation and scores fields independently before weighted fusion:

| Field | Weight |
|---|---:|
| Title | 2.0 |
| Body / contribution text | 1.0 |
| Record metadata (type, event, path, labels) | 0.5 |

Both methods use BM25 parameters (k_1=1.5), (b=0.75). These are fixed baseline settings, not tuned optimum values.

The ranked list includes zero-score candidates in deterministic identifier order so that precision denominators represent the full candidate pool consistently.

### 2.3 Metrics

Report mean query-level MRR, Recall@1/3/5/10, Precision@5 and nDCG@10. Multi-positive relevance is supported. A query with multiple source records linked by evidence IDs has multiple relevant candidates.

Results are also reported per episode. Episode-level differences must not be interpreted as population estimates; the cases are purposively selected and query counts are small.

## 3. Rule-based proposition-cue experiment

### 3.1 Reference set and inputs

The input reference is the researcher-ratified v6 proposition set: 82 proposition records across HTTP-003, HTTP-004, HTTP-006, HTTP-007 and HTTP-010. The clean research branch contains a complete 82-row provenance sidecar mapping each reference proposition to its source input/version and exact source span.

Each extraction input contains exactly one known proposition surface, not a complete document or surrounding paragraph. The experiment is therefore a **positive-span-conditioned cue diagnostic**. It tests whether lexical rules recover the expected sentence/cue from a supplied proposition-bearing span. It cannot estimate full-document proposition recall or document-level false-positive rates.

### 3.2 Conditions

- **BCP 14 plus lowercase candidates:** uppercase BCP 14 forms, lowercase/mixed-case variants and the prose auxiliary `can` are emitted as candidate cues. Non-uppercase cues retain unclear force.
- **Uppercase BCP 14 only:** lowercase and prose-`can` candidates are disabled.

Both conditions use the same exact source spans, proposition schema, one-to-one span evaluator and task-result contract.

### 3.3 Scoring

The evaluator matches exact normalized proposition surface text within the same input and immutable version. It reports exact-span candidate precision, recall and F1.

The rule baseline intentionally leaves actor, action, object, scope, condition and exception unfilled. These fields are not an extraction target in this baseline and are not scored as semantic-field failures.

The current evaluator's modal/force pairing is based on exact span and version, not a separate modal-cue identity key. Where one sentence contains multiple modal cues, its reported modal-force diagnostic can be ambiguous. Therefore modal-force values in the raw run artifact are not headline results in this protocol; the principal rule results are candidate span precision/recall/F1 and candidate counts.

## 4. Patch-context cue extraction

The selected immutable commit patch inventories provide 57 before/after contexts from HTTP-011–HTTP-019. Each context is materialized into a before-side and after-side input, giving 114 patch-hunk text inputs.

The rule baseline generates lexical/RFCXML cue candidates over these contexts. Candidate count and candidate-input coverage are descriptive only. These are selected diff hunks, not whole documents, and this population has no exhaustive proposition gold labels.

## 5. Proposition alignment candidate experiment

The conservative lexical aligner is run on the 82 versioned proposition records using:
- minimum SequenceMatcher similarity: 0.25;
- maximum candidates per before proposition: 5;
- same episode and document;
- adjacent supplied version orders only.

The available adjudicated edge reference contains 22 proposition relations from HTTP-006 (9), HTTP-007 (4) and HTTP-010 (9). The primary diagnostic is recall of these known edges in the candidate set.

Candidate precision is not scored because non-edge proposition pairs are not exhaustively adjudicated. The aligner does not assign semantic identity, change class or direction. It produces a review-candidate set only.

## 6. Reproducibility

The final run:
- installs the repository package on Python 3.11;
- runs the full test suite;
- reruns the deterministic source/link pipeline on HTTP-011–HTTP-019;
- executes the Stage 3 script;
- writes query-level retrieval results, proposition candidates, patch-context candidates, alignment candidates, aggregate metrics and manifests;
- uploads the full run outputs as a GitHub Actions artifact.

The run used no live LLM inference and no paid API calls. The provider-neutral LLM extraction runner remains a separate future experiment condition.

## 7. Prespecified interpretation

Do not claim:
- that positive evidence locator links are exhaustive relevance judgements;
- that positive-span-conditioned cue recovery is full-document extraction performance;
- that unfilled semantic fields have been extracted;
- that candidate alignment recall is semantic change-classification accuracy;
- that the nine purposively collected episodes support population generalization;
- that any Stage 3 output is an LLM score.

The next method-development increment is to strengthen the retrieval relevance pool and evaluate context-aware semantic extraction/alignment under the same frozen inputs and versioned manifests.
