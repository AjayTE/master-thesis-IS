# NormTrace M4 — contextual normative-change classification

## Task

Given a focal requirement in a before version and a focal requirement in an after version, classify how its normative meaning evolved. The input also contains surrounding specification text and selected discussion evidence summaries.

The target is the focal requirement pair, not every sentence in the surrounding section.

## Required distinctions

- Documentary wording changes versus normative requirement changes.
- Persistence/continuation versus substantive refinement or replacement.
- Condition added, removed or refined versus semantic narrowing or broadening.
- Change in force, actor, action, object, scope, polarity or exception.
- Informative-only additions that do not alter a normative requirement.
- Possible split/merge only when the text gives evidence for multiple successor or predecessor requirements.
- Insufficient evidence versus a genuine absence of a condition or exception.

## Decision procedure

1. Read the focal before and after text exactly as supplied.
2. Compare the operative actor, deontic force, action, object, scope, condition, polarity and exception.
3. Use surrounding specification text to resolve inherited force, list structure, exceptions and contextual qualifiers.
4. Use discussion snippets to understand the debated issue or intended rationale. Do not treat an issue closure, merge or approval event as proof of consensus.
5. Explain the semantic reason for the classification. Do not call a change narrowing or broadening merely because the condition strings differ.
6. If the context does not justify a directional conclusion, return uncertain.
7. Cite the supplied source references only. Use BEFORE_TEXT and AFTER_TEXT for the focal text and D1, D2, etc. for discussion items.
8. Return exactly one JSON object matching the schema in the request.

The confidence field is a subjective estimate of this classification, not a calibrated probability.
