# Cross-case discourse annotation analysis v1

**Analysis ID:** `DISCOURSE-ANNOTATION-CROSS-CASE-V1`  
**Status:** completed descriptive analysis of the four frozen first-pass A/B annotation batches.  
**Portfolio:** HTTP-007 (41), HTTP-006 (16), HTTP-004 (20), HTTP-010 (37); total **114 paired contributions**.  
**Reference layer:** researcher-led, AI-assisted adjudications; not an independent third-annotator pass.

## 1. Purpose and scope

This analysis brings together the four completed discourse-rich annotation batches. Its purpose is to identify which annotation dimensions are comparatively stable, where the two annotators apply labels differently, and which protocol or schema distinctions need further operationalisation before the annotations are used as evaluation evidence.

The source of reliability evidence is the original A/B first-pass submissions. Adjudicated labels are kept separate and are used only as a researcher-approved reference layer for descriptive category counts and disagreement review. No first-pass label is overwritten or silently normalised.

All four A/B datasets were joined by `annotation_id`. Each pair had identical, unique ID sets: 41, 16, 20 and 37 respectively. The 114 units are a purposive census of text-bearing contributions within four selected case discussions, not a random sample of all HTTP Core discussion or standards-development activity.

## 2. Calculation protocol

For the six categorical dimensions, the analysis reports raw agreement and nominal Cohen's `κ`. Confidence is ordinal and is assessed with linear-weighted Cohen's `κ`, using the order low < medium < high.

Empty `secondary_move` values are retained as a shared blank category: the protocol treats secondary moves as optional, and absence of a second move is itself a meaningful coding decision. The seven-field exact-match count includes the six categorical dimensions plus confidence. Target normative spans are assessed separately and are not included in that seven-field count.

Submitted values are compared as submitted, after trimming leading and trailing whitespace. In particular, the literal `clarifies` in `relation_to_change` is retained as an observed category in the primary first-pass statistic even though it is not allowed by the v1 schema. It is not automatically converted to `explains`, `revises_wording` or any other value.

Two supplementary summaries are provided:
- **Pooled statistics** combine all 114 paired units.
- **Mean episode statistics** give each of the four episode-level kappas equal weight, regardless of batch size.

Neither is a population estimate. Because the cases are purposive and structurally different, episode-specific values remain essential.

## 3. Pooled first-pass agreement

| Dimension | Agreement | Raw agreement | Pooled Cohen's κ | Mean episode κ |
|---|---:|---:|---:|---:|
| Primary discourse move | 94/114 | 82.5% | **0.804** | 0.797 |
| Secondary discourse move | 74/114 | 64.9% | 0.513 | 0.518 |
| Normative stance | 81/114 | 71.1% | 0.635 | 0.611 |
| Relation to change | 76/114 | 66.7% | 0.612 | 0.600 |
| Decision signal | 96/114 | 84.2% | 0.621 | 0.699 |
| Reply relation | 70/114 | 61.4% | **0.373** | 0.375 |
| Confidence (linear-weighted) | 102/114 | 89.5% | **0.202** | 0.167 |

Primary discourse-move classification is the strongest pooled dimension. Reply relation is the weakest categorical dimension. Confidence demonstrates why raw agreement must not be interpreted on its own: both annotators frequently selected high confidence, producing 89.5% raw agreement but a much lower weighted kappa.

Exact agreement across all six categorical fields was 20/114 (17.5%). Exact agreement across all seven fields, including confidence, was 18/114 (15.8%). These strict conjunctions are intentionally demanding: a single differing secondary label or confidence judgement makes a row non-identical. They are not substitutes for the field-level statistics.

## 4. Episode-level heterogeneity

The table reports Cohen's `κ` for each case. Confidence uses linear weighting; other fields use nominal weighting.

| Case (n) | Primary | Secondary | Stance | Relation to change | Decision | Reply relation | Confidence |
|---|---:|---:|---:|---:|---:|---:|---:|
| HTTP-007 (41) | 0.777 | 0.514 | 0.410 | 0.565 | 0.233 | 0.400 | 0.221 |
| HTTP-006 (16) | 0.713 | 0.628 | 0.548 | 0.608 | 1.000 | 0.600 | 0.448 |
| HTTP-004 (20) | **0.886** | 0.577 | 0.705 | 0.643 | 0.778 | 0.167 | 0.000 |
| HTTP-010 (37) | 0.811 | 0.352 | **0.780** | 0.584 | 0.787 | 0.334 | 0.000 |

