# Quality gates and batch workflow

## No more case-by-case user review loops

Research processing is organised in batches. The analyst/research assistant screens and reconstructs complete batches, then produces one consolidated annotation packet for independent human coding. Individual cases are escalated only when the evidence is genuinely ambiguous or a decision changes corpus inclusion.

## Batch gates

### Batch 1 — candidate verification
- Validate the inherited 12 candidates and the additional issue leads against source pages, linked pull requests, commit lists and document diffs.
- Target: 30 verified episodes after expansion from the 433-candidate frame.
- Output: a full register with inclusion/exclusion reasons and source coverage.

### Batch 2 — dossier reconstruction
- Produce one dossier per included episode with proposition states, debate timeline, source links, exact document diffs, counter-evidence and confidence.
- Automated completeness checks: every timeline event has a source; every change has before/after text; every conclusion has at least one source link.

### Batch 3 — annotation
- Produce one packet of 50–100 carefully selected units from across episode strata. The target should be determined by the amount needed for stable field-level evaluation, not by a round number.
- Human annotators independently code the same frozen subset.

### Batch 4 — computational evaluation
- Freeze grouped splits; run baselines and LLM conditions; generate metrics, bootstrap intervals and error categories.

### Batch 5 — robustness
- Evaluate the semantic non-keyword cases, editorial/no-change controls, complex multi-actor cases and out-of-time/held-out episodes.

## Escalation to the user

Only ask for user decisions when (1) a corpus boundary decision affects the sampling design, (2) adjudication needs specialist interpretation not supported by records, or (3) independent human annotation is required. Do not ask the user to run routine scripts, manually inspect file layouts or approve every candidate.
