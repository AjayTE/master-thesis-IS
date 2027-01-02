# HTTP-010 annotation and adjudication package

## Batch purpose

HTTP-010 is a negative control for normative-rule-change detection. The revision adds an informative interoperability warning, while the focal WWW-Authenticate grammar and BCP 14 requirements remain unchanged. It is not a no-documentary-change case.

## First-pass data

- annotator_A_coding_v1.csv and annotator_B_coding_v1.csv contain submitted coding fields, target spans, confidence and matching source text/context from the prepared packets.
- first_pass_agreement_v1.json reports raw as-submitted agreement and Cohen's kappa before adjudication.
- The narrative rationale and annotator_notes text supplied alongside coding labels in chat is not included in these label-only quantitative exports. They are not byte-for-byte archives of the full submitted CSV messages.

## Adjudication records

- researcher_adjudication_v1.jsonl: full decision log with final values, researcher rationale and approval notes.
- adjudicated_annotations_v1.csv: flat spreadsheet-ready final labels.
- adjudicated_annotations_v1.jsonl: flat machine-readable final labels.
- adjudication_integrity_audit_v1.json: counts and schema/integrity results.

## First-pass agreement summary

| Field | Raw agreement | Cohen's kappa |
|---|---:|---:|
| Primary move | 83.8% | 0.811 |
| Secondary move | 59.5% | 0.352 |
| Normative stance | 83.8% | 0.780 |
| Relation to change | 64.9% | 0.584 |
| Decision signal | 91.9% | 0.787 |
| Reply relation | 64.9% | 0.334 |
| Confidence | 94.6% | 0.000 (linear-weighted) |

Exact agreement across all seven fields was 9/37 (24.3%). For spans, both blank: 28; both filled: 6, of which 3 were exact matches; A-only: 3; B-only: 0. Span agreement is reported separately.

The relation_to_change field included 13 uses of clarifies, which is not an allowed v1 value. These original labels are retained as submitted for raw agreement. The report also includes a valid-pair-only subset, without silently changing first-pass labels.

## Adjudication method

Final annotations were produced through researcher-led, AI-assisted adjudication. The researcher explicitly approved each proposed decision in conversation. This is not an independent third-annotator pass. First-pass A/B coding and agreement metrics remain separate.

## Traceability

Speaker codes are pseudonyms. The separate source map retains original identifiers in the public repository, so these labels are not a guarantee of anonymity.
