# Proposition-level rule baseline evaluation v1

**Status:** diagnostic pilot evaluation, not a benchmark or population estimate.
**Gold:** 16 adjudicated versioned propositions across HTTP-003 and HTTP-004.
**System:** 12 rule-based candidates from the combined pilot fixture.
**Matching:** one-to-one exact surface matching within the same source input and exact document version, after stripping XML wrapper tags and normalizing whitespace. RFCXML entity tokens are preserved.

## Results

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
| Normative-force accuracy on exact-span matches | 36.4% (4/11) |

The false positive is the Max-Forwards definition: the phrase can be forwarded describes a property/limit, not a permission. The five false negatives are the implicit not-prohibited permission, the procedural Please update instruction, and three recommendations inherited by Similar considerations apply.

## Semantic field coverage

The baseline emits no actor, action, object, scope, condition, or exception values. It emits a polarity value for every matched proposition, but that value is the uninformative label unclear rather than the positive gold polarity. Field population coverage is 0/11 for actor, 0/11 for action, 0/11 for object, 0/3 for scope, 0/8 for condition, 11/11 for polarity (but semantically uninformative), and 0/2 for exception. These are coverage figures, not field-accuracy scores. This is a deliberate boundary of the cue-and-span baseline, not a failed extraction of values it attempted to produce.

## Force classification

Only 4 of 11 exact-span matches have the same force label as the adjudicated reference. The three URI recommendations are classified correctly, as is the explicit MAY permission in the initial HTTP-003 version. Plain-text can candidates remain unclear, and the MAY governing the coordinated send-or-retry alternative is classified as permission rather than permission_or_option.

## Interpretation and limitations

The baseline retrieves many known normative spans in this small selected pilot, but misses implicit, procedural, and context-inherited cases. Retrieving a span is not equivalent to reconstructing normative meaning: force accuracy is substantially lower, and semantic roles are not populated. Passage detection, proposition span recovery, force classification, and semantic-field extraction must therefore be evaluated as distinct tasks.

Four HTTP-003 observations are successive versions of the same evolving passage and are not independent. The sample is positive-enriched and purposively selected. Exact matching does not award partial credit for near matches or paraphrases. Three context-inherited propositions are retained in the end-to-end target but cannot be detected from their target sentence alone by a local cue baseline. No confidence intervals or significance tests are reported.

The result is based on the committed candidate and task-result fixtures, not a fresh execution of the Python CLI or test suite. Those remain to be executed when repository execution is available.

## Reproduction

Use scripts/evaluate_proposition_baseline.py with the adjudicated proposition JSONL, span-provenance JSONL, baseline propositions.jsonl, and task_results.jsonl.