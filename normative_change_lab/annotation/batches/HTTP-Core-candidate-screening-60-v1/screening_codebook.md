# Candidate screening codebook v1.0

## Unit

One candidate pull-request integration identified by a stable candidate_id. The candidate is a starting point for investigating a possible standards-development episode; it is not assumed to be an independent episode.

## Screening decision

Choose exactly one:

- ADVANCE_SUBSTANTIVE_NORMATIVE_CANDIDATE — evidence suggests a requirement/prohibition/recommendation/permission or its applicability may have changed.
- ADVANCE_SEMANTIC_OR_SCOPE_CANDIDATE — possible normative meaning change through actor, action, object, scope, condition, polarity, exception, sequencing or semantics, even without a modal-word change.
- ADVANCE_CONTROL_OR_CLARIFICATION — useful clarification, editorial/no-change control, boundary or contrast case for evaluation.
- NEEDS_PRIMARY_SOURCE_REVIEW — plausible candidate but issue/PR link, discussion, document versions or lineage is not yet adequately verified.
- EXCLUDE_OUT_OF_SCOPE — insufficient relevance to normative requirements or standards-development discourse, with rationale.

## Candidate class

Choose one primary class:

- MODAL_FORCE_CHANGE
- ACTOR_OR_SCOPE_CHANGE
- ACTION_OR_OBJECT_CHANGE
- CONDITION_OR_EXCEPTION_CHANGE
- SEMANTIC_INTERPRETATION_CHANGE
- CLARIFICATION_OR_RELOCATION
- EDITORIAL_OR_NO_NORMATIVE_CHANGE
- CONTROL_OR_BOUNDARY_CASE
- UNRESOLVED

## Evidence and linkage fields

- issue_link_verified: YES / NO / UNCLEAR.
- discussion_evidence_recoverable: YES / NO / PARTIAL / NOT_CHECKED.
- before_after_text_recoverable: YES / NO / PARTIAL / NOT_CHECKED.
- intermediate_lineage_recoverable: YES / NO / PARTIAL / NOT_CHECKED.
- evidence_quality: HIGH / MEDIUM / LOW / NOT_ASSESSED.
- confidence: HIGH / MEDIUM / LOW.

## General decision rules

1. A BCP 14 keyword change is a candidate signal, not proof of semantic change.
2. A semantic change can occur without changing a modal keyword.
3. A change to actor, action, object, scope, condition, polarity, exception or sequencing may be substantively important.
4. A PR merge is not a consensus label.
5. Issue references extracted from commit messages are not verified relationships.
6. Distinguish an individual proposal, support, objection, decision report and documented meeting decision.
7. Keep unresolved cases when evidence is incomplete; do not force a binary include/exclude.
8. Do not infer that a participant's technical claim is empirically true merely because it appears in the discussion.
9. Record whether the candidate is related to an already included episode; multiple PRs may belong to one larger episode.
10. Document why a case is useful as a positive candidate, negative control, semantic/non-keyword case, clarification or boundary case.
