# Stage 2 — real HTTP Core corpus expansion and execution

**Date:** 2027-01-02  
**Branch:** `research/normtrace-evo-backbone`  
**Validation run:** [GitHub Actions — Stage 2 final validation](https://github.com/AjayTE/master-thesis-IS/actions/runs/53337556244)  
**Run result:** PASS  
**Tests:** 56 passed

## 1. Outcome

Stage 2 expanded the real HTTP Core corpus from the five seed histories (HTTP-003, HTTP-004, HTTP-006, HTTP-007 and HTTP-010) to **14 episode bundles**. Nine new cases, HTTP-011 through HTTP-019, were acquired from the public `httpwg/http-core` repository and processed through the deterministic NormTrace pipeline.

The new batch contains eight episodes with a linked specification change and one discussion-only control where no specification edit was identified.

| Measure across the nine new cases | Total |
|---|---:|
| Public source records | 345 |
| AI-assisted structured proposition/claim records | 31 |
| Evidence locator records | 43 |
| Change records | 13 |
| Selected immutable specification commit patches | 21 |
| Exact patch-derived before/after contexts | 57 |
| Lexical normative candidate sentences | 207 |
| BM25 retrieval queries | 31 |
| Retrieved candidate hits | 307 |
| Evidence graph nodes | 462 |
| Evidence graph edges | 672 |

All nine pipelines completed. All nine episode bundles passed structural validation. All 43 evidence locators matched a unique collected source record by exact URL; there were zero ambiguous or unmatched locators. All 21 selected commit patches loaded without an inventory-size mismatch.

An exact URL match means the locator was connected to a collected source record. It does not by itself establish that the source semantically supports the associated claim.

## 2. New cases

| Episode | Issue → PR | Topic and documentary change | Source records | Claims | Change events |
|---|---|---|---:|---:|---:|
| HTTP-011 | #904 → #906 | GET/HEAD/DELETE content: conditions for the client SHOULD NOT and an origin-server recommendation against relying on private agreements | 45 | 3 | 1 |
| HTTP-012 | #788 → #812 | URI normalisation: any HTTP component MAY normalise; distinct resources SHOULD NOT use equivalent normalised URIs | 23 | 3 | 1 |
| HTTP-013 | #687 → #787 | Semantic conformance: removal of a semantic-falsity MUST NOT and addition of a limited recipient MAY workaround | 14 | 3 | 1 |
| HTTP-014 | #53 → #299 | Whitespace semantics: explicit OWS/RWS equivalence and MAY replacement; BWS no-semantics and MAY removal | 23 | 3 | 1 |
| HTTP-015 | #165 → #337 | Cache storage and updates: storage exceptions, proxy-specific fields, trailer handling and 304 update exceptions | 95 | 5 | 3 |
| HTTP-016 | #16 → #219 | Trailer fields: sender/recipient MUST NOT constraints plus server SHOULD NOT and sender SHOULD guidance | 89 | 5 | 3 |
| HTTP-017 | #980 → #985 | Accept-Encoding: condition the response-without-content-coding SHOULD on a non-empty field and identity acceptability | 17 | 2 | 1 |
| HTTP-018 | #1113 → no linked PR | Content-Length/Transfer-Encoding discussion; retained as a no-document-change interpretation control | 9 | 3 | 0 |
| HTTP-019 | #836 → #557 | Field-line recombination: revised single/repeated field value rules and a version-independent HTTP message abstraction | 30 | 4 | 2 |

The cases cover more than modal substitutions: changes include conditions, scope, actors, semantic permissions, exception handling, field-composition rules and the abstraction used to describe messages.

## 3. Acquired source material

For each case, the repository now contains:
- the original issue record and issue comments;
- the linked pull-request record and discussion/review contributions, where applicable;
- PR commit metadata and parent links;
- exact per-file XML patch snapshots for the affected specification documents;
- selected immutable commit patches with full commit SHAs;
- a flattened source snapshot and collection manifest;
- an episode bundle with claims, evidence locators, change records and versioned before/after contexts.

Paths:

- `data/real/http_core/source_collections/HTTP-011` through `HTTP-019`
- `data/real/http_core/source_snapshots/HTTP-011` through `HTTP-019`
- `data/real/http_core/episodes/HTTP-011` through `HTTP-019`

The discussion-only HTTP-018 control has no commit inventory or version transition by design.

## 4. Pipeline execution

The final validation ran on a hosted Ubuntu GitHub Actions runner with Python 3.11. It installed the repository package, ran the full NormTrace test suite, then executed each episode with:

```bash
PYTHONPATH=src python scripts/normtrace/run_episode_pipeline.py \
  --episode-dir data/real/http_core/episodes/HTTP-011 \
  --source-jsonl data/real/http_core/source_snapshots/HTTP-011/complete_collection/discussion_records.jsonl \
  --output-dir /tmp/normtrace-stage2/HTTP-011 \
  --repository httpwg/http-core \
  --top-k 10
```

For episodes with a selected Git inventory, the run additionally passed `--git-inventory-json`. The collection ID was read from the source manifest rather than overridden by a generated episode number.

Each run produced:
- normalised source records;
- evidence-to-source locator links;
- lexical normative candidate sentences;
- BM25 retrieval rankings for the curated claims;
- parsed Git document-change records;
- an evidence graph;
- structural validation output;
- a run summary and immutable run manifest.

### Per-episode run results

| Episode | Sources | Claims | Evidence links matched | Commit patches | Lexical candidates | Graph nodes | Graph edges | Validation |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| HTTP-011 | 45 | 3 | 5/5 | 2 | 40 | 57 | 76 | Valid |
| HTTP-012 | 23 | 3 | 5/5 | 2 | 20 | 35 | 55 | Valid |
| HTTP-013 | 14 | 3 | 5/5 | 2 | 3 | 26 | 46 | Valid |
| HTTP-014 | 23 | 3 | 4/4 | 3 | 19 | 35 | 53 | Valid |
| HTTP-015 | 95 | 5 | 5/5 | 4 | 42 | 113 | 155 | Valid |
| HTTP-016 | 89 | 5 | 6/6 | 3 | 36 | 107 | 146 | Valid |
| HTTP-017 | 17 | 2 | 4/4 | 2 | 6 | 27 | 44 | Valid |
| HTTP-018 | 9 | 3 | 4/4 | 0 | 33 | 17 | 25 | Valid |
| HTTP-019 | 30 | 4 | 5/5 | 3 | 8 | 45 | 72 | Valid |

## 5. What these runs establish

The real-source ingestion and deterministic baseline now operate across nine additional, heterogeneous HTTP Core histories, including one no-change control. Each is connected to its source records and produces a graph and reproducible run manifest.

The lexical candidate counts are candidate-generation outputs, not validated propositions. The BM25 hits are ranked candidates, not relevance-scored retrieval results. This stage did not measure RQ1 retrieval recall or MRR against a held-out relevance set, did not benchmark claim extraction accuracy, and did not calculate semantic change-classification F1.

The 31 structured claims and 13 change records were AI-assisted interpretations prepared from the captured issue discussions and exact specification diffs. The pipeline run itself used the deterministic source-normalisation, lexical extraction, BM25, provenance-linkage and graph components; its manifest records `llm_inference: false`. No paid model API or external LLM batch call was used.

## 6. Reproducibility artefact

The [executed GitHub Actions run](https://github.com/AjayTE/master-thesis-IS/actions/runs/53337556244) passed all checks and uploaded a 90-file per-episode output archive. The archive contains each run's source records, retrieval output, candidate output, Git history, evidence graph, validation, summary, manifest and execution log.

The run artifact is named `normtrace-stage2-final-real-http-core-runs`; its GitHub Actions retention expires on 2027-02-01. A copy was exported for this research session as `stage2_real_http_core_runs.zip`.

## 7. Stage 2 completion and next stage

**Stage 2's initial corpus-expansion deliverable is complete.** The working real corpus now contains 14 episode bundles, and all nine additional bundles execute successfully.

The next stage is the actual RQ1–RQ3 experimental work:
1. build query/relevance pairs from the issue, discussion, commit and version links and compare lexical, metadata-aware and hybrid retrieval;
2. run rule-based and LLM-assisted proposition extraction over the acquired records and compare field-level outputs;
3. align discussion propositions with exact document-version changes and evaluate proposition identity and semantic change classification.

The deterministic pipeline output is the reproducible data-processing baseline for those experiments, not the final answer to the original research question.
