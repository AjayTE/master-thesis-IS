# HTTP-004 discourse annotation batch v1

## Status

**Independent first-pass annotation and researcher-led, AI-assisted adjudication complete (20 of 20 units).**

This batch contains 20 distinct, non-empty contributions from issue #169 and PR #243. It uses discourse-move annotation protocol v1.1 and the repository-level discourse annotation schema.

## First-pass quantitative records

- `annotator_A_coding_v1.csv` and `annotator_B_coding_v1.csv` preserve submitted coding fields, target spans, confidence, and source text/context.
- `first_pass_agreement_v1.json` reports raw as-submitted agreement and Cohen's kappa before adjudication.
- Narrative rationale and annotator_notes prose supplied with the submissions is not included in the label-only quantitative exports.

## Adjudication

- `adjudication_v1/researcher_adjudication_v1.jsonl` records researcher-approved decisions and rationale. DM-001 through DM-020 are complete; no units remain.
- Adjudication is researcher-led and AI-assisted, not an independent third-annotator pass.
- First-pass A/B submissions and agreement metrics remain separate and unchanged. Final flat exports are available as `adjudication_v1/adjudicated_annotations_v1.jsonl` and `.csv`; the integrity audit records 20 unique decisions and validates final enums and target spans.

## First-pass agreement

| Field | Raw agreement | Cohen's kappa |
|---|---:|---:|
| Primary move | 90.0% | 0.886 |
| Secondary move | 70.0% | 0.577 |
| Normative stance | 80.0% | 0.705 |
| Relation to change | 70.0% | 0.643 |
| Decision signal | 90.0% | 0.778 |
| Reply relation | 50.0% | 0.167 |
| Confidence | 85.0% | 0.000 (linear-weighted) |

Exact agreement across all seven dimensions: 2/20 (10%). Target spans: both blank 16; both selected 3, all 3 exact; A-only 1; B-only 0.

Three first-pass `relation_to_change` cells use `clarifies`, which is not an allowed v1 value. These labels are kept unchanged in the raw agreement analysis. For the 17 rows where both values are schema-valid, agreement is 14/17 (82.4%), kappa 0.783.

## Scope and interpretation

The 20 units include one issue opening, 12 issue comments, one PR description, three non-empty PR review bodies and three PR comments. Timeline events, commit metadata and empty review submissions are not treated as utterances.

The batch captures proposal evolution, disagreement over whether the recommendation is merely editorial or normative, scope generalisation, and document-placement discussion. Do not infer consensus from GitHub review status or PR merge.

## Privacy and provenance

Speaker codes are pseudonyms, not anonymisation. Original author mapping and source URLs are kept in a separate source-map file in this public repository.
