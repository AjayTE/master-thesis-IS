# HTTP-010 discourse annotation analysis v1

## Scope and method

This analysis covers the 37 text-bearing contributions in the HTTP-010 issue/PR discussion. Two annotators independently labelled the same stable contribution IDs. First-pass agreement was computed before researcher adjudication. The final labels were then produced through researcher-led, AI-assisted adjudication, with the researcher explicitly approving each proposed decision. This was not an independent third-annotator pass.

HTTP-010 is a negative control for normative-rule-change detection: the PR adds an informative interoperability warning, while the focal WWW-Authenticate grammar and BCP 14 requirements remain unchanged. The episode still contains a documentary change.

## First-pass inter-annotator agreement

| Dimension | Agreement | Raw agreement | Cohen's kappa |
|---|---:|---:|---:|
| Primary move | 31/37 | 83.8% | 0.811 |
| Secondary move | 22/37 | 59.5% | 0.352 |
| Normative stance | 31/37 | 83.8% | 0.780 |
| Relation to change | 24/37 | 64.9% | 0.584 |
| Decision signal | 34/37 | 91.9% | 0.787 |
| Reply relation | 24/37 | 64.9% | 0.334 |
| Confidence | 35/37 | 94.6% | 0.000 (linear-weighted) |

Exact agreement across all seven dimensions was 9/37 (24.3%). Target spans were assessed separately: both annotators left 28 blank; both selected spans in 6 cases, with 3 exact matches and 3 differing spans; A alone selected spans in 3 cases; B alone selected none.

The zero weighted kappa for confidence is a prevalence artefact: A used only high, while B used high except for two medium ratings. The 94.6% raw agreement is therefore not evidence of robust confidence calibration.

## Codebook and schema issue

The v1 schema does not include clarifies as a value for relation_to_change; it is available as a reply_relation value. The submitted first-pass data nevertheless contains 13 relation_to_change cells with clarifies (four from A and nine from B), across nine unique contribution IDs.

Raw first-pass agreement retains these values unchanged, rather than silently recoding the annotators' data. On the subset of 28 contributions where both annotators supplied schema-valid relation_to_change values, agreement is 20/28 (71.4%) and Cohen's kappa is 0.656. This valid-pair subset is supplementary and must not replace the raw as-submitted statistic. The recurrent confusion suggests that the next protocol revision should more sharply distinguish a contribution's relationship to the evolving specification change from its reply relationship to a preceding message.

The quantitative coding exports store the submitted categorical labels, span selections, confidence and source text/context. The narrative rationale and annotator_notes prose supplied with the chat-pasted submissions were not included in these label-only exports; this limitation is recorded in the adjudication README and audit.

## Adjudication observations

The discussion contains several distinct phases: an initial report of browser interoperability failures; clarification of the ABNF and the correct treatment of quoted-string commas; competing arguments about browser behaviour, intermediaries and existing API use; a proposed no-action outcome; and, later, a choice among no action, informative advice, or a formal exception.

The adjudicated labels distinguish individual rejection signals from group outcomes. For example, a participant's statement that the specification will not be changed is coded as an individual rejection signal, not as evidence of working-group consensus. Later contributions reopen the issue by considering informative advice, and the PR ultimately adds an interoperability warning rather than a new normative exception.

The span policy was deliberately conservative. Grammar productions quoted to explain existing syntax, arguments about implementation risk, and proposed informative prose were not automatically treated as newly proposed normative requirements. This matters for the negative-control purpose: documentary additions and discussion proposals should not be mistaken for changes to the protocol's normative rule set.

## Limits

This is one purposively selected case from one IETF repository, with 37 contributions. Agreement statistics are descriptive and not population reliability estimates. Researcher-led, AI-assisted adjudication is not independent annotation. No inference about generalisation to other standards communities follows from this case alone.

## Reproducibility

- First-pass agreement: ../annotation_batches/HTTP-010-discourse-v1/adjudication_v1/first_pass_agreement_v1.json
- Researcher decision log: ../annotation_batches/HTTP-010-discourse-v1/adjudication_v1/researcher_adjudication_v1.jsonl
- Final CSV: ../annotation_batches/HTTP-010-discourse-v1/adjudication_v1/adjudicated_annotations_v1.csv
- Integrity audit: ../annotation_batches/HTTP-010-discourse-v1/adjudication_v1/adjudication_integrity_audit_v1.json
- Case portfolio matrix: ../../case_selection_matrix_v1.json
