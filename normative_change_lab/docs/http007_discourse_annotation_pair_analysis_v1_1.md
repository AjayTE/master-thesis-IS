# HTTP-007 discourse annotation: first-pass comparison and provisional adjudication (v1.1)

## Executive finding

Two submitted annotation files were joined by annotation_id. Both contain the same 41 unique records (DM-001–DM-041); B's rows are shuffled, which does not affect the join. The raw A CSV and raw B Markdown are retained alongside parsed JSONL copies. Parsed copies preserve annotation fields, blanks, rationales, and notes.

This is a useful pilot, not a finalized gold set. Primary discourse-move agreement is comparatively strong (33/41; 80.5%; nominal Cohen's κ = 0.777). Agreement is weaker for stance, reply relation, and particularly decision signals. The clearest protocol defect is that both annotators used "clarifies" in relation_to_change, although that field does not permit it: five distinct units, six invalid cells.

A separate research-assistant adjudication candidate exists for all 41 units. Its status is research_assistant_candidate_pending_researcher_approval. It is not independent annotation, consensus, or gold data. Both original submissions are preserved unchanged in each candidate record.

## Analysis method

- 41 paired records, joined by ID; A and B have identical unique ID sets.
- B's Markdown code fence and non-data wrapper text were excluded only for parsing; the raw Markdown is preserved.
- Agreement is reported separately for each construct; no pooled κ is calculated.
- Blank secondary-move and target-span fields are treated as empty values, not missing records.
- Free-text rationales/notes are retained but not scored with κ.
- Confidence is ordinal (low < medium < high); its κ uses linear weights. Because only high and medium occur, linear and quadratic weighting coincide here.

## First-pass inter-annotator agreement

| Dimension | Exact agreement | Raw agreement | κ | κ type |
|---|---:|---:|---:|---|
| Primary discourse move | 33/41 | 80.5% | 0.777 | Nominal |
| Secondary move | 27/41 | 65.9% | 0.514 | Nominal |
| Normative stance | 23/41 | 56.1% | 0.410 | Nominal |
| Relation to change (as submitted) | 27/41 | 65.9% | 0.565 | Nominal |
| Decision signal | 28/41 | 68.3% | 0.233 | Nominal |
| Reply relation | 24/41 | 58.5% | 0.400 | Nominal |
| Confidence | 36/41 | 87.8% | 0.221 | Linear-weighted ordinal |

Only 3/41 units match exactly across the six coded categorical dimensions plus confidence. This strict multi-field result is not a substitute for dimension-specific coefficients.

### Distributional caution

A assigned no_signal 26 times, defer_or_open 9 times, accept 3 times, and reject 3 times. B assigned no_signal 37 times, defer_or_open 2 times, accept 2 times, and reject 0 times. This suggests different thresholds for inferring decisions from questions, resistance, and workflow updates.

A used high confidence 37 times and medium 4; B used high 38 and medium 3; neither used low. The high raw agreement is prevalence-heavy, and the low weighted κ indicates little discrimination. Future instructions should calibrate confidence and discourage default high ratings.

## Target normative span comparison

| Pattern | Units |
|---|---:|
| Both blank | 25 |
| Both supplied a span | 5 |
| A only | 11 |
| B only | 0 |
| Exact normalized match among both-filled cases | 2 |

A supplied spans for 16 units and B for 5. Exact non-empty matches are DM-004 and DM-011. Whitespace/entity normalization was used only for the diagnostic equality check; original submissions remain unchanged. The asymmetry indicates disagreement about whether a span should be supplied, not merely about exact character boundaries.

## Schema/codebook defect

The v1 schema permits introduces, supports, contests, narrows, broadens, explains, revises_wording, records_status, unrelated, and unclear in relation_to_change. "clarifies" is not valid there; it belongs to reply_relation.

| Unit | Invalid submission(s) |
|---|---|
| DM-012 | B: clarifies |
| DM-014 | A: clarifies |
| DM-026 | A: clarifies |
| DM-036 | A and B: clarifies |
| DM-037 | A: clarifies |

There are six invalid cells across five units. On the 36 units where both entries are in-schema, relation-to-change agreement is 26/36 (72.2%; κ = 0.633). This is diagnostic only and must be shown alongside the full submitted-value result (27/41; κ = 0.565).

## Interpretation

**Primary move is the most reproducible dimension.** Annotators often converge on whether a contribution is a question, objection, clarification, proposal, rationale, or procedural update even when they differ on secondary functions, stance, or relation fields. Keep one primary label and make secondary labels optional.

**Decision signals require an explicit evidence threshold.** A question, ordinary objection, review request, workflow update, or stated wish to merge is not a decision signal unless it explicitly accepts, rejects, or defers an identifiable proposal. “No conclusion reached” is a clear deferral; “revert that” directed at a current revision is an explicit rejection.

**Editorial stance must be separated from technical stance.** Punctuation, list structure, headings, names, and readability should normally receive not_applicable for normative stance. They remain relevant discourse moves. A substantive question about a rule's scope is neutral_or_descriptive unless a position is taken.

**Reply relation is not chronology.** A direct answer can be clarifies; an explicit rebuttal contests; an edit made in response to a suggestion implements. Nearby timestamps alone do not establish a reply.

**Span inclusion needs a precise threshold.** Include exact normative text proposed/asserted by the speaker, and an external normative quotation only when it is explicitly the object of discussion. Exclude illustrative examples, pure rationale, status reports, and editorial/naming suggestions. Preserve source entity encoding.

## Provisional adjudication

The separate candidate file contains all 41 IDs, both unchanged annotator records, proposed field values, and a short case-specific rationale. Interpretive cases include DM-002, DM-008, DM-013, DM-014, DM-016, DM-021, DM-027, DM-030, DM-031, DM-036, DM-037, DM-039, DM-040, and DM-041. These deserve human researcher review before promotion to gold.

## Limitations and next use

1. One selected positive case and 41 utterances cannot establish reliability across standards-development discussions.
2. The adjudicator is not a third independent annotator.
3. The submitted values and v1 agreement must remain frozen.
4. Use v1.1 for a fresh independent round or future episode; do not silently relabel v1 data under revised definitions.
5. A final gold layer requires explicit human researcher approval and date.

The pilot does not invalidate the project. It exposes a tractable codebook problem and several dimensions requiring better operational definitions. The next stage should rigorously separate original agreement, provisional adjudication, and researcher-approved gold data.


## Reproducibility

Run normative_change_lab/scripts/compare_http007_discourse_annotations.py with Python 3 to recalculate the first-pass agreement, the invalid relation-to-change values, and the target-span diagnostics from the preserved parsed A/B JSONL records. The script uses only the Python standard library. The output JSON is written beside the paired submissions by default.
