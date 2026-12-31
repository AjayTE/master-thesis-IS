# HTTP-004 annotation and adjudication package

## Status

**Independent first-pass annotation and researcher-led, AI-assisted adjudication complete (20 units).**

The case examines the evolution of a URI-length recommendation: the proposal begins with HTTP(S)-specific wording, is generalized to all URI schemes, and is relocated from scheme definitions to the general URI section. The normative keyword remains RECOMMENDED, while the scope and placement evolve.

## First-pass quantitative records

- `annotator_A_coding_v1.csv` and `annotator_B_coding_v1.csv` preserve submitted coding fields, target spans, confidence, and source text/context.
- `first_pass_agreement_v1.json` reports raw as-submitted agreement and Cohen's kappa before adjudication.
- Narrative rationale and annotator_notes prose supplied with the submissions is not included in the label-only quantitative exports.

## Adjudication records

- `researcher_adjudication_v1.jsonl`: all 20 final decisions with action, rationale, and researcher approval notes.
- `adjudicated_annotations_v1.jsonl` and `adjudicated_annotations_v1.csv`: final decisions joined to source utterances and context.
- `adjudication_integrity_audit_v1.json`: counts, enum validation, target-span validation, and limitations.

Final labels were produced through researcher-led, AI-assisted adjudication. The researcher explicitly approved each proposed decision in conversation. This is not an independent third-annotator pass. The original A/B submissions and first-pass agreement report remain separate and unchanged.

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

Three first-pass `relation_to_change` cells use `clarifies`, which is not an allowed v1 value. These labels remain unchanged in raw agreement. For the 17 rows where both values are schema-valid, agreement is 14/17 (82.4%), kappa 0.783.

## Interpretation and boundaries

The discussion distinguishes the modal force of the recommendation from changes in its scope and placement. The final formulation generalizes the recommendation beyond HTTP and HTTPS scheme definitions. Moving the sentence into the general URI section is a structural/document-organization change; it does not by itself alter normative force. DM020 explicitly recognizes that the change is normative and should be recorded as such.

Individual `decision_signal` labels must not be interpreted as group consensus. PR merge and issue closure are not sufficient evidence of consensus.

## Privacy and provenance

Speaker codes are pseudonyms, not anonymisation. Original author mapping and source URLs are kept in a separate source-map file in this public repository.
