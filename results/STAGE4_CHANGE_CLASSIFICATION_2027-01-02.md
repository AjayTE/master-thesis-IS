# Stage 4 — first proposition-change classification diagnostic

**Date:** 2027-01-02  
**Branch:** `research/normtrace-m4-classifier`  
**Commit:** `0525f2907c0c074466455995538916764ed022fa`  
**Validation:** [GitHub Actions run 53350882924](https://github.com/AjayTE/master-thesis-IS/actions/runs/53350882924)  
**Result:** PASS — 72 repository tests; diagnostic completed; results artifact uploaded.  
**LLM inference:** none. **Paid API calls:** zero.

## 1. Purpose

Stage 3's aligner generated candidate pairs from lexical similarity but did not classify the differences between propositions. This first M4 increment adds a separate deterministic baseline that compares populated proposition dimensions and reports what it can establish without pretending that lexical or field-level differences are full semantic judgements.

The run applies the baseline to the existing adjudicated proposition relation sets for HTTP-006, HTTP-007 and HTTP-010. The source endpoints were resolved directly against the 82-row v6 proposition reference set.

## 2. Method

The classifier compares actor, force, action, object, scope, condition, polarity and exception. It records changed, unchanged and unassessed dimensions separately. It also checks whether the surface text changed after Unicode and whitespace normalisation.

A null value on either side is treated as **unassessed**, not as evidence that the underlying rule has no such dimension. The classifier permits a relation to cross document boundaries within the same episode, so a draft requirement can be linked to a published RFC proposition.

The only initial direction heuristic is a coarse force hierarchy: permission/option below recommendation/advice below obligation/prohibition. A move between levels is labelled strengthening or weakening; same-level changes and unranked force values remain unresolved. Changes to scope, condition, actor, action, object, polarity and exception are not assigned directional meaning by this baseline. Pairwise classifications do not infer split or merge events.

## 3. Data and execution

| Episode | Curated relation pairs |
|---|---:|
| HTTP-006 | 9 |
| HTTP-007 | 4 |
| HTTP-010 | 9 |
| **Total** | **22** |

All 22 relation endpoints were found in `adjudicated_propositions_v6.jsonl`. Six links cross document boundaries, including draft-to-published-RFC relationships.

The run passed the repository suite (**72 passed**) and completed the diagnostic script. The generated JSON was uploaded as the GitHub Actions artifact `normtrace-stage4-change-diagnostics` (4,395 bytes, 30-day retention).

## 4. Initial results

### Dimensional status

| Classifier output | Count | Share |
|---|---:|---:|
| Dimensionally changed | 9 | 40.9% |
| Dimensionally stable | 2 | 9.1% |
| Underdetermined | 11 | 50.0% |
| **Total** | **22** | **100%** |

Among the nine pairs with detected populated-field differences, eight had a difference in the condition field and one had multiple changed dimensions. The two dimensionally stable pairs showed no differences among populated fields. The 11 underdetermined pairs had incomplete field coverage and therefore could not be declared stable or fully characterised.

### Direction and coverage

| Diagnostic | Count |
|---|---:|
| Direction unresolved | 20 |
| No change detected | 2 |
| Force-direction decisions | 0 |
| Pairs with complete dimension coverage | 2 |
| Pairs with partial/unknown dimension coverage | 20 |
| Cross-document lineage pairs | 6 |

The force-direction heuristic was not exercised by this relation sample: none of the 22 pairs changed force in a way that would move between the hierarchy levels.

## 5. Interpretation

This diagnostic shows that a simple field-delta baseline can detect that some recorded requirement states differ and can explicitly abstain when field coverage is insufficient. It also shows why the next method must be more semantic: a different condition string does not by itself establish narrowing, broadening, addition/removal of a condition, or logical equivalence. The current baseline therefore reports condition-field differences without guessing their direction.

The 11 underdetermined pairs also reveal that reference coverage is uneven. The classifier must preserve that uncertainty rather than convert nulls into negative evidence. Six cross-document links demonstrate that the data model must preserve continuation across draft documents and published standards.

No accuracy, precision, recall, F1 or calibration score is reported. The existing relation labels describe nuanced continuity, applicability narrowing, refinements, contextual qualification and substantive alignment. They are not a one-to-one gold label set for the coarse categories in this deterministic classifier. Further, the 22 rows are curated positive lineage links, not an exhaustive set of positive and negative candidate pairs.

## 6. Reproducibility

- [Classifier implementation](../src/normtrace/change_classification.py)
- [Diagnostic runner](../scripts/normtrace/run_stage4_change_classification.py)
- [Classifier tests](../tests/normtrace/test_change_classification.py)
- [Implementation protocol and scope](../docs/normtrace/stage4_change_classification_v1.md)
- [Successful Actions execution](https://github.com/AjayTE/master-thesis-IS/actions/runs/53350882924)

The workflow reruns the full test suite, executes the diagnostic over the canonical v6 propositions and curated HTTP-006/007/010 relation files, and uploads the machine-readable output. No live LLM or paid API inference was performed.

## 7. Next M4 increment

The next step is contextual semantic change classification: compare actual before/after text and its surrounding evidence, distinguishing unchanged paraphrase, condition refinement, narrowing, broadening, force change, actor/action/object change, replacement, contradiction, and unresolved cases. LLM-assisted structured reasoning should be compared against deterministic baselines using a no-cost route. Temporal split/merge detection must operate over sets of propositions and version graphs rather than pairwise similarity alone.

This is the first executable M4 diagnostic, not a completed semantic reconstruction evaluation.
