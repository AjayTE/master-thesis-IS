# Stage 1 — reproducibility and pipeline validation

**Date:** 2027-01-02  
**Research branch tested:** `research/normtrace-evo-backbone` at commit `ff3c77fac0f1bbacc2dbdd362e699d954ed8417a`  
**Execution:** GitHub Actions hosted Ubuntu runner, Python 3.11.18  
**Run:** [Stage 1 validation run](https://github.com/AjayTE/master-thesis-IS/actions/runs/53333615605)  
**Overall result:** PASS

This report records executed checks, not just repository snapshots. The benchmark was rebuilt from its generator and the current NormTrace pipeline was run on the retained real HTTP Core HTTP-004 materials.

## 1. Execution summary

| Check | Result | Output |
|---|---|---|
| Restore NEH-8D source package | PASS | Archive size and SHA-256 verified; source extracted |
| NEH-8D package tests | PASS | 5 passed |
| Regenerate NEH-8D v2.0.0 | PASS | 1,200 histories and all expected tables generated |
| Corpus integrity audit | PASS | Valid; zero errors; all 4,800 proposition families have four-step chains |
| Temporal graph materialisation | PASS | 148,000 nodes, 292,000 edges |
| NLP baseline experiments | PASS | Reproduced from regenerated corpus |
| Global discussion-to-revision retrieval | PASS | 19,200 queries over 19,200 candidates |
| NormTrace project tests | PASS | 56 passed |
| Real HTTP-004 deterministic pipeline | PASS | Structural validation valid; outputs and run manifest written |

The NEH-8D source archive was reassembled to exactly 36,356 bytes and matched SHA-256:

`aa0a2ee4b4948df387a46320784c4bf5158fb93b46199eb972e85621cf4008bd`

## 2. Regenerated benchmark inventory

The generator ran with `--episodes 1200 --seed 20270102`.

| Object | Count |
|---|---:|
| Longitudinal histories | 1,200 |
| Proposition families | 4,800 |
| Discussion threads | 19,200 |
| Messages | 83,200 |
| Revision events | 19,200 |
| Proposition versions | 19,200 |
| Discussion-to-revision evidence links | 19,200 |
| Domains | 8 |
| Transition classes | 12 |

The audit reported:
- 4,800 valid four-step proposition-family chains;
- 19,200 discussion threads with ordered messages;
- 100% ground-truth discussion-to-revision link coverage;
- zero integrity errors.

The generated corpus is suitable for controlled evaluation because the generator records its transition histories. It is not a real-world standards corpus.

## 3. Reproduced NLP classification results

The current baseline uses binary unigram/bigram hashing features with Complement Naive Bayes, plus an entropy-gated two-source fusion condition. The grouped random holdout contains 15,360 training and 3,840 test examples.

| Input condition | Accuracy | Macro-F1 |
|---|---:|---:|
| Document only | 0.728 | 0.711 |
| Discussion only | 0.721 | 0.769 |
| Early fusion | 0.867 | 0.868 |
| Uncertainty-gated fusion | 0.852 | 0.891 |

The uncertainty-gated method has the highest overall macro-F1, while early fusion has slightly higher overall accuracy. This reproduces the stored baseline snapshot.

### Difficulty-stratified results

On the ambiguous subset (1,286 test cases):
- Early fusion: macro-F1 0.496.
- Uncertainty-gated fusion: macro-F1 0.594.

The generated benchmark also reports perfect 1.000 macro-F1 for discussion-only and fused methods on the explicit and implicit subsets. That pattern is unusually strong. It is recorded as a priority target for a generator/feature leakage audit before using those subset results to support any broad claim.

## 4. Retrieval results

### Within-history retrieval

TF-IDF cosine retrieval over the 16 revisions belonging to each history:

| Metric | Result |
|---|---:|
| Queries | 19,200 |
| Recall@1 | 0.1374 |
| Recall@3 | 0.3249 |
| MRR | 0.3075 |
| Random Recall@1 | 0.0625 |

### Global retrieval

Word TF-IDF cosine retrieval over the full 19,200-revision candidate pool:

| Metric | Result |
|---|---:|
| Queries | 19,200 |
| Recall@1 | 0.002292 |
| Recall@5 | 0.009740 |
| Recall@10 | 0.014688 |
| Recall@50 | 0.066510 |
| MRR | 0.008909 |
| Random Recall@1 | 0.0000521 |

Global Recall@1 is approximately 43.9 times the uniform-random baseline. Absolute Recall@1 remains low, which makes the case for better metadata-aware and semantic retrieval methods.

## 5. Graph materialisation

The controlled benchmark graph contains:

- 148,000 nodes;
- 292,000 edges;
- 1,200 history nodes;
- 4,800 proposition-family nodes;
- 19,200 proposition-version nodes;
- 19,200 discussion-thread nodes;
- 83,200 message nodes;
- 19,200 revision nodes.

## 6. Real standards application: HTTP-004

The deterministic NormTrace pipeline was executed against the retained HTTP-004 episode bundle and its source-derived discussion snapshot.

| Measure | Result |
|---|---:|
| Source discussion records | 54 |
| Curated evidence records | 9 |
| Claims | 8 |
| Curated change records | 1 |
| Lexical normative candidate sentences | 18 |
| BM25 retrieval queries | 8 |
| Retrieved hits | 40 |
| Evidence graph nodes | 73 |
| Evidence graph edges | 95 |
| Structural validation | Valid |

Evidence locator linkage:
- 4 of 9 evidence locators matched a unique collected source record by exact URL;
- 5 remained unmatched;
- none were ambiguous.

Run identifier: `NORMTRACE-3cfaecc5a21ef7c3`  
Pipeline version: `0.1.1`

This run proves that the deterministic source-normalisation, lexical candidate, BM25, provenance-linkage and graph pipeline executes on a real retained standards-development case. It does not yet test semantic proposition reconstruction or LLM-assisted extraction end to end.

## 7. Repairs made during validation

The first run surfaced three concrete issues:
1. `run_baseline_pipeline` passed a `Path` object directly to `json.loads` for `changes.json`. It now reads the file text before parsing, and the pipeline version is `0.1.1`.
2. Existing tests pointed to HTTP-001/002 fixtures omitted from the focused branch. The current integration tests now exercise the retained HTTP-004 case instead.
3. The rule-based extraction tests expected a proposition input fixture that was omitted during branch cleanup. The small fixture was restored under `tests/corpus/propositions/`.

The provenance interpretation note was also clarified to state explicitly that locator linkage does not validate semantic support.

## 8. What Stage 1 establishes

Stage 1 establishes a working, tested starting point:
- NEH-8D can be restored, regenerated, audited, graphed and evaluated from the committed source package;
- the stored NLP and retrieval baselines reproduce;
- the clean NormTrace test suite passes;
- the real HTTP-004 deterministic pipeline runs and produces an evidence graph and manifest.

## 9. Next research work

The next stage is not more infrastructure planning. It is expanding the real standards-development corpus and running the original RQ1–RQ5 methods:
1. acquire more linked discussion, issue, pull-request, commit and specification-version histories;
2. improve retrieval using record metadata and cross-links;
3. run rule-based and LLM-assisted proposition extraction over those records;
4. align the extracted propositions with specification revisions;
5. reconstruct and evaluate requirement changes with traceable evidence.

The NEH-8D baseline and HTTP-004 run now provide a reproducible starting point for that work.

No external LLM inference or paid API calls were used in Stage 1.
