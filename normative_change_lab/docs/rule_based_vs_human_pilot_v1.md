# Rule baseline versus human pilot v1

**Status:** provisional diagnostic comparison against adjudicated human pilot labels, not a final benchmark result.  
**Evaluation unit:** whether each passage contains at least one normative proposition.  
**Sample:** 17 passages (7 versioned development positives; 10 purposively sampled controls).

## 1. Passage-level results

| Variant | TP | FP | FN | TN | Precision | Recall | F1 | Accuracy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Full rule baseline | 7 | 1 | 3 | 6 | 87.5% | 70.0% | 77.8% | 76.5% |
| Explicit BCP 14 only | 5 | 0 | 5 | 7 | 100.0% | 50.0% | 66.7% | 70.6% |

The full baseline flags 8/17 passages. The explicit BCP 14-only ablation flags 5/17. The ablation maps each candidate proposition ID from `task_results.jsonl` back to `propositions.jsonl` and retains only candidates with `modal_encoding=rfcxml_entity`.

## 2. Full-baseline confusion matrix

| Human proposal \\ System | Candidate found | No candidate | Total |
|---|---:|---:|---:|
| Normative yes | 7 | 3 | 10 |
| Normative no | 1 | 6 | 7 |
| **Total** | **8** | **9** | **17** |

## 3. Error analysis

**False positive**

- `NTA-04A85898B4` — “can be forwarded” describes the Max-Forwards limit/property, not an allowed action. The rule baseline triggers on the surface cue without understanding its semantic role.

**False negatives**

- `NTA-67D5C5F57B` — “not prohibited from storing” is implicit permission expressed without an enumerated modal cue.
- `NTA-F3A4A81621` — “Please update” is an imperative procedural instruction, outside the modal-cue baseline.
- `NTA-967841BB86` — “Similar considerations apply” inherits recommendations from adjacent context; the target sentence has no local modal cue.

## 4. What the ablation suggests

The explicit BCP 14-only version is conservative: it finds five positive passages and has no false positive in this small sample, but misses plain-language permission in the two HTTP-003 versions where MAY was rewritten as “can”, as well as the three difficult positive controls. Adding prose `can` cues increases recall from 50.0% to 70.0%, while precision falls from 100.0% to 87.5%, because the Max-Forwards definition is a false positive.

This is the most useful result of the pilot: a keyword-only strategy does not solve normative interpretation. It improves retrieval of prose formulations but still needs semantic disambiguation, support for implicit forms, procedural language, and contextual inheritance.

## 5. Sensitivity to disputed/contextual labels

- Excluding the contextual-inheritance item `NTA-967841BB86` yields TP=7, FP=1, FN=2, TN=6, with F1 82.4%.
- Excluding both `NTA-967841BB86` and the registry-instruction case `NTA-F3A4A81621` yields TP=7, FP=1, FN=1, TN=6, with F1 87.5%.

These are sensitivity analyses over alternate label inclusion choices, not statistical confidence intervals.

## 6. Limitations

This set is small and deliberately mixed. Seven examples are positive-enriched development passages derived from existing seed propositions; four are successive versions of one HTTP-003 paragraph. The ten controls were sampled purposively to expose descriptive, ambiguous-modal, and implicit-normative language. They are not a random sample. Three disputed passage labels were finalized through researcher adjudication after independent annotator disagreement; the remaining fourteen were finalized by independent agreement. Consequently, these metrics must not be presented as population performance, a generalisation result, or benchmark performance.

The replay manifest records `execution_mode=offline_python_source_logic_replay`; it explicitly says the repository CLI and pytest suite were not invoked. This analysis therefore evaluates the committed replay fixture, not a fresh execution of the Python package. Re-run the CLI and tests before treating the experiment as computationally reproduced.
