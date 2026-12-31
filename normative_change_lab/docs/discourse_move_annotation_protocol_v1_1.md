# Discourse-move annotation protocol — HTTP-007 v1.1

## Version status

This is a post-pilot clarification informed by the first pair of 41 HTTP-007 annotations. It does not replace or retroactively alter either v1 submission. First-pass agreement remains calculated on the original v1 values. Any fresh independent annotation round should use v1.1 and be stored separately.

## Unit and purpose

Annotate what one source-authored message or review text does in the evolution of the requirement about when a cache must understand a response status code before storing the response. Use the supplied utterance and context. Do not decide whether the resulting technical policy is desirable.

The 41-unit HTTP-007 batch is a census of captured text-bearing records for one selected case, not a random sample of HTTP working-group discussion and not evidence of population prevalence.

## General decision order

1. Identify the main speech act performed by the utterance itself.
2. Add a secondary move only when a distinct second speech act is clearly present.
3. Evaluate stance only toward the focal technical change, not the speaker's tone or view of editing.
4. Describe relation to the evolving change separately from relation to a prior message.
5. Assign a decision signal only for an explicit acceptance, rejection, or deferral of an identifiable proposal/revision.
6. Copy a target normative span only when the utterance contains an explicit rule or a clearly identified normative formulation being discussed.

## 1. Primary and secondary move

Choose one primary label:

- problem_statement: identifies a problem, ambiguity, inconsistency, or question needing resolution.
- proposal: advances a substantive technical rule, condition, scope change, or alternative formulation whose effect could alter normative meaning.
- rationale: gives reasons, evidence, compatibility/deployment considerations, or consequences.
- question: asks for explanation or clarification without advancing a clear proposal or objection.
- objection: challenges a proposal, interpretation, consequence, or current wording.
- clarification: explains intended meaning or corrects a misunderstanding/factual reading.
- response: answers/reacts to an earlier contribution when no more specific label captures the main function.
- editorial_suggestion: proposes wording, naming, formatting, list structure, or readability changes that do not materially change technical semantics.
- acceptance: explicitly accepts an identifiable proposal or revision.
- rejection_or_withdrawal: explicitly rejects or withdraws an identifiable proposal/revision.
- procedural_update: reports workflow progress, review status, meeting outcome, merge timing, or implementation of a requested edit.
- meta_discussion: discusses specification process or how normative changes should be handled/documented, rather than the technical rule.
- other: none fits.

**Proposal vs editorial suggestion:** use proposal when the proposed wording changes, extends, or constrains what an implementation must do. Use editorial_suggestion for presentation, organization, naming, punctuation, or readability when technical semantics do not materially change. Where the effect is unclear, explain the uncertainty in the rationale.

**Acceptance/rejection vs objection:** use acceptance or rejection_or_withdrawal as the primary move only when the main speech act explicitly accepts/rejects a proposal. An objection is not automatically a decision to reject.

Use the secondary field only for a clearly distinct second speech act. Leave it blank otherwise.

## 2. Normative stance toward the focal technical change

- supports: endorses the substantive technical rule or central effect.
- opposes: argues against the substantive technical rule.
- qualifies_or_modifies: supports part but explicitly adds a limit, condition, or substantive alternative.
- mixed: materially supports and opposes aspects of the technical rule.
- neutral_or_descriptive: asks a substantive question or reports facts without endorsement/opposition.
- not_applicable: exclusively editorial, procedural, or meta-discursive contribution with no stance on the technical rule.
- unclear: source/context is insufficient.

Do not treat criticism of punctuation, list structure, headings, names, or readability as opposition to the technical rule. Use not_applicable for purely editorial comments.

## 3. Relation to the evolving change

Choose one:

- introduces: introduces a new candidate rule or substantive alternative.
- supports: endorses the focal change without materially extending it.
- contests: challenges its substance or applicability.
- narrows: explicitly limits its scope or conditions.
- broadens: explicitly extends its scope or application.
- explains: explains meaning, motivation, rationale, or implications.
- revises_wording: proposes/reports textual or structural revision when the relation is wording-focused.
- records_status: reports discussion/workflow state without advancing technical content.
- unrelated: identifies a different issue outside the focal change.
- unclear: relation cannot be determined.

This field is not a reply label. The value "clarifies" is not valid here. If an utterance clarifies a previous speaker's meaning, use reply_relation=clarifies; choose explains, revises_wording, or another permitted relation-to-change value according to its effect on the focal change.

## 4. Decision signal

- accept: explicit acceptance of an identifiable proposal/revision. A concise “yes” or “sure” counts when context makes its referent unambiguous. For partial acceptance (“sure, but…”), record the qualification in move/stance/rationale.
- reject: explicit rejection/withdrawal of an identifiable proposal/revision (e.g. “revert that” directed at a specific change).
- defer_or_open: explicit statement that no conclusion has been reached, a decision is deferred, or more deliberation is required before deciding.
- no_signal: questions, ordinary disagreement, criticism, review requests, status reports, wish to merge, or positive/negative tone without explicit acceptance/rejection/deferral.
- unclear: signal appears to exist but referent/meaning cannot be resolved.

Do not infer consensus, acceptance, or rejection from PR merge, issue closure, GitHub review status, chronology, or tone.

## 5. Relation to a prior contribution

Use responds_to, supports, contests, clarifies, implements, changes_subject, no_clear_relation, or unclear.

Prefer a specific relation when the utterance clearly performs that action toward an identifiable prior contribution. Use responds_to when it is a direct response but the more specific function is unclear. Use no_clear_relation unless context establishes a direct parent or explicit referent. Chronological proximity alone is not enough.

## 6. Target normative span

Copy the smallest exact quotation from the utterance that expresses an explicit normative rule or a clearly identified normative formulation being discussed. Preserve capitalization, punctuation, and the exact source representation of markup/entities. Never reconstruct or normalize the quote.

- Include the speaker's own proposed/asserted rule when explicit.
- An external normative quotation may be included only when the speaker makes it the explicit object of discussion; the rationale must identify it as quoted/external, not authored or endorsed by the speaker.
- If multiple distinct candidate requirements occur in one contiguous phrase, include all relevant clauses.
- A question about exact normative wording (e.g. whether a keyword should be “MUST NOT”) may receive the smallest exact keyword phrase.
- Do not use an illustrative configuration/example as a normative span merely because it contains directive-like syntax.
- Leave blank for pure rationale, factual cross-reference, editorial naming/formatting/readability, meta-discussion, or procedural update when no normative rule is actually quoted or proposed.
- Do not copy contextual text not present in the utterance.
- Preserve literal XML/HTML entity encoding such as &lt;xref...&gt;; do not decode it.

## 7. Confidence and rationale

Use high, medium, or low. Use high only when primary move, stance, and relation are directly supported. Use medium for mixed speech acts or contextual interpretation; low when context is inadequate or multiple interpretations remain plausible. Avoid defaulting to high. Give one short text-grounded rationale; for concise replies, identify the contextual referent.

## Annotation integrity and limitations

Keep first-pass files unchanged. Store adjudication separately with both original values and rationale. Adjudication is not independent annotation and must not be used to calculate inter-annotator agreement. Any research-assistant/LLM-generated adjudication must be labelled a candidate pending researcher approval, not gold.

The repository's separate source map retains provenance. Speaker codes are pseudonyms, not a guarantee of anonymity. HTTP-007 is one selected, richly discussed positive case; its 41 units are not representative of the whole standards process.
