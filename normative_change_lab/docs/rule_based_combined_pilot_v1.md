# Combined rule-based extraction pilot v1

**Status:** source-logic replay; the repository CLI and test suite have not yet been executed. No human gold labels.

## Dataset and execution

The combined input contains 17 source passages: seven versioned development inputs selected because they contain normative-change candidates, plus ten independently sampled controls from two pinned HTTP Core documents. The combined JSONL preserves the exact source text, source identifiers, commit/version metadata, source URL, and source-text SHA-256.

The committed `normtrace.rule_based` and `normtrace.normative` cue and sentence-boundary logic was replayed in an isolated Python analysis script against the repository data. The repository's own CLI and pytest suite were not run in this environment. The outputs are a reproducibility target for the later CLI run, not a claim that the package's end-to-end command has passed.

## Candidate yield

| Measure | Result |
|---|---:|
| Input passages | 17 |
| Versioned development inputs | 7 |
| Independently sampled controls | 10 |
| Candidate sentences | 12 |
| Inputs with at least one candidate | 8 |
| Inputs with no candidate | 9 |
| Plain-text `can` cues | 7 |
| RFCXML `&MAY;` cues | 2 |
| RFCXML `&RECOMMENDED;` cues | 3 |
| Candidates in BCP 14-only ablation | 5 |

All seven development inputs produced at least one candidate (11 candidates total). One of ten controls produced a candidate (one `can` cue); the other nine controls produced none. The BCP 14-only ablation retains the five RFCXML BCP 14 entities and removes the seven plain-text `can` candidates.

These are candidate counts only. There are no human labels, so none of these numbers is precision, recall, F1, accuracy, or a generalisation estimate.

## Diagnostic observations for human review

1. **Plain-text auxiliary ambiguity.** The rule flags `can` in six versioned HTTP-003 passages around the evolving cache-validation wording. The surface cue is historically interesting because the document versions alternate between RFCXML `&MAY;` and prose `can`. The extractor correctly leaves the force of each prose `can` as `unclear`; it cannot decide whether a particular occurrence is permission, capability, or another use.
2. **Likely descriptive trigger.** In the HTTP-004 Max-Forwards control, `can` occurs in a definition of what the field value represents (“the remaining number of times this request message can be forwarded”). This is a plausible lexical false alarm: the sentence is definitional rather than an instruction to an implementer. The adjoining paragraph contains a separate `&MUST;` requirement, which is not part of the target passage.
3. **Unrecognised implicit boundary.** The HTTP-003 cacheability control says caches are “not prohibited” from storing certain responses. This may express permission despite containing none of the extractor's configured cue terms. It is a useful candidate false negative for human adjudication, not a gold positive supplied by the researcher.
4. **Imperative wording.** The HTTP-004 Media Type Registration passage begins “Please update” and directs a registry action, but the current rule set does not include imperative construction. Whether that instruction is normative for the intended actor is a question for annotation.
5. **Modal words without normative force.** Controls containing `could`, `would`, and `might` are not picked up by the current cue lexicon. Their surrounding wording describes possible behaviour or consequences, but a negative label must come from annotation rather than from the sampling stratum or the absence of a cue.
6. **Scope and neighbouring requirements.** The Max-Forwards definition is adjacent to a separate `&MUST;` rule. Annotators should label only the target passage, not the neighbouring rule.

## What this tells us about the baseline

The current rule baseline is a transparent candidate generator, not a normative classifier. The explicit-entity path has high lexical specificity by construction, while the prose-`can` extension improves recall for a documented wording change but introduces definitional/capability triggers. It also lacks constructions such as negated prohibition (“not prohibited”), imperative directives, and implicit procedural requirements.

A sensible next model comparison should preserve two rule variants: the full cue baseline and the BCP 14-only ablation. The error analysis suggests that a stronger system needs contextual classification and evidence-linked proposition extraction, not just a larger modal dictionary.

## Reproduction command

From the repository root:

```bash
python normative_change_lab/scripts/run_rule_based_proposition_extraction.py \
  --input-jsonl normative_change_lab/corpus/experiments/rule_based_combined_pilot_v1/inputs.jsonl \
  --output-dir normative_change_lab/results/rule_based_combined_pilot_v1
```

For the explicit BCP 14-only ablation, add `--bcp14-only` and choose a different, empty output directory.

## Caveats

- The seven development passages are positive-enriched and are not an independent test set.
- The ten controls are a small stratified sample from only two purposively selected source documents.
- Sampling strata are lexical selection devices, not normative ground-truth labels.
- Repeated versions of the same HTTP-003 paragraph are related observations, not independent samples.
- Human annotation and adjudication are required before computing any evaluation metric.
