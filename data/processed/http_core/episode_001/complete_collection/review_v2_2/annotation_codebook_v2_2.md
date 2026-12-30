# HTTP-EPISODE-001 — Annotation codebook v2.2

**Status:** Revised pilot codebook, informed by the first collaborative calibration and the independent second-annotator submission.  
**Scope:** GitHub discussion records concerning HTTP GET and DELETE request bodies in issues #202/#258 and PRs #250/#300.

## 1. Purpose and unit of annotation

The annotation target is an **atomic discourse unit**: the smallest span that performs one distinguishable argumentative, propositional, evidential, clarifying, or procedural move relevant to the research question.

One GitHub record may contain zero, one, or several atomic units. The number of units is not fixed in advance.

### Segmentation rules

1. Split a source when it contains distinct propositions, different target methods, different discourse functions, or separate argumentative moves that could be evaluated independently.
2. Do not split every sentence automatically. Keep multiple sentences together when they jointly support one proposition or one coherent argumentative move.
3. Split an evidential/rationale passage from a proposal when the evidence and proposed action are independently meaningful. Example: a comment may first describe interoperability failures and then propose a `SHOULD NOT` recommendation.
4. Split a procedural objection from a substantive technical position when they are different. Example: objecting to including a DELETE change in a particular PR is not necessarily opposition to discouraging DELETE bodies in general.
5. When an author reports another participant's position, annotate the reported position as a unit and identify the attributed speaker. Do not attribute the position to the reporter.
6. Use the smallest verbatim span that adequately expresses the act. Preserve negation, modality, hedging, and qualifications. If several non-contiguous sentences are needed, include the shortest continuous span that preserves the meaning and explain the choice in `annotator_notes`.
7. A record that only links an issue and PR (e.g. “Fixes #202”) may be retained as source/provenance data without an atomic discourse annotation. Do not invent a discourse act to fill a row.

### Examples from the calibration exercise

- **D001:** A report of interoperability problems can be one evidence unit; the two different recommendations (“SHOULD not add” and “SHOULD reject”) are separate proposal units.
- **D007/D013:** A request to remove DELETE from a particular PR is a process/scope objection. It is not automatically opposition to every possible restriction on DELETE bodies.
- **D027:** The intended target semantics, criticism of RPC-style use, proposed alternative methods, and recommendation to treat DELETE like GET are distinguishable moves.
- **D028:** Agreement that a payload should not redirect deletion to unrelated resources can coexist with a qualification that a payload might add information about deletion of the identified resource.
- **D045:** Do not compress an example-specific argument, header-field argument, and broader interoperability/security argument into one unit if each makes a separable claim.

## 2. Source and attribution fields

The following fields are immutable provenance copied from the source collection:

- `source_record_key`
- `source_record_type`
- `source_scope`
- `github_record_id`
- `created_at_utc`
- `author`
- `title`
- `source_url`
- `source_text`

`source_url` must be the full record URL, not only `https://github.com`.

Annotation fields:

- `unit_id`: unique ID, e.g. `D001-U01`. Number units in source order.
- `source_span_text`: exact quotation from `source_text` supporting this unit.
- `attributed_to`: person whose position is expressed when the source author reports or quotes another person's position. Leave blank when the unit represents the source author's own position. The `author` field always remains the GitHub record author.
- `stance_target`: short description of the specific proposal, practice, interpretation, or process decision toward which the stance is directed. This field is required whenever `stance` is not `descriptive_no_position` or `unclear`.

## 3. Annotation dimensions

### 3.1 `discourse_function`

Select the primary function of the atomic unit:

- `proposal`: advances a possible action, requirement, recommendation, or wording.
- `objection`: challenges a proposal, interpretation, action, or process decision.
- `support`: explicitly endorses or agrees with a proposition or proposal.
- `clarification`: explains or narrows the meaning of an existing statement without necessarily proposing a new requirement.
- `technical_rationale`: gives technical reasoning for or against a position.
- `evidence_or_experience`: supplies an example, observation, implementation report, or other evidence.
- `decision_or_summary`: reports a decision, meeting outcome, or state of discussion without necessarily advocating it.
- `procedural`: concerns process, scope, assignment, documentation, sequencing, or where an issue should be handled.
- `other`: none of the above; explain in notes.

Use the most specific primary function. If a span contains separable functions, split it rather than selecting multiple functions for one row.

### 3.2 `stance`

Stance is the position of the speaker represented by the unit **toward the target identified in `stance_target`**. It is not the annotator's opinion, and it is not automatically the logical polarity of the neutral paraphrase in `proposition_text`.

Allowed values:

- `supports`
- `opposes`
- `conditional_or_mixed`
- `descriptive_no_position`
- `unclear`

Rules:

1. If `attributed_to` is populated, code the attributed speaker's stance, not the GitHub comment author's stance, unless the text clearly indicates otherwise.
2. If the speaker reports a state of affairs without endorsing it (e.g. “there was general agreement”), use `descriptive_no_position`.
3. A participant can oppose inclusion of a change in a specific PR while remaining neutral about the technical proposal itself. Set `stance_target` to the PR-scope/process decision.
4. A participant can agree with one part of an argument and qualify another. Split the units or use `conditional_or_mixed` where the position is genuinely mixed within one inseparable act.
5. Keep `discourse_function` and `stance` separate. For example, an `objection` can have `stance=conditional_or_mixed` if it objects only under certain conditions.

### 3.3 `target_method`

Use one of:

- `GET`
- `DELETE`
- `OTHER`
- `MULTIPLE`
- `NONE`
- `UNCLEAR`

Use `MULTIPLE` only when the atomic unit explicitly addresses more than one method. Do not use it just because the surrounding source record mentions GET and DELETE elsewhere.

### 3.4 `proposition_relation`

Describe how the unit relates to the proposition or change under discussion:

- `introduces`
- `supports`
- `challenges`
- `qualifies`
- `revises`
- `withdraws`
- `reports_state_of`
- `clarifies`
- `proposes_alternative_to`
- `none`
- `unclear`

This field is distinct from `discourse_function`. Example: a `procedural` unit can have `proposition_relation=none` when it simply requests documentation; a `technical_rationale` unit can `challenge` a proposal.

### 3.5 `proposition_text` and `stance_target`

- `proposition_text`: concise, neutral paraphrase of what the unit says.
- `stance_target`: the specific object toward which the speaker's stance is directed. This may be a proposed normative change, an implementation practice, a semantic interpretation, or a procedural decision.

Do not make the proposition stronger than the source. Keep a participant's allegation distinct from an independently verified fact.

### 3.6 Normative actor, action, object, and modality

- `normative_actor`: actor explicitly addressed (e.g. client, sender, implementation, recipient).
- `normative_action`: action explicitly proposed, required, permitted, discouraged, or prohibited.
- `normative_object`: object of that action.
- `modal_surface_form`: exact modal-like wording in the source (e.g. `SHOULD not`, `should`, `SHOULD NOT`).
- `modal_term`: canonical uppercase normative term only when the exact canonical form appears: `MUST`, `MUST NOT`, `SHOULD`, `SHOULD NOT`, or `MAY`. Use `NONE` when no canonical normative term appears. Use `UNCLEAR` when a modal-like expression is present but its status or form is ambiguous.
- `modal_interpretation`: one of `canonical_normative_keyword`, `noncanonical_or_mixed_case`, `ordinary_language`, `none`, `unclear`.

Do not silently normalize a noncanonical phrase. For example, `SHOULD not` should retain `modal_surface_form=SHOULD not`, `modal_term=UNCLEAR`, and `modal_interpretation=noncanonical_or_mixed_case`. A casual lowercase “should” normally has `modal_term=NONE` and `modal_interpretation=ordinary_language` unless context supports a different reading.

Do not populate normative actor/action/object when the unit merely provides background, evidence, or a non-normative technical argument.

### 3.7 `rationale_types`

Use one or more semicolon-separated values:

- `interoperability`
- `security`
- `semantics`
- `implementation_experience`
- `use_case`
- `consistency`
- `editorial_clarity`
- `process`
- `cacheability_performance`
- `other`

Do not infer a rationale that is not expressed or clearly entailed by the span. Multiple rationales are allowed when independently supported.

### 3.8 Document links and confidence

- `linked_commit_sha`: enter only when directly referenced or independently verified through PR/commit evidence. Do not infer a link from temporal proximity.
- `linked_document_change`: `introduced`, `removed`, `modified`, `no_change`, `unclear`, `not_applicable`. Use only when the relationship is evidenced; otherwise leave blank.
- `confidence`: `high`, `medium`, `low`. This is confidence in the annotation, not confidence that the participant's technical claim is true.
- `annotator_notes`: record ambiguity, segmentation decisions, attribution, or alternative readings.
- `adjudication_status`: blank during independent first-pass annotation; later use `unreviewed`, `agreed`, `adjudicated`, or `excluded`.

## 4. General rules and safeguards

1. Annotate what the source says, not what the participant must have meant.
2. Do not treat a GitHub issue being closed or a PR being merged as proof of consensus.
3. A participant-reported “room sense” is a reported meeting outcome unless corroborated by authoritative minutes or another source.
4. Evidence that an implementation or use case exists is not evidence that it is interoperable, standards-conforming, or endorsed.
5. A claim about possible request-smuggling risk is an attributed technical claim unless independently evaluated; do not code it as a verified incident merely because it appears in a discussion.
6. A proposal to clarify existing semantics is not automatically a new normative requirement.
7. Preserve the distinction between changing the target resource and providing additional information about deletion of the identified resource.
8. Record attributed positions separately from the source author's own view.
9. Preserve exact wording and modality in `source_span_text` and `modal_surface_form`; paraphrase only in `proposition_text`.
10. Leave unsupported fields blank. Use `UNCLEAR` only when the field applies but the source is ambiguous.
11. Keep raw source records and original annotator submissions immutable. Store adjudicated labels as a separate derived dataset.
12. A disagreement is not automatically an error. Record the competing interpretations and the rule used to adjudicate.

## 5. Independent annotation and reliability protocol

The first 12-record exercise was a **collaborative human–LLM calibration**: the primary researcher and an LLM discussed candidate interpretations, and a second human later submitted an independent annotation. This is useful for codebook development and for comparing an AI-assisted annotation workflow with an independent reader, but it is not a clean two-human independent reliability sample.

For a conventional two-human agreement exercise:

1. Freeze this codebook before the fresh exercise.
2. Select a fresh sample from records not discussed during the collaborative calibration.
3. Two human annotators independently identify atomic units and assign labels. Neither sees the other's annotations or receives AI-generated labels/suggestions for those records before submission.
4. Preserve both raw submissions unchanged.
5. First compare unit identification/segmentation. Document how units are aligned or unmatched.
6. Calculate categorical agreement only on clearly matched units. Report raw agreement alongside Cohen's kappa for suitable single-label nominal fields. For rare or highly imbalanced categories, interpret kappa cautiously and report category prevalence and confusion tables.
7. For multi-label rationales, calculate per-category binary agreement or another explicitly justified multi-label measure; do not apply one ordinary nominal kappa to a semicolon-separated set.
8. Treat proposition paraphrase and rationale quality as qualitative adjudication tasks unless a separately defined similarity/semantic coding scheme is used.
9. Adjudicate disagreements only after independent submissions are frozen. Record the resolution and reason in a separate adjudication log.

The 12 calibration records are purposive and small. Agreement on them is exploratory and should not be presented as a precise reliability estimate for the full corpus.

## 6. Version 2.2 amendments

This version incorporates issues observed in the independent second-annotator submission:

- Adds `stance_target` so stance is anchored to the proposal, practice, or process decision being evaluated.
- Clarifies that `discourse_function`, `stance`, and `proposition_relation` are separate dimensions.
- Expands segmentation guidance for evidence-plus-proposal comments, multi-part arguments, reported positions, and PR-scope objections.
- Clarifies attribution: when a comment reports another participant's position, `attributed_to` identifies whose position is coded.
- Adds `modal_surface_form` and `modal_interpretation` to preserve exact modal-like wording without silently canonicalizing mixed-case or casual language.
- Adds explicit safeguards distinguishing real-world use from interoperability/endorsement, and participant claims from verified technical facts.
- Clarifies that the existing calibration labels are collaborative human–LLM labels and are not an independent human–human reliability sample.
