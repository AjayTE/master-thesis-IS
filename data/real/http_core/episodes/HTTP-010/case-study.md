# HTTP-010 — WWW-Authenticate multiple challenges: informative warning only

**Status:** verified negative control for normative-rule-change detection. Issue #136 leads to PR #438, which adds an informative interoperability warning without changing the `WWW-Authenticate = #challenge` grammar or existing BCP 14 requirements. RFC 9110 §11.6.1 retains the informative warning and the unchanged normative structure.

Issue #136 opens on 21 September 2018 with a report that browsers fail to handle a valid `WWW-Authenticate` field value containing multiple challenges on one field line. Thirty-five comments debate whether the standard should change, whether browser implementations should instead conform to the existing list grammar, and whether changing parsing behaviour could create compatibility or security risks.

In August 2020, the editor lists three possible resolutions: do nothing, add an interoperability warning, or create a formal exception. The discussion moves toward the warning option. PR #438 adds one sentence explaining that some user agents do not recognise multiple challenges on the same field line and that such sending might not be interoperable.

The exact PR base/head/merge XML comparison verifies that the grammar line `WWW-Authenticate = #challenge` is unchanged. The existing server MUST/MAY and proxy MUST NOT requirements are also unchanged. PR #438 therefore creates an informative documentary delta, not a normative rule delta. RFC 9110 §11.6.1 later retains the same warning and grammar.

This episode is a negative control for normative-change classification: a method that treats every text addition or change-log entry as a new normative requirement will produce a false positive. It is not a no-documentary-change case; it is an informative-only change.

See `analysis/case_study_analysis_v1.md` and `versioned_requirement_contexts_v1_1.jsonl` for the discussion reconstruction and exact version contexts. All 37 discussion units now have independent A/B first-pass labels and researcher-led, AI-assisted adjudication. First-pass agreement ranged from 59.5% for secondary move (κ=0.352) to 94.6% for confidence (weighted κ=0.000); exact agreement across all seven dimensions was 9/37 (24.3%). The original A/B labels and first-pass report remain separate from the final adjudicated layer.

## Sources

- Issue #136: https://github.com/httpwg/http-core/issues/136
- PR #438: https://github.com/httpwg/http-core/pull/438
- PR diff: https://github.com/httpwg/http-core/pull/438/files
- RFC 9110 §11.6.1: https://www.rfc-editor.org/rfc/rfc9110.html#section-11.6.1
