# HTTP-006 — If-Unmodified-Since when no modification date is available

**Analysis ID:** `HTTP-006-VERSION-AND-DISCUSSION-RECONSTRUCTION-V1`  
**Status:** exact PR base/branch/merge text lineage verified across 11 immutable source contexts and checked against RFC 9110 §13.1.4. Sixteen non-empty discussion contributions are prepared as a first-pass annotation batch; no labels or agreement statistics are claimed yet.  
**Case function:** discourse-rich contrast to HTTP-007, with an issue-author proposal that differs from the final rule and an attempted intermediate method-scope revision that is later withdrawn.

## 1. Research question and case

Issue #326 asks what an origin server should do when it receives `If-Unmodified-Since` but the target resource has no known modification date. The issue author proposes returning 412 Precondition Failed as a conservative response to protect against lost updates. The eventual rule is different: RFC 9110 §13.1.4 says that a recipient **MUST ignore** If-Unmodified-Since if the resource does not have a modification date available ([RFC 9110 §13.1.4](https://www.rfc-editor.org/rfc/rfc9110.html#section-13.1.4)).

This case is useful because the issue and PR discussion includes a real sequence of counterproposals and revisions: an attempted unsafe-method limitation, a reviewer challenge, the author's explicit withdrawal of that limitation, a separate no-date sentence (containing a field-name typo), its removal as already implied by the conditional formulation, and a debate about whether the result counts as a normative change worth recording.

## 2. Source coverage

The normalized source snapshot contains 48 records: one issue, eight timeline events, two issue comments, one pull request, 15 commits, seven inline review comments, 11 review submissions and three PR comments. Sixteen non-empty, distinct text-bearing contributions are selected for annotation:

| Source type | Units |
|---|---:|
| Issue opening | 1 |
| Issue comments | 2 |
| PR description | 1 |
| Inline PR review comments | 7 |
| PR review bodies | 2 |
| PR comments | 3 |
| **Total** | **16** |

Timeline events and empty review submissions are excluded. The annotation packet and separate source map are stored in `discourse_annotation_units_v1.jsonl`, `discourse_annotation_source_map_v1.jsonl` and `annotation_batches/HTTP-006-discourse-v1/`. The two annotator CSVs are prepared but blank. This is a first-pass annotation input, not a completed or adjudicated dataset.

## 3. Reconstructed deliberative pathway

### Phase 1 — The issue author's proposed default and an initial alternative (7–22 March 2020)

The issue author says that, without a Last-Modified header, the resource should be treated as always fresh and the server should return 412 when the modification date cannot be determined. On 20 March, the response proposes that a server can ignore If-Unmodified-Since when the resource has no concept of modification time. The same response also suggests limiting evaluation of the field to unsafe methods.

These are two distinct proposals: how to treat an unavailable modification date, and which request methods should trigger evaluation of the field. They should not be collapsed into one semantic change.

### Phase 2 — The first PR patch narrows method scope (22–23 March)

The first PR commit changes the evaluation requirement from all methods to unsafe methods. A reviewer asks whether this limitation is intended. The proposer answers that requiring servers to support If-Unmodified-Since for all resources and all methods is not viable and offers to take the concern to the mailing list.

The captured PR record does not establish that a corresponding mailing-list discussion occurred. The reviewer later challenges the normative significance and rationale of the change. The unsafe-method restriction is therefore a temporary proposal, not part of the final result.

### Phase 3 — The unsafe-method restriction is withdrawn; the no-date rule is made explicit (27–28 April)

On 27 April, the proposer writes: “Looking at this again, I don't think this change is supportable; it works that way in a couple of major servers that I spot checked. So, change backed out.” The same day, a separate commit explicitly adds a paragraph for resources without a last modification date. The paragraph says that the **If-Modified-Since** header field MUST be ignored, even though it appears inside the If-Unmodified-Since section. This source-level field-name mismatch is preserved in the immutable XML snapshot and should not be silently corrected when analysing the historical draft.

On 28 April, a reviewer suggests making the condition false if there is no selected representation or if the selected representation has no modification date. The proposer revises the wording so that the MUST-NOT consequence is explicitly conditional on the selected representation having a last modification date.

### Phase 4 — The separate no-date sentence is removed as redundant; normative-change labelling is debated (28 April–7 May)

A change-note commit removes the unsafe-method limitation from the description and states that the change concerns resources without a concept of modification time.

On 5 May, the proposer deletes the separate no-date paragraph, explaining that the outcome is already implied by the conditional clause. The commit changes “has a last modification date available” to “has a last modification date”. In other words, the MUST-NOT prohibition applies when such a date exists; the separately worded no-date instruction is removed from the draft.

Reviewers explicitly ask whether this is a new normative requirement and whether it should be listed in the Changes from RFC 723x sections. The proposer questions whether such a small clarification belongs there, while a reviewer argues that the Changes section is where implementers look for changes they may need to make. The final PR merge includes a change note that says If-Unmodified-Since does not apply to a resource without a concept of modification time.

### Phase 5 — PR merge and published-standard formulation (18–19 May 2020; June 2022)

The final PR branch head and merge result retain the conditional rule: if the selected representation has a last modification date, the origin server MUST NOT perform the requested method when that date is more recent than the If-Unmodified-Since value, subject to the existing 412/qualifying-2xx logic.

The published RFC 9110 §13.1.4 expresses the no-date outcome explicitly: a recipient MUST ignore If-Unmodified-Since if the resource does not have a modification date available. The final standard therefore states the consequence directly, whereas the PR merge draft expresses the core logic through a condition whose scope is limited to representations with a modification date. These formulations are substantively aligned, but they are not verbatim identical. The direct textual lineage ends at the PR merge; RFC 9110 is recorded as a later published-standard confirmation and formulation.

