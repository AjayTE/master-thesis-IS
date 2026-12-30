# Experimental plan (pre-results)

**Status:** design only; no empirical model scores have been generated.

## Experiment 1 — Evidence retrieval

Compare BM25 against a simple token/keyword baseline, then metadata-enhanced and hybrid retrieval if embedding infrastructure is selected. Human relevance labels should be assigned at the source-record level for each episode. Metrics: Recall@5/10/20, Precision@k, MAP and nDCG. Include records required to support final change claims, not merely topically similar records.

## Experiment 2 — Discourse-unit and proposition extraction

Compare rule/regex baselines, a structured LLM extraction condition, and a hybrid approach. Annotation target includes discourse function, stance target, stance, actor, modal surface, modal force, action, object, scope, condition and temporal status. Evaluate span exact/overlap, per-field macro-F1 and attribute completeness.

## Experiment 3 — Normative change reconstruction

For each episode, compare candidate changes from (a) raw document diff, (b) keyword diff, (c) human/source timeline, and (d) model-assisted proposition alignment. Evaluate change detection, change-dimension classification, direction, status and final-text alignment.

## Experiment 4 — Evidence-grounded reconstruction

Prompt/model receives a fixed set of retrieved evidence records and must produce atomic claims linked to source IDs. Human evaluation scores support, attribution, temporal ordering, uncertainty calibration, and coverage of counter-evidence. A claim without a valid evidence link is unsupported, even if plausible.

## Experiment 5 — Ablations and robustness

Ablate issue links, PR comments/reviews, commit ancestry, document diffs, modal lexicon, meeting records, and explicit contradiction retrieval. Evaluate across episode-held-out folds; reserve an external corpus for future transfer if available. Include negative controls and non-keyword cases.

## Splitting and leakage prevention

All material for one episode is grouped into one split. Related/sibling episodes sharing a parent issue or identical normative paragraph should be grouped or explicitly flagged. If using time split, no future version of a requirement can leak into an earlier reconstruction context. Store `split_id` in a separate immutable manifest.

## Reporting

Publish per-class metrics, confidence intervals (episode bootstrap where feasible), confusion matrices, qualitative error taxonomy and examples. Avoid presenting one aggregate score as comprehensive system quality. Document model name/version, prompt, context limit, decoding parameters, code commit, date and cost for each run.