The same field behaves differently across cases. Decision-signal agreement ranges from 0.233 in HTTP-007 to 1.000 in HTTP-006; the latter is based on only 16 contributions and should not be read as proof that the category is universally easy to apply. Reply-relation agreement is weak in HTTP-004 and HTTP-010, and only moderate in HTTP-006. Confidence kappa is zero or near zero in HTTP-004 and HTTP-010 despite high raw agreement.

This heterogeneity supports the decision to report episode-level results alongside pooled results. The cases differ in their discussion structures and focal tasks; the pooled values cannot stand alone.

## 5. Main disagreement patterns

### 5.1 Reply relation: broad versus specific links

Pooled reply-relation `κ` is 0.373. A recurring disagreement is whether a contribution merely `responds_to` an earlier message or whether it specifically `clarifies`, `contests` or `supports` it.

The most frequent directed A-to-B disagreements were:
- `clarifies → responds_to`: 8 units;
- `supports → responds_to`: 7 units;
- `contests → responds_to`: 7 units;
- `responds_to → contests`: 7 units;
- `no_clear_relation → responds_to`: 5 units.

The prevalence margins reinforce this interpretation: annotator A used `responds_to` on 59/114 contributions (51.8%), while annotator B used it on 76/114 (66.7%). This is not simply random disagreement; it is a difference in how broadly the generic relation is applied. The codebook should more explicitly distinguish a platform/thread response from a specific rhetorical relation, and should state when the source's reply structure is insufficient to infer either.

### 5.2 Decision signal: open discussion versus no signal

Decision-signal agreement is 84.2% raw but pooled `κ` is 0.621, with substantial case variation. The most frequent mismatch was annotator A's `defer_or_open` versus annotator B's `no_signal` (8 units). There were also four `reject → no_signal` disagreements in the A-to-B direction.

The protocol already says not to infer decisions from GitHub review status, issue closure or PR merge. The remaining boundary to sharpen is the threshold for calling a contribution an explicit signal that the issue remains open, rather than an ordinary question, proposal or discussion turn. The HTTP-007 pattern suggests this deserves particular attention.

### 5.3 Normative stance: stance toward the focal change

Pooled normative-stance `κ` is 0.635. Common disagreements include `not_applicable` versus `supports` (7 A-to-B cases), and `qualifies_or_modifies` versus `supports` (6 A-to-B cases). This suggests that coders sometimes differ on whether an utterance takes a substantive position on the focal change, merely discusses editorial/process matters, or supports a proposal while qualifying its details.

The protocol should keep the reference point explicit: stance is toward the focal change, not a generic sentiment toward the utterance or the speaker's own suggestion. The boundary between `neutral_or_descriptive` and `not_applicable` also needs more positive and negative examples.

### 5.4 Relation to change: field-boundary leakage

The v1 schema permits `clarifies` in `reply_relation`, but does not permit it in `relation_to_change`; the latter uses `explains` and `revises_wording` for nearby functions. Nevertheless, `clarifies` was submitted 22 times in `relation_to_change`, across 17 distinct contributions:
- HTTP-007: 6 invalid cells / 5 units;
- HTTP-006: 0 / 0;
- HTTP-004: 3 / 3;
- HTTP-010: 13 / 9.

The raw submitted-value result remains the primary result: 76/114 agreement, `κ` = 0.612. As a sensitivity analysis only, excluding every unit where either annotator used a schema-invalid relation value leaves 97 paired units, with 71/97 agreement (73.2%) and `κ` = 0.682. This valid-pair subset is not a replacement for the full result; exclusion changes the sample and category prevalence.

The recurrence across three cases points to a codebook/interface boundary problem, not an isolated typo. Future instructions should explicitly contrast a contribution that clarifies the focal change with one that clarifies a previous contribution. The original v1 values must remain untouched.

### 5.5 Confidence: weakly discriminating and not calibrated

Annotator A marked 109/114 contributions high confidence; annotator B marked 103/114 high. Neither used low confidence in these four batches. The high raw agreement is therefore dominated by a common default. Weighted `κ` = 0.202 indicates little agreement beyond that prevalence pattern.

Confidence should remain descriptive metadata, not be presented as calibrated uncertainty or as a strong reliability dimension. Any later calibration claim would require checking confidence against independently assessed correctness or adjudication error, and should not be inferred from inter-annotator agreement alone.

## 6. Target normative spans

Target-span decisions show a strong coder asymmetry:
- both annotators left the span blank on 79 contributions;
- both supplied a span on 18 (11 exact matches and 7 different spans);
- annotator A alone supplied a span on 17;
- annotator B alone supplied a span on 0.

