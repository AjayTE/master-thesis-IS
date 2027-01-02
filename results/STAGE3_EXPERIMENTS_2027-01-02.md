# Stage 3 — initial retrieval and extraction experiments

**Date:** 2027-01-02  
**Branch:** `research/normtrace-evo-backbone`  
**Validation:** [GitHub Actions run 53342457991](https://github.com/AjayTE/master-thesis-IS/actions/runs/53342457991)  
**Result:** PASS — 62 tests passed; all nine expanded source pipelines reran; the Stage 3 experiment script completed.  
**LLM inference:** none. **Paid API calls:** zero.

## 1. Scope and outcome

Stage 3 began the original RQ1–RQ3 empirical work through three independent diagnostics: evidence-source retrieval over HTTP-011–019, deterministic rule-based proposition-cue extraction against the 82-row v6 reference set, and adjacent-version proposition alignment against the currently available adjudicated relation edges. A patch-hunk cue extraction diagnostic was also run.

These are initial baselines, not held-out generalization results or a full end-to-end reconstruction score.

## 2. Evidence-source retrieval

The experiment used 31 claim queries across nine new HTTP Core episodes and 345 episode-local source records. It had 71 positive claim-to-source links, inherited from the current curated evidence IDs and Stage 2 source-locator mappings.

| Metric (mean over queries) | Text-only BM25 | Fielded BM25 |
|---|---:|---:|
| MRR | 0.377990 | 0.387285 |
| Recall@1 | 0.123656 | 0.131720 |
| Recall@3 | 0.209677 | 0.185484 |
| Recall@5 | 0.241935 | 0.217742 |
| Recall@10 | 0.397849 | 0.389785 |
| Precision@5 | 0.109677 | 0.096774 |
| nDCG@10 | 0.302197 | 0.294646 |

Fielded BM25 scored title, body and record metadata separately with fixed weights 2.0/1.0/0.5. Both methods used (k_1=1.5), (b=0.75).

The comparison is mixed. Fielded BM25 slightly improves MRR and Recall@1, but lowers Recall@3/5/10, Precision@5 and nDCG@10. It does not show a consistent retrieval improvement. The per-episode table below also shows substantial variation:

| Episode | Queries | BM25 MRR | Fielded MRR | BM25 R@5 | Fielded R@5 |
|---|---:|---:|---:|---:|---:|
| HTTP-011 | 3 | 0.0602 | 0.0598 | 0.000 | 0.000 |
| HTTP-012 | 3 | 0.4127 | 0.4127 | 0.167 | 0.167 |
| HTTP-013 | 3 | 0.7083 | 0.7222 | 0.500 | 0.333 |
| HTTP-014 | 3 | 0.0733 | 0.0733 | 0.000 | 0.000 |
| HTTP-015 | 5 | 0.2825 | 0.2272 | 0.150 | 0.100 |
| HTTP-016 | 5 | 0.4114 | 0.4113 | 0.333 | 0.333 |
| HTTP-017 | 2 | 0.5000 | 0.7500 | 0.375 | 0.375 |
| HTTP-018 | 3 | 0.4476 | 0.4476 | 0.500 | 0.500 |
| HTTP-019 | 4 | 0.5354 | 0.5417 | 0.208 | 0.208 |

**Interpretation boundary:** relevance is defined as recovery of source records already connected to the claim's curated evidence IDs. These are positive-only labels, not exhaustive human judgments over the candidate pool. This evaluates recovery of known links within an episode, not open-world discovery. Queries are AI-assisted structured claim text, not independently authored blind queries.

## 3. Rule-based proposition-cue extraction

The diagnostic used 82 researcher-ratified propositions across HTTP-003, HTTP-004, HTTP-006, HTTP-007 and HTTP-010. The clean research branch now contains all 82 associated provenance rows.

Each input contained exactly one known gold proposition surface, not a complete document or surrounding paragraph. The results are therefore positive-span-conditioned cue diagnostics, not full-document extraction metrics.

| Rule condition | Candidates | TP | FP | FN | Precision | Recall | F1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| BCP 14 + lowercase + prose `can` | 86 | 75 | 11 | 7 | 0.8721 | 0.9146 | 0.8929 |
| Uppercase BCP 14 only | 66 | 66 | 0 | 16 | 1.0000 | 0.8049 | 0.8919 |

Adding lowercase/prose candidates recovers nine additional gold spans but introduces eleven extra candidates. The F1 values are nearly identical. Broader lexical coverage raises recall but introduces ordinary-language false positives.

The rule baseline intentionally leaves actor, action, object, scope, condition and exception unfilled. It does not perform semantic decomposition. Modal-force figures in the raw run are not headline results because the current evaluator matches by sentence surface and version; a single sentence can contain multiple modal cues, making cue-specific pairing ambiguous.

## 4. Patch-context extraction

The selected commit patches supplied 57 before/after contexts, expanded into 114 text inputs (57 before and 57 after). The rule baseline produced 148 cue candidates across 64 inputs, an input coverage of 56.14%.

This is descriptive only: the inputs are selected patch hunks, not complete specification documents, and this population has no exhaustive proposition gold labels.

## 5. Proposition alignment candidates

The lexical aligner generated 144 candidate edges from the 82 versioned proposition records, with a 0.25 sequence-similarity threshold and at most five successors per before-proposition.

Against the 22 currently committed adjudicated relation edges from HTTP-006, HTTP-007 and HTTP-010:

| Episode | Adjudicated edges | Candidate hits | Recall@5 |
|---|---:|---:|---:|
| HTTP-006 | 9 | 3 | 0.3333 |
| HTTP-007 | 4 | 2 | 0.5000 |
| HTTP-010 | 9 | 6 | 0.6667 |
| **Total** | **22** | **11** | **0.5000** |

Candidate precision is not calculated because non-edge proposition pairs are not exhaustively adjudicated. The aligner assigns no semantic direction or change class. The result is recall of the known edge subset only, not a full lineage score. The 144 candidates include substantial one-to-many and many-to-one ambiguity, supporting its current use as a review-candidate generator rather than an identity resolver.

## 6. Reproducibility

The successful [GitHub Actions run](https://github.com/AjayTE/master-thesis-IS/actions/runs/53342457991) ran 62 tests and reran all nine source pipelines before performing the experiments. Its artifact contains query-level rankings, rule-extraction outputs, patch-context candidates, 144 alignment candidates, per-episode graphs and run manifests.

- [Stage 3 protocol](../docs/normtrace/stage3_experiment_protocol_v1.md)
- [Machine-readable aggregate results](stage3_2027-01-02/summary.json)
- [Full Actions run and artifact](https://github.com/AjayTE/master-thesis-IS/actions/runs/53342457991)

## 7. What remains

Stage 3 provides executable baselines and an initial measured comparison for retrieval, cue extraction and proposition alignment. It does not establish exhaustive retrieval quality, full-document extraction performance, semantic-field extraction accuracy, semantic change-classification accuracy, end-to-end reconstruction accuracy, live LLM performance, graph-learning performance or cross-domain transfer.

The next increment should strengthen retrieval relevance coverage, introduce contextual/paragraph-level extraction inputs, and compare the rule baseline with structured LLM extraction using a no-cost inference route. Alignment needs broader adjudicated positive and negative edge coverage before precision or F1 can be reported.

**Initial deterministic Stage 3 baseline experiments: executed and reproducible.**
