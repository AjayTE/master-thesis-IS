# Combined human annotation pilot v1 — analysis and adjudication register

**Status:** first-pass annotations received; adjudication recommendations recorded but not yet ratified as gold labels.  
**Items:** 17 passages; two independent annotators.  
**Inputs:** the 17 source-pinned records in `corpus/experiments/rule_based_combined_pilot_v1/inputs.jsonl`.  
**Decision table:** `corpus/annotations/pilot_v1_passage_decisions.jsonl`.

## 1. Passage-level agreement

The ID-labelled submissions give this three-category confusion matrix (rows are A; columns are B):

| A \\ B | Yes | No | Uncertain | Total |
|---|---:|---:|---:|---:|
| Yes | 7 | 1 | 1 | 9 |
| No | 0 | 7 | 1 | 8 |
| Uncertain | 0 | 0 | 0 | 0 |
| **Total** | **7** | **8** | **2** | **17** |

- Exact raw agreement: **14/17 = 82.4%**.
- Among the 15 items for which B selected a determinate yes/no label: **14/15 = 93.3%**. This is a supplementary conditional figure, not the primary reliability statistic.
- Three-category, unweighted Cohen's kappa: **0.685**. The calculation uses observed agreement (14/17) and chance-expected agreement ((9×7 + 8×8 + 0×2)/17^2 = 127/289).
- A selected 9 yes / 8 no; B selected 7 yes / 8 no / 2 uncertain.

Interpret kappa cautiously. This is a 17-item pilot, not a representative sample. Seven items are versioned, positive-enriched development passages and ten are independently sampled controls. Multiple items are successive versions of closely related text in the same HTTP-003 episode, so the items are not fully independent. Do not present this as a stable reliability estimate or a benchmark result. A confidence interval and cluster-aware analysis should wait until the sample is expanded.

## 2. Passage-level cases requiring adjudication

### NTA-864842CBFD — plain-text “can” after removal of RFCXML MAY