The A-only pattern appears in every case: 11 in HTTP-007, 2 in HTTP-006, 1 in HTTP-004 and 3 in HTTP-010. Of the 18 jointly selected spans, 11 are exact after trimming outer whitespace. This points to uncertainty about when a normative span should be selected, not only where its boundaries should fall.

The adjudicated reference layer contains 22 non-empty target spans across the 114 contributions. That count is a researcher-approved coding outcome, not a prevalence estimate for normative text in standards discussions. The next protocol revision should show examples of (a) an utterance that states or proposes a normative formulation, (b) an utterance that merely discusses a rule without containing its formulation, and (c) a quotation in contextual material that must not be attributed to the current utterance.

## 7. Descriptive profile of the adjudicated reference layer

The final labels provide a compact descriptive view of the 114 contributions. They are researcher-approved, AI-assisted adjudications, not independent gold labels.

| Dimension | Most frequent adjudicated labels |
|---|---|
| Primary move | objection 17; clarification 15; proposal 14; question 13; rationale 12 |
| Normative stance | not applicable 38; neutral/descriptive 25; supports 23; qualifies/modifies 17; opposes 11 |
| Relation to change | explains 29; revises wording 27; records status 15; contests 12; introduces 10 |
| Decision signal | no signal 92; defer/open 9; reject 8; accept 5 |
| Reply relation | responds to 55; contests 23; no clear relation 16; clarifies 10; implements 7; supports 3 |
| Secondary move | blank 54; rationale 21; question 9; objection 9; editorial suggestion 7 |

The predominance of `no_signal` is expected in a message-level discourse sample: most contributions are not themselves explicit acceptance or rejection events. It must not be interpreted as a lack of eventual working-group agreement. Likewise, an utterance-level `accept` or `reject` is not equivalent to formal group consensus.

## 8. Implications for the research design

The current evidence supports a differentiated treatment of the annotation dimensions:

1. **Retain primary discourse move as the most promising discourse-classification target.** Report all four episode values and the pooled result.
2. **Treat secondary move as optional and lower-confidence.** Keep it in the dataset, but do not make a strong claim from its pooled `κ` of 0.513.
3. **Keep stance and relation-to-change as separate constructs.** Their definitions need sharper reference points and boundary examples, especially for editorial/process statements and explanation versus revision.
4. **Treat decision signal as case-sensitive.** Require explicit textual evidence; do not infer a decision from platform workflow metadata.
5. **Treat reply relation as exploratory until refined.** Distinguish a direct reply edge from rhetorical relations such as support, contestation and clarification.
6. **Do not use annotator confidence as a calibrated model target yet.**
7. **Evaluate target-span selection separately from discourse-move labels.** The current asymmetry requires a clarified inclusion rule before span agreement can support stronger claims.

The first-pass labels are frozen. Any codebook revision should be versioned for future annotation and documented as a prospective protocol change; it must not rewrite the original submissions or retroactively improve the reported first-pass agreement.

## 9. Limitations

- This is a purposive contrastive sample from one IETF working group, not a random sample of standards-development activity.
- The four cases differ in size (16–41 units), topic and discussion structure.
- Pooled kappa does not model within-episode dependence and can conceal case-specific variation.
- Kappa is sensitive to category prevalence; raw agreement and annotator-specific prevalence are therefore shown alongside it.
- Adjudication was researcher-led and AI-assisted. It is not independent third-annotator evidence.
- The analysis concerns discourse annotations, not yet the full end-to-end reconstruction of normative requirements. It does not by itself establish the accuracy of proposition extraction, semantic interpretation, version alignment or evidence-chain reconstruction.
- No population-level inference or cross-standards-body generalisation is supported.

## 10. Reproducibility and files

- Reproduction script: [`scripts/analyze_discourse_annotation_agreement.py`](../scripts/analyze_discourse_annotation_agreement.py)
- Machine-readable summary: [`summary.json`](../corpus/experiments/discourse_annotation_cross_case_v1/summary.json)
- Row-level disagreement inventory: [`disagreement_inventory_v1.jsonl`](../corpus/experiments/discourse_annotation_cross_case_v1/disagreement_inventory_v1.jsonl)
- Input blob-SHA manifest: [`inputs_manifest_v1.json`](../corpus/experiments/discourse_annotation_cross_case_v1/inputs_manifest_v1.json)

The summary and inventory were recomputed from the exact committed A/B and adjudicated files via repository read access. The Python reproduction script was added in the same research session but was not executed in this connector-only environment. No local test-suite pass or CI run is claimed.
