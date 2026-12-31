# HTTP-006 — If-Unmodified-Since with no known modification date

**Status:** source-verified positive normative applicability/scope change candidate. The issue discussion, PR review, 11 immutable RFCXML contexts from the pre-change parent through the PR merge, and RFC 9110 §13.1.4 have been checked. The PR's conditional wording and the final RFC's explicit MUST-ignore sentence are substantively aligned but not verbatim identical.

Issue #326 (opened 7 March 2020) asks what an origin server should do when it receives `If-Unmodified-Since` but the resource has no known modification date. The issue author proposes returning 412 Precondition Failed to protect against lost updates. On 20 March, a response proposes ignoring the field when the resource has no concept of modification time and separately suggests limiting evaluation to unsafe methods.

The first PR patch introduces the unsafe-method limitation. A reviewer challenges it; the proposer initially defends it, then explicitly backs it out on 27 April after spot-checking deployed server behaviour. The discussion then focuses on how the requirement should apply when a modification date does not exist. An intermediate commit adds a separate no-date paragraph but mistakenly names `If-Modified-Since` inside the `If-Unmodified-Since` section. That literal source error is preserved in the versioned source contexts. A later reviewer suggests treating the condition as false when no modification date exists. The author then removes the separate paragraph, stating that the result is already implied by the conditional clause.

The final PR branch and merge result state the MUST-NOT consequence only when the selected representation has a last modification date. RFC 9110 §13.1.4 later expresses the no-date outcome explicitly: a recipient MUST ignore If-Unmodified-Since when the resource does not have a modification date available. The final RFC wording is not verbatim identical to the PR merge clause, but it makes the same no-date applicability outcome explicit.

Reviewers also debate whether the result is a normative change and whether it belongs in the Changes from RFC 723x section. The final PR merge includes a change note describing the clarification.

The exact document lineage is preserved in `versioned_requirement_contexts_v1_1.jsonl`; a detailed reconstruction is in `analysis/case_study_analysis_v1.md`. A 16-unit first-pass discourse annotation batch has been prepared, but both annotator packets are currently blank. No agreement or adjudication metrics are claimed for HTTP-006 yet.

## Sources

- Issue #326: https://github.com/httpwg/http-core/issues/326
- PR #348: https://github.com/httpwg/http-core/pull/348
- Initial PR patch: https://github.com/httpwg/http-core/commit/c3859ef880aeecee4956e4ff3f6bd79183cc647a
- Unsafe-method backout: https://github.com/httpwg/http-core/commit/2bf4caa79cb8a58e9826525b618a9a604919e20a
- No-date paragraph: https://github.com/httpwg/http-core/commit/285b227304a069d5efd3bf2ef1b41d2dfe9d3768
- Removal of separate no-date paragraph: https://github.com/httpwg/http-core/commit/b6088a8b3be54133d6055bf339e99db8be07564b
- PR merge: https://github.com/httpwg/http-core/commit/0e6043c714529a6407da3bbe547f5b262054295a
- RFC 9110 §13.1.4: https://www.rfc-editor.org/rfc/rfc9110.html#section-13.1.4
