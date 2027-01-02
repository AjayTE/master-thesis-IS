# HTTP-006 discourse annotation and adjudication

## Batch

This batch contains 16 text-bearing contributions from the HTTP-006 issue/PR discussion concerning If-Unmodified-Since applicability when no modification date is available.

## First-pass submissions

- `annotator_A_submission.csv`: preserved A submission.
- `annotator_B_submission.csv`: preserved B submission.
- `first_pass_agreement_v1.json`: agreement computed from the two independent submissions before adjudication.

Both submissions contain the same 16 stable annotation IDs. Neither original submission was edited as part of adjudication.

## Final adjudication outputs

- `researcher_adjudication_v1.jsonl`: full decision log, including original adjudication actions, final values, researcher rationale and review notes.
- `adjudicated_annotations_v1.csv`: flat, spreadsheet-ready final annotation export.
- `adjudicated_annotations_v1.jsonl`: flat machine-readable final annotation export conforming to the discourse-move annotation schema.
- `adjudication_integrity_audit_v1.json`: counts and integrity checks.

## Adjudication method

The final labels were produced through **researcher-led, AI-assisted adjudication**. The assistant proposed interpretations of disagreements and the researcher explicitly approved each of the 16 decisions in conversation. This was not an independent third-annotator pass. The original A/B submissions and first-pass agreement remain separate and unchanged. Do not describe the adjudicated output as independent human consensus or use adjudication to inflate first-pass agreement.

## First-pass agreement summary

| Field | Raw agreement | Cohen's kappa |
|---|---:|---:|
| Primary move | 75.0% | 0.713 |
| Secondary move | 68.8% | 0.628 |
| Normative stance | 68.8% | 0.548 |
| Relation to change | 68.8% | 0.608 |
| Decision signal | 100.0% | 1.000 |
| Reply relation | 75.0% | 0.600 |
| Confidence | 87.5% | 0.448 (linear-weighted) |

Exact agreement across all seven categorical/confidence fields was 4/16 (25.0%). For target spans, both annotators left 10 blank; both filled 4, of which 3 were exact matches; A alone filled 2; B alone filled none. Span agreement is reported separately from the seven-field statistic.

These are descriptive results for a small purposive case, not population-level reliability estimates.

## Source traceability and privacy

The annotation units use pseudonymous speaker codes. A separate source map preserves source traceability. Because the source discussion is public and the source map is in the public repository, these codes are pseudonyms, not a guarantee of anonymity.
