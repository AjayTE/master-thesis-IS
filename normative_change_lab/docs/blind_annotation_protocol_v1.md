# Blind annotation protocol v1

## Purpose and blinding

This batch contains 17 passages: seven versioned development inputs and ten independently sampled passages. Annotators receive only the exact target passage, an opaque annotation ID, and a shuffled order. The batch files do not expose source IDs, sample strata, machine predictions, or the rule-based candidate outputs.

Share only one annotator batch file with each annotator. Do not share the researcher key, extraction outputs, or sampling manifest before both independent annotation passes are complete. The repository is public, so blinding depends on distributing only the batch file rather than giving annotators repository access.

Two files are provided (`annotator_a` and `annotator_b`). They contain the same passages and opaque IDs, but use different deterministic orders. Preserve `annotation_id` when returning completed records.

## Unit and task

The target is the complete `passage_text`. Decide whether the passage itself expresses one or more normative propositions. During the initial independent pass, do not consult the source mapping key or model output. Use `uncertain` when the passage alone does not permit a defensible decision; contextual adjudication can follow after the two independent passes.

Use one passage-level decision:

- **yes** — the target expresses at least one obligation, prohibition, recommendation, recommendation against, permission, or explicit normative/procedural instruction.
- **no** — it is descriptive, definitional, explanatory, causal, or otherwise does not impose, recommend, prohibit, or permit an action.
- **uncertain** — the target cannot be classified reliably from the passage alone. State what context or interpretation is missing.

Do not infer normativity from a keyword alone. In particular, `can`, `could`, `may`, `might`, `should`, or similar words can be descriptive, permissive, or normative depending on use and RFCXML encoding. Conversely, implicit constructions such as “not prohibited” or an imperative may carry normative force without an uppercase BCP 14 cue.

## Proposition spans and dimensions

For a `yes` decision, add one record for each distinct normative proposition in `propositions`. Mark the smallest complete source span that expresses that proposition. Offsets are zero-based Python string character offsets into the exact `passage_text`; `end` is exclusive. `surface_text` must equal `passage_text[start:end]` exactly.

For each proposition, annotate:

- `force`: obligation, prohibition, recommendation, recommendation_against, permission, permission_or_option, or unclear.
- `actor`: who is bound, advised, permitted, or otherwise addressed.
- `action`: the required/recommended/permitted action, preferably a concise verb phrase.
- `object`: the entity affected by the action, when identifiable.
- `scope`: protocol, implementation, message, or other applicable scope.
- `condition`: triggering condition or applicability constraint.
- `polarity`: positive, negative, mixed, or unclear.
- `exception`: stated exception or null.

Leave fields null when the text does not support a reliable value. Do not invent actors or conditions. Use `unclear` rather than guessing a force.

For `no` and `uncertain`, leave `propositions` empty. Use `uncertainty_reason` for an uncertain label and `notes` for concise rationale or interpretive issues. Record `confidence` as high, medium, or low.

## Independent annotation and adjudication

1. Each annotator completes their own batch without seeing the other annotation or system output.
2. Check returned exact offsets automatically; resolve malformed spans with the annotator rather than silently correcting them.
3. Compare passage-level decisions first, then compare spans and semantic dimensions for passages labelled yes.
4. After the initial independent labels are locked, consult the source mapping and surrounding source context to adjudicate context-sensitive cases. Retain both original annotations plus the adjudicated record.
5. Report raw agreement and category prevalence. With two annotators, Cohen's kappa may be reported for the three-way passage label; Krippendorff's alpha is another option if missing data warrants it. Given only 17 items and likely class imbalance, interpret chance-corrected agreement cautiously and include the confusion matrix and uncertainty intervals where feasible.

The annotation set is a pilot for debugging the task definition. It is too small and too purposively sampled to constitute a benchmark or to support generalisation claims.