## 4. Exact version lineage

Eleven immutable `draft-ietf-httpbis-semantics-latest.xml` section snapshots are preserved in `versioned_requirement_contexts_v1_1.jsonl`, with commit-pinned blob URLs, blob SHAs, line locators, parent IDs and source evidence links.

| Order | Revision | Date (UTC) | Relevant development |
|---:|---|---|---|
| 0 | Parent `0555a98b` | 22 Mar 2020 | Original general evaluation and MUST-NOT consequence |
| 1 | `c3859ef8` | 22 Mar | First patch limits evaluation to unsafe methods; conditional date-available clause |
| 2 | `2bf4caa7` | 27 Apr | Unsafe-method limitation backed out |
| 3 | `285b2273` | 27 Apr | Separate no-date paragraph added, but cites If-Modified-Since by mistake |
| 4 | `86d03ca6` | 27 Apr | Integration merge preserves that paragraph |
| 5 | `2c61c08e` | 28 Apr | Wording clarifies the selected representation's date |
| 6 | `7c6e10bf` | 28 Apr | Change note removes unsafe-method language |
| 7 | `b6088a8b` | 5 May | Separate no-date paragraph removed; conditional gate retained |
| 8 | PR base `c83b5417` | 18 May | Original general formulation on base |
| 9 | Branch head `13968d04` | 18 May | Conditional formulation on PR branch |
| 10 | PR merge `0e6043c7` | 19 May | Merge preserves the conditional formulation and change note |

The branch ancestry matters. The pre-change parent (`0555a98b`) and later PR base (`c83b5417`) are different Git revisions, although both retain the general pre-change formulation at this section. The initial unsafe-method limitation is not the final result. The separate no-date paragraph was added and then removed. The final PR branch should therefore not be reconstructed by simply applying the first commit's aggregate diff to the initial text.

## 5. Formal representation of the final applicability rule

Let:

- (D) mean that the selected representation has a last modification date available;
- (T) be the timestamp supplied in If-Unmodified-Since;
- (L) be the selected representation's last modification date.

The final PR draft's core condition can be represented as:

[
D Rightarrow (L > T Rightarrow 	ext{MUST NOT perform the requested method})
]

The published RFC makes the no-date branch explicit:

[

eg D Rightarrow 	ext{MUST ignore If-Unmodified-Since}
]

This is an applicability/scope change, not a modal-token substitution. The existing MUST language for evaluating and enforcing the precondition remains, but the condition is applied only when its required modification-date input exists. The issue author's proposed default of 412 for an unknown modification date is not the final rule.

## 6. What this case demonstrates for the research question

HTTP-006 tests several capabilities that HTTP-007 does not fully test:

1. **Distinguishing competing proposals.** The issue author's 412 intuition, the responder's ignore proposal, and the temporary unsafe-method restriction are separate positions.
2. **Tracking retraction and revision.** The unsafe-method limitation is proposed, challenged and explicitly backed out.
3. **Connecting discussion to code history.** The no-date sentence is added, corrected in surrounding phrasing, then removed because its meaning is considered implied by the conditional clause.
4. **Recovering meta-normative deliberation.** Participants debate whether the change is normative and whether the Changes section should document it.
5. **Comparing PR text with the published standard.** The PR's conditional clause and the RFC's explicit MUST-ignore sentence are related but not verbatim identical.

The case also surfaces a common extraction risk: a system that relies on keyword counts could see a stable MUST-level clause and miss the change in its applicability. A system that reads only the first patch might wrongly report the unsafe-method restriction as final. A system that reads only the PR merge could miss the later explicit formulation in RFC 9110.

## 7. Limitations

- The prepared 16-unit annotation batch has not yet been completed by two annotators. No HTTP-006 inter-annotator agreement or adjudicated discourse labels are reported.
- The PR reviewer asked that the issue be discussed on the mailing list, but the captured evidence does not establish whether or how that happened.
- The historical intermediate draft contains a literal field-name error (`If-Modified-Since` in the If-Unmodified-Since section). It is preserved as an observed source fact, not treated as the intended requirement.
- The final RFC's explicit MUST-ignore formulation is not textually identical to the final PR merge clause. The published-standard link is therefore reported as a later formulation of the same no-date outcome, not a verbatim PR-to-RFC copy.
- This remains one issue/PR case in one repository. Cross-episode and cross-standards generalisation still require further evaluation.

## Sources

- [Issue #326](https://github.com/httpwg/http-core/issues/326)
- [PR #348](https://github.com/httpwg/http-core/pull/348)
- [Initial PR patch](https://github.com/httpwg/http-core/commit/c3859ef880aeecee4956e4ff3f6bd79183cc647a)
- [Unsafe-method backout](https://github.com/httpwg/http-core/commit/2bf4caa79cb8a58e9826525b618a9a604919e20a)
- [No-date paragraph commit](https://github.com/httpwg/http-core/commit/285b227304a069d5efd3bf2ef1b41d2dfe9d3768)
- [Removal of separate no-date paragraph](https://github.com/httpwg/http-core/commit/b6088a8b3be54133d6055bf339e99db8be07564b)
- [PR merge result](https://github.com/httpwg/http-core/commit/0e6043c714529a6407da3bbe547f5b262054295a)
- [RFC 9110 §13.1.4](https://www.rfc-editor.org/rfc/rfc9110.html#section-13.1.4)
