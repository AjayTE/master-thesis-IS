# Shared extraction-method comparison protocol v1

## Purpose

This protocol defines how deterministic rules, a conventional NLP comparator, and an LLM extractor will be compared on the same evidence-grounded normative-proposition task. It is a pre-specified engineering/evaluation contract, not a formal preregistration or a report of three completed experiments.

## Current pilot inventory

- 17 model-facing passages: seven versioned development inputs and ten separately sampled controls.
- 16 adjudicated propositions across two episodes and six document versions.
- The frozen v1 proposition pilot remains 16 records for the original baseline diagnostic. A cumulative v2 reference file now preserves those 16 records and adds 13 source-grounded HTTP-006 propositions (29 cumulative records); the new HTTP-006 references have not been included in, or scored by, the original baseline diagnostic.
- 13 direct proposition spans plus three context-inherited propositions.
- Four HTTP-003 inputs are successive checkpoints of one evolving paragraph, not four independent examples.
- The three inherited propositions point to an antecedent paragraph not included in the corresponding single-paragraph control input.

The pilot is sufficient to expose task boundaries and test the evaluator. It is not large or independent enough to train a supervised sequence model, tune a general-purpose NLP system, estimate population performance, or make a robust held-out generalisation claim.

## Methods and status

| Method | Intended role | Current status |
|---|---|---|
| Deterministic cue baseline | RFCXML/BCP 14 and prose cue candidate retrieval | Implemented; diagnostic replay scored |
| Conventional NLP comparator | Shallow linguistic features / structured patterns for candidate and role extraction | Not yet implemented or scored |
| LLM structured extractor | Zero-shot structured extraction using the shared proposition schema and exact-source-span validation | Runner implemented; no live inference or score |

No method may be assigned a score unless its actual output JSONL and task-result files exist and are evaluated by the shared evaluator. Fake-provider tests establish interface behavior only; they are not model results.

## Shared inputs and leakage controls

- Every method receives the same versioned source text for a given run.
- Model-facing rows must not contain gold proposition IDs, gold labels, annotator decisions, source sampling strata, or researcher-only lineage keys.
- Evidence provenance may be retained as input metadata only where the task explicitly asks the model to reason over that evidence. The single-passage extraction comparison should initially use the exact same text window across methods.
- Preserve the exact source text. Any context-expanded condition is a separate experimental condition and must be reported separately from single-passage extraction.
- Freeze prompts, lexicons, model identifiers, package versions, and extraction configuration before scoring.
- Use one shared evaluation implementation and one-to-one matching rules for every method.

## Evaluation dimensions

1. **Proposition span recovery:** exact, version-scoped surface matching after XML-wrapper stripping and whitespace normalization. Report precision, recall and F1.
2. **Modal-cue recovery:** exact modal surface and encoding accuracy, conditional on correct spans.
3. **Normative-force classification:** accuracy and confusion counts across obligation, prohibition, recommendation, permission, permission-or-option, descriptive and unclear labels.
4. **Structured semantic fields:** actor, action, object, scope, condition, polarity and exception. Report informative coverage and exact-value precision/recall/F1 only on correctly recovered spans. Unknown values such as "unclear" do not count as informative.
5. **Context inheritance:** evaluate separately. A context-aware method must receive the antecedent text and identify the link to the target application sentence. It must not be rewarded for inventing a proposition from a target sentence that lacks the antecedent.

Evidence entailment, attribution/stance, proposal-to-decision reconstruction, and cross-version requirement-family alignment remain separate downstream tasks.

## Evaluation splits

The current 17-passage set is a diagnostic development pilot. It must not be divided randomly into train/test folds: adjacent version checkpoints and repeated requirement wording would leak across folds. No supervised model should be trained or tuned on the 16 propositions and then reported as independently evaluated.

A future generalisation study should expand independently sampled and human-adjudicated episodes, then hold out entire episodes (and, where feasible, later document versions) from method development. The number of episodes and annotation workload should be chosen from corpus availability and a pilot power/precision analysis, not an arbitrary target.

## Compute and reproducibility

- The deterministic baseline and evaluator require no network access or paid service.
- The LLM runner is provider-compatible, but no live model call has been made. Paid API calls, subscriptions, hosted inference or new service costs require explicit agreement and are not assumed.
- For every actual LLM run, preserve model identifier, endpoint, prompt/input/output hashes, decoding configuration, request/usage metadata, validation failures and raw-response artefacts with credentials redacted.
- Record failed, empty, malformed and rejected outputs. Do not silently drop them from the evaluation denominator.
- A model run must be re-created in a new output directory; existing run artefacts must never be overwritten.

## Decision gate before a headline model comparison

Do not claim that one method is "better" from this pilot. First complete the conventional NLP comparator, obtain actual LLM output under an approved zero-cost or explicitly agreed setup, expand the independent annotated evaluation set, and test the comparison on episode-held-out data. Until then, results are diagnostic, and method differences are hypothesis-generating only.