- A: yes; B: no.
- Source: HTTP-003 input 002, commit [8bc0ea53](https://github.com/httpwg/http-core/commit/8bc0ea53faf2cafc076315bd56541781743781e2).
- Related issue: [HTTP Core issue 462](https://github.com/httpwg/http-core/issues/462) says the MAY should be expressed in prose and asks to add retrying as an option. The commit changes `&MAY;` to `can` and adds `or retry the validation request`.
- **Recommended adjudication: yes**, with force `permission_or_option`, medium confidence, and a distinct encoding/realisation note: *ordinary-language option; not an RFC 2119/BCP 14 keyword*. The sentence presents actions available to the cache, rather than merely describing an inherent capability. Keep B's concern in the adjudication rationale: a plain-text cue is not automatically normative.

This decision is important for the research question. The lexical form changed, but whether the underlying allowed behaviour remained the same is a semantic interpretation, not a cue lookup.

### NTA-F3A4A81621 — imperative registry instruction

- A: yes; B: uncertain.
- Source: HTTP-004, [Media Types registry passage](https://github.com/httpwg/http-core/blob/efb66fc82a3fc8402eed7521d6cf0b198d989448/draft-ietf-httpbis-semantics-latest.xml#L10179-L10183).
- **Recommended adjudication: yes**, as an explicit procedural instruction under the current codebook, which includes imperatives and procedural wording. Suggested force: `obligation`; actor: IANA (inferred from the registry being addressed, and should be marked as inferred); action: update the Media Types registry with the multipart/byteranges registration information.
- Scope boundary: retain a note that this is a registry-maintenance instruction, not a protocol-implementation requirement. If the intended construct were restricted to protocol requirements, the codebook would need to say so before annotation; it currently does not.

### NTA-967841BB86 — context-dependent cross-reference

- A: no; B: uncertain.
- Source: HTTP-004, [security considerations passage and its preceding paragraph](https://github.com/httpwg/http-core/blob/efb66fc82a3fc8402eed7521d6cf0b198d989448/draft-ietf-httpbis-semantics-latest.xml#L9714-L9733).
- The target says “Similar considerations apply” to request data stored and later processed. The immediately preceding paragraph gives three recommendations using “ought to”.
- **Recommended adjudication: yes, context-dependent**, with a provenance note that the action content is inherited from the preceding security guidance rather than repeated in the target sentence. Preserve B's uncertain first-pass label: the target alone does not spell out the actions. This should become a test case for context retrieval and evidence-linked proposition reconstruction, not an ordinary standalone sentence-level extraction example.

## 3. Span and dimension reconciliation

These are span-level issues even when the passage-level yes/no decisions agree.

### Coordinated alternatives — NTA-2CD2421269

A treats “send a previously stored response … or retry the validation request” as one proposition. B splits it into a MAY-send span and a separate “or retry” span. The modal governs the coordinated alternatives in one construction. **Recommended canonical representation:** one permission/option proposition with the complete coordinated action span, preserving both alternatives. Do not count the second verb phrase as a separate proposition merely because it lacks a repeated modal.

### Implicit permission and polarity — NTA-67D5C5F57B

Both annotators identify “not prohibited from storing” as permission. A labels polarity positive; B labels it mixed. **Recommended representation:** force = permission; semantic polarity = positive. Record the grammatical double negation in notes or a separate surface-form feature. Do not let grammatical negation turn an allowed action into a prohibition.

### Plain-text can and force granularity — NTA-E19AFABEA4

Both annotators label the passage yes. A uses `permission_or_option`; B uses `permission`. **Recommended representation:** `permission_or_option`, because the wording explicitly enumerates alternatives. Separately record that `can` is plain text and is not an RFCXML BCP 14 entity.

### URI-length recommendations — NTA-539D2D6227, NTA-D5D5E82A8E, NTA-F42405D998

Both annotators agree on recommendation force. Their differences concern where to put the threshold (object, scope or condition). Use a consistent normalized representation:

- actor: all senders and recipients;
- action: support;
- object: HTTPS URIs, HTTP URIs, or URIs, respectively;
- scope: protocol elements where stated;
- condition/threshold: minimum supported URI length of 8000 octets.

Keep the exact source span unchanged. Slot normalization must not alter or paraphrase the source quotation.

### Explicit MAY with coordinated alternatives — NTA-88E05032B1

Both annotators agree that the first `can either … or …` construction and the following `&MAY;` sentence express options/permission. Preserve them as two propositions because they are separate sentence-level claims: the first offers validation-failure handling alternatives; the second grants permission to send a stored response.

## 4. Span integrity and data handling

The returned span tables contain copied surface text and semantic fields, but not zero-based character offsets. Do not invent offsets. The next data-processing step is to align each supplied span to the exact `source_text`, applying only reversible presentation unescaping from the pasted CSV (for example, transport escapes around XML tags/entities). Store the original submitted surface string and the aligned source substring separately. Any zero-match or multiple-match result must be flagged for review rather than silently repaired.

The passage-level labels are fully ID-linked. The span submissions remain human text annotations and are not yet a validated offset-level gold set.

## 5. Proposed adjudicated labels (pending researcher ratification)

| Annotation ID | A | B | Proposed label | Adjudication rationale |
|---|---|---|---|---|
| NTA-864842CBFD | Yes | No | **Yes** | Ordinary-language permission/option; explicitly distinguished from formal BCP 14 MAY. |
| NTA-F3A4A81621 | Yes | Uncertain | **Yes** | Explicit procedural imperative is within the current codebook. |
| NTA-967841BB86 | No | Uncertain | **Yes — contextual** | “Similar considerations apply” inherits the adjacent “ought to” guidance; retain inherited-context provenance. |

These are researcher recommendations, not a claim that the annotators independently agreed. Preserve A and B's original first-pass labels unchanged. Any final gold record must keep both original labels, adjudicated label, adjudicator rationale, context evidence, and adjudication date as separate fields.

## 6. Interpretation boundary

This pilot demonstrates that two annotators can apply the current codebook consistently to many obvious cases while surfacing meaningful disagreements over plain-text modal language, administrative imperatives, and cross-paragraph normative inheritance. It does **not** establish extraction performance, generalisation, or a benchmark-quality gold standard. Do not report precision, recall or F1 from this pilot.

## 7. Source links

- [HTTP-003 issue 462](https://github.com/httpwg/http-core/issues/462) and [PR 468](https://github.com/httpwg/http-core/pull/468).
- [HTTP-003 commit changing MAY to prose](https://github.com/httpwg/http-core/commit/8bc0ea53faf2cafc076315bd56541781743781e2).
- [HTTP-004 URI recommendation](https://github.com/httpwg/http-core/blob/efb66fc82a3fc8402eed7521d6cf0b198d989448/draft-ietf-httpbis-semantics-latest.xml#L654-L659).
- [HTTP-004 media-type registry instruction](https://github.com/httpwg/http-core/blob/efb66fc82a3fc8402eed7521d6cf0b198d989448/draft-ietf-httpbis-semantics-latest.xml#L10179-L10183).
- [HTTP-004 security considerations and inherited “ought to” context](https://github.com/httpwg/http-core/blob/efb66fc82a3fc8402eed7521d6cf0b198d989448/draft-ietf-httpbis-semantics-latest.xml#L9714-L9733).


## 8. Source alignment of returned proposition spans

- Compared both blinded-batch passage texts against the source-pinned extraction input. All 17/17 passages in each batch match the corresponding pinned source text exactly.
- Transcribed the supplied A and B proposition-span CSVs into a 24-record span dataset (13 A spans; 11 B spans) and aligned each quotation against its exact source passage.
- **23/24 spans (95.8%)** have unique source matches after reversible display/CSV unescaping and whitespace normalization. Source offsets are 0-based Python Unicode code-point offsets, end-exclusive, into the exact pinned `source_text`. Exact source substrings are stored with their offsets.
- The sole nonmatch is A's span for `NTA-F3A4A81621`: the quote uses `https://iana.org`, while the assigned passage and pinned source contain `https://www.iana.org/assignments/media-types`. No offsets are fabricated. The passage-level yes label remains unaffected, but this span requires manual correction or exclusion from span-level gold.
- For `NTA-2CD2421269`, A marks the coordinated `MAY send ... or retry` content as one span; B separates the second alternative into a third span. B's two adjacent pieces can be recombined across the comma-space boundary to reproduce A's span. This is a segmentation disagreement, not necessarily a disagreement about the underlying proposition.
- The 23 successful alignments are technical source-match validation only. They do not establish that the annotators selected ideal proposition boundaries or that the semantic slots are correct. Both original annotator records remain preserved.


## 9. Span-level comparison and proposed canonical representations

### Shared passages with both annotators marking yes

| Passage | Span comparison | Semantic-field comparison | Proposed handling |
|---|---|---|---|
| NTA-88E05032B1 | Both spans have identical source boundaries (2 pairs). | Force and actor agree; action wording differs slightly. | Retain two propositions; normalize the action descriptions without changing source spans. |
| NTA-539D2D6227 | Identical source boundary. | Both use recommendation; the 8000-octet threshold is placed in object by A and scope by B. | Actor = all senders and recipients; action = support; object = HTTPS URIs; condition = minimum length 8000 octets. |
| NTA-67D5C5F57B | Identical source boundary. | Both use permission; A says positive polarity, B mixed. | Semantic polarity = positive; record the grammatical double negative separately. |
| NTA-2CD2421269 | First span identical. A uses one span for the second sentence; B splits the MAY-send and retry alternatives. | B's p2 and p3 together express the same coordinated action as A's p2. | Combine B p2+p3 (restoring the comma-space boundary) as one proposition governed by MAY. |
| NTA-E19AFABEA4 | Identical source boundaries (2 pairs). | p1 aligns. For p2, A says permission_or_option and B permission; both include send-or-retry wording. | Normalize p2 as permission_or_option because one modal governs two alternatives. |
| NTA-D5D5E82A8E | Identical source boundary. | Both use recommendation; threshold is distributed differently across object/scope. | Same slot convention as NTA-539D2D6227, with HTTP URIs. |
| NTA-F42405D998 | Identical source boundary. | Both use recommendation; object, scope and condition division differs. | Actor = all senders and recipients; action = support; object = URIs; scope = protocol elements; condition = minimum length 8000 octets. |

Among the seven passages on which both annotators chose yes, nine proposition boundaries are identical. The second sentence of NTA-2CD2421269 is the one segmentation difference: B's two adjacent fragments recombine into A's single span. This is not a 9/10 accuracy metric; it is a descriptive boundary comparison on the jointly-positive cases only.

### Provisional canonical field conventions

1. Keep source spans immutable; normalize only the semantic slots.
2. Keep the 8000-octet threshold in `condition`, rather than mixing it into `object` or `scope`.
3. Use `permission_or_option` when one modal governs explicitly coordinated alternatives.
4. Distinguish semantic polarity from grammatical negation. “Not prohibited from storing” is positive permission.
5. Where context supplies the proposition, explicitly mark inherited/contextual force and preserve the linked context evidence.

Machine-readable provisional records are stored in:
- `corpus/annotations/pilot_v1_adjudication_candidates.jsonl` — 17 passage-level candidate decisions, retaining both raw labels.
- `corpus/annotations/pilot_v1_span_adjudication_candidates.jsonl` — 14 proposed canonical span/context records.

All candidate labels remain pending researcher ratification; they are not yet a gold-standard release.


## 10. First rule-baseline comparison against proposed human labels

A separate report and JSON result are stored at `docs/rule_based_vs_human_pilot_v1.md` and `corpus/experiments/rule_based_combined_pilot_v1/human_eval_v1.json`. This is a pilot passage-presence diagnostic, not a benchmark. It uses proposed adjudication labels, the committed offline source-logic replay output, and explicit limitations around positive enrichment, repeated versions, and non-execution of the repository CLI.


## 11. Researcher ratification of the three disputed passage labels — 2026-12-31

The researcher explicitly accepted all three proposed adjudications. The passage-level dataset is now promoted to finalized adjudicated labels:

| Annotation ID | A | B | Final label | Adjudication |
|---|---|---|---|---|
| NTA-864842CBFD | Yes | No | **Yes** | Plain-text `can` expresses options in the revised passage. The issue explicitly proposed expressing MAY in prose; this is ordinary-language permission/option, not a formal BCP 14 cue. |
| NTA-F3A4A81621 | Yes | Uncertain | **Yes** | “Please update” is a procedural registry instruction within the codebook. It is not classified as a protocol-implementation requirement. A's copied span had an altered URL, retained as a separate span-integrity issue. |
| NTA-967841BB86 | No | Uncertain | **Yes — contextual** | “Similar considerations apply” inherits the three ought-to recommendations in the preceding security paragraph. The record stores the context dependency and inherited source excerpt explicitly. |

The finalized passage-level file is `corpus/annotations/adjudicated_passage_decisions_v1.jsonl`, validated against `schemas/adjudicated_passage_decision.schema.json`. All 17 records retain both independent annotators' raw labels and confidence values. Fourteen labels were finalized through independent agreement; three were finalized through researcher adjudication.

**Scope of ratification:** this decision finalizes passage-level yes/no labels. It does not silently promote all 14 span candidates to final gold propositions. Proposition boundary, semantic-slot and context-inheritance representations remain separately documented candidates pending span-level review. The altered IANA URL quotation has no fabricated offset.


## 12. Proposition-level adjudication proposal v1

**Passage-level labels are finalized; proposition-level structures remain proposals.** This package contains 13 direct-span candidates reconstructed from the supplied A/B span tables and 3 contextual-inheritance candidates for NTA-967841BB86.

### Candidate inventory

| Passage | Candidate propositions | Evidence status |
|---|---:|---|
| NTA-88E05032B1 | 2 | Shared A/B boundaries |
| NTA-539D2D6227 | 1 | Shared boundary; slot normalization |
| NTA-67D5C5F57B | 1 | Shared boundary; polarity normalization |
| NTA-864842CBFD | 2 | A-only spans; passage label ratified yes |
| NTA-D5D5E82A8E | 1 | Shared boundary; slot normalization |
| NTA-E19AFABEA4 | 2 | Shared boundaries; force normalization |
| NTA-F42405D998 | 1 | Shared boundary; slot normalization |
| NTA-2CD2421269 | 2 | First boundary shared; second is A's full span versus B's two fragments |
| NTA-F3A4A81621 | 1 | A-only span; source-corrected quotation |
| NTA-967841BB86 | 3 | Researcher reconstruction from preceding normative context |

The machine-readable candidate file is `corpus/annotations/human_proposition_adjudication_candidates_v1.jsonl`; its structure is defined in `schemas/human_proposition_adjudication_candidate.schema.json`.

### Normalization decisions proposed

1. **Modal surface and normative force are separate.** Preserve `can`, `&MAY;`, `&RECOMMENDED;`, `not prohibited`, and imperative `Please update` as observed surface forms. Do not infer force only from the cue string.
2. **Coordinated alternatives share one proposition when one modal governs them.** In NTA-2CD2421269, B's fragments “MAY send...” and “or retry...” are recombined into the one full source sentence. This is a segmentation normalization, not an additional proposition.
3. **Action and object are separated from the threshold/domain.** URI recommendations use action=`support`, object=URI type, and scope=the 8000-octet minimum and, where applicable, protocol elements.
4. **Semantic polarity is not grammatical polarity.** “Not prohibited from storing” is positive permission. The double negative is preserved as the modal realisation, not encoded as a negative permission.
5. **Explicit exceptions stay separate.** “Subject to its constraints on doing so” remains the exception on the cache's stored-response option.
6. **Inferred actors are marked.** The IANA registry maintainer and context-inherited resource-implementation actor are explicitly marked as inferred from context.

### Context-inherited proposition treatment

NTA-967841BB86 is not one free-standing instruction. The target sentence says that “similar considerations apply” to request data when stored and later processed. The immediately preceding paragraph supplies three distinct `ought to` recommendations:

- resource implementations ought to avoid use of request data in instruction-processing contexts;
- parameters ought to be compared to fixed strings and acted upon accordingly rather than passed through an interface unprepared for untrusted data;
- received data not based on fixed parameters ought to be filtered or encoded to prevent misinterpretation.

The candidate set therefore represents three inherited propositions, each linked to the exact target application passage. The source excerpt was retrieved from the pinned RFCXML revision. Character offsets into the complete XML file were not calculated for those three contextual source quotations; none are invented. The target application sentence itself has checked offsets in the pinned input passage.

### Span-level evidence and unresolved items

- 13 direct candidates are proposed; 10 derive from source boundaries supplied by both annotators, while 3 derive from a single annotator's span or a source-corrected reconstruction after passage-level adjudication.
- On the seven passages where both annotators independently selected “yes”, nine corresponding proposition boundaries match exactly. NTA-2CD2421269's second proposition is the one segmentation disagreement.
- The IANA span uses the source-exact URL in the candidate record, but A's submitted quote remains preserved as a nonmatching original. This candidate should not be considered independently source-aligned from A.
- URI threshold placement and force granularity on coordinated `can` alternatives are semantic-slot decisions, not span-boundary disagreements.
- All 16 records are marked `pending_span_level_ratification`. The passage-level ratification does not automatically ratify proposition boundaries or every proposed semantic slot.


## 13. Proposition-level reference set — ratified and frozen

On 2026-12-31, the lead researcher explicitly accepted the proposed proposition structures and normalization conventions. The candidate queue in Section 12 is therefore superseded by a separate finalized reference layer:

- `corpus/annotations/adjudicated_propositions_v1.jsonl`: 16 records conforming to the normative-proposition v1 data contract, each with `annotation_status=adjudicated`.
- `corpus/annotations/adjudicated_proposition_span_provenance_v1.jsonl`: adjudication method, annotator references, pinned-source hashes, exact full-document offsets, line locators, and contextual application links.
- `schemas/adjudicated_proposition_span_provenance.schema.json`: schema for the provenance sidecar.
- `tests/test_adjudicated_propositions.py`: regression tests for schema validation, hashes, direct passage offsets, inherited context, and known adjudication edge cases.

### Frozen reference composition

| Origin | Count | Treatment |
|---|---:|---|
| Direct proposition spans | 13 | Exact source span and structured proposition |
| Context-inherited propositions | 3 | Preceding `ought to` recommendations linked to the target application sentence |
| **Total** | **16** | **Adjudicated proposition records** |

Of the 13 direct candidates, nine have independently matching A/B span boundaries, one recombines B's two fragments to match A's complete coordinated proposition, two were supplied only by A after the passage-level disagreement was researcher-adjudicated, and one uses a source-corrected quotation after A's shortened IANA URL was identified. The original annotation records remain unchanged and linked.

### Source-level provenance

All 16 proposition surfaces were located exactly in the raw RFCXML files at their pinned commit SHAs. The provenance sidecar stores SHA-256 digests for the full source file and each exact proposition surface, zero-based end-exclusive offsets measured in Python Unicode code points, and corresponding line locators.

For the three contextual records, the exact antecedent recommendation in the preceding paragraph is the proposition surface. The sentence “Similar considerations apply...” is stored separately as the contextual application span, with its own source offsets and input-passage offsets. This represents inherited normative scope without pretending that the target sentence repeats the antecedent action.

Version order is taken from the dedicated versioned-extraction input manifest, not from local order values assigned to sampled control passages. The six version identifiers represented here retain their original chronology values: HTTP-003 orders 0, 1, 5, and 6; HTTP-004 orders 1 and 2.

### Interpretation boundary

- All 16 proposition records are finalized as a small, human-adjudicated pilot reference set. The earlier 17 passage decisions remain a separate layer.
- These 16 are not 16 independent passages: three are inherited propositions from one contextual passage. Passage-level reliability statistics must continue to use the 17 passage units, not proposition rows.
- `requirement_family_id` remains null throughout. No cross-version identity or semantic-change direction has been adjudicated by this step.
- The URI recommendations, coordinated alternatives, double-negative permission, procedural registry instruction, and contextual inheritance are represented explicitly in the structured dimensions.
- This is not yet a representative benchmark or evidence of generalisation. It is the frozen reference layer for the next controlled extraction and alignment experiments.
