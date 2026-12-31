# HTTP-004 annotation batch

Both independent first-pass CSV submissions have been received. The A/B submissions have 20 matching stable annotation IDs in different order.

## First-pass quantitative records
- annotator_A_coding_v1.csv and annotator_B_coding_v1.csv preserve the submitted coding fields, target spans, confidence, and source text/context.
- first_pass_agreement_v1.json contains the as-submitted agreement results and a supplementary schema-valid subset for relation_to_change.
- Narrative rationale and annotator_notes prose supplied in the chat is not included in these label-only quantitative exports.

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

Three first-pass relation_to_change cells use clarifies, which is not an allowed v1 value. These labels are kept unchanged in the raw agreement analysis. For the 17 rows where both values are schema-valid, agreement is 14/17 (82.4%), kappa 0.783.

Do not infer consensus from the pull request merge or the final RFC. Adjudication is to be conducted separately from first-pass agreement.