# Proposition-level rule baseline evaluation v1

**Status:** diagnostic pilot evaluation, not a benchmark or population estimate.  
**Gold:** 16 adjudicated versioned propositions across HTTP-003 and HTTP-004.  
**Reference version:** frozen v1 proposition set only. The cumulative v2 set now contains 29 records (16 v1 + 13 researcher-ratified HTTP-006); this diagnostic has **not** been rerun on v2, and all reported metrics below apply only to the 16-record v1 set.  
**System:** 12 rule-based candidates from the combined pilot fixture.  
**Matching:** one-to-one exact surface matching within the same source input and immutable document version, after stripping XML wrapper tags and normalizing whitespace. RFCXML entity tokens are preserved. Semantic-field scores are conditional on a correct span match.

## Proposition span recovery

| Measure | Result |
|---|---:|
| Gold propositions | 16 |
| System candidates | 12 |
| Exact proposition matches (TP) | 11 |
| Unmatched system candidates (FP) | 1 |
| Unmatched gold propositions (FN) | 5 |
| Exact-span precision | 91.7% |
| Exact-span recall | 68.8% |
| Exact-span F1 | 78.6% |

The false positive is the Max-Forwards definition: the phrase "can be forwarded" describes a property/limit, not permission. The five false negatives are the implicit "not prohibited" permission, the procedural "Please update" instruction, and three recommendations inherited by "Similar considerations apply".

## Classification and structured fields

| Task | Result |
|---|---:|
| Exact modal-surface recovery on matched spans | 11/11 (100%) |
| Exact modal-encoding recovery on matched spans | 11/11 (100%) |
| Normative-force accuracy on matched spans | 4/11 (36.4%) |

The force confusion is revealing: six ordinary-language "can" candidates remain "unclear" instead of the adjudicated permission-or-option force; one coordinated MAY/send-or-retry candidate is classified as plain permission. The three URI recommendations and the standalone MAY permission are classified correctly.

Field evaluation uses strict, case-insensitive exact-value comparison after whitespace normalization. It is conditional on exact span matches; it does not award semantic partial credit. Unknown values such as "unclear" do not count as populated semantic predictions.

| Field | Gold values expected | Informative system values | Exact values |
|---|---:|---:|---:|
| Actor | 11 | 0 | 0 |
| Action | 11 | 0 | 0 |
| Object | 11 | 0 | 0 |
| Scope | 3 | 0 | 0 |
| Condition | 8 | 0 | 0 |
| Polarity | 11 | 0 | 0 |
| Exception | 2 | 0 | 0 |

The baseline emits "unclear" for polarity on every matched proposition; this is a raw non-null value, not a usable semantic prediction. Field coverage is consequently zero.

## Episode breakdown

| Episode | Gold | Candidates | TP | FP | FN | Precision | Recall | F1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| HTTP-003 | 9 | 8 | 8 | 0 | 1 | 100.0% | 88.9% | 94.1% |
| HTTP-004 | 7 | 4 | 3 | 1 | 4 | 75.0% | 42.9% | 54.5% |

These episode-specific figures are descriptive only. The HTTP-003 examples include successive versions of the same evolving passage; their observations are not independent.

## Interpretation

The baseline retrieves many known normative spans in this small selected pilot, but misses implicit, procedural, and context-inherited cases. Retrieving the right sentence is not equivalent to reconstructing normative meaning: modal-cue recovery is perfect on matched spans, yet force accuracy is only 36.4%, and no informative semantic-role values are emitted. This supports evaluating span recovery, modal identification, force classification, and semantic-field extraction as distinct tasks.

## Methodological cautions

- This set is small, positive-enriched and purposively sampled; it is not a random corpus sample.
- The 16 propositions include three context-inherited propositions. Their normative antecedents are in a preceding paragraph, while the model-facing control input contains only the target "Similar considerations apply" sentence. A local-sentence extractor cannot recover the antecedent text without a context-expansion step.
- Four HTTP-003 observations are successive versions of one evolving paragraph. Reported metrics are not population estimates and should not be given inferential confidence intervals.
- Exact matching gives no partial credit for near matches or paraphrases. Semantic fields are scored only after exact span matching.
- The baseline replay fixtures were committed using an offline mirror of the source logic. The repository CLI and pytest suite have not been executed in this environment. No fresh package-execution claim is made.
- No confidence intervals, significance tests, or generalisation result are reported.

## Reproduction

Use scripts/evaluate_proposition_baseline.py with the adjudicated proposition JSONL, span-provenance JSONL, method propositions.jsonl, and task_results.jsonl. The same evaluator is intended to score future NLP and LLM runs without method-specific metric definitions.
