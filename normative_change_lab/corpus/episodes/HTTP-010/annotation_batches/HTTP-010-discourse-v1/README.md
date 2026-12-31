# HTTP-010 discourse annotation batch v1

## Status

**Independent first-pass annotation and researcher-led, AI-assisted adjudication complete (37 of 37 units).**

This is a negative control for normative-change classification. It contains an informative interoperability warning, while the WWW-Authenticate grammar and BCP 14 requirements remain unchanged.

## Files

- `annotator_A.csv`, `annotator_B.csv`: original blank first-pass packets with the same 37 annotation IDs in different orders.
- `adjudication_v1/annotator_A_coding_v1.csv`, `annotator_B_coding_v1.csv`: submitted first-pass coding fields, target spans, confidence, and source text/context.
- `adjudication_v1/first_pass_agreement_v1.json`: raw first-pass agreement and Cohen's kappa before adjudication.
- `adjudication_v1/researcher_adjudication_v1.jsonl`: researcher-approved decisions and rationales for all 37 units.
- `adjudication_v1/adjudicated_annotations_v1.jsonl` and `.csv`: flat final annotations.
- `adjudication_v1/adjudication_integrity_audit_v1.json`: join, count, and schema/integrity audit.
- Episode-level `discourse_annotation_units_v1.jsonl`: utterance text and supplied thread context.
- Episode-level `discourse_annotation_source_map_v1.jsonl`: original author identifiers, record IDs and URLs.

## First-pass agreement

| Field | Raw agreement | Cohen's kappa |
|---|---:|---:|
| Primary move | 83.8% | 0.811 |
| Secondary move | 59.5% | 0.352 |
| Normative stance | 83.8% | 0.780 |
| Relation to change | 64.9% | 0.584 |
| Decision signal | 91.9% | 0.787 |
| Reply relation | 64.9% | 0.334 |
| Confidence | 94.6% | 0.000 (linear-weighted) |

Exact agreement across all seven dimensions: 9/37 (24.3%). Target spans: both blank 28; both filled 6, of which 3 were exact; A-only 3; B-only 0.

Thirteen first-pass `relation_to_change` cells use `clarifies`, which is not an allowed v1 value. Original labels are preserved for raw agreement; a supplementary schema-valid paired subset is recorded in `first_pass_agreement_v1.json`.

## Adjudication and interpretation

Final labels were produced through researcher-led, AI-assisted adjudication. The researcher explicitly approved each proposed decision in conversation. This is not an independent third-annotator pass. The original A/B submissions and first-pass agreement remain separate.

The case adds an informative interoperability warning while leaving the focal WWW-Authenticate grammar and BCP 14 requirements unchanged. It is a negative control for normative-rule-change detection, not a no-documentary-change case.

Two empty approval review submissions are retained in the normalized snapshot but are not separate text-bearing annotation units.

## Privacy and provenance

Speaker identifiers are pseudonyms, not anonymisation; the original author mapping is retained in the separate source map in this public repository.
