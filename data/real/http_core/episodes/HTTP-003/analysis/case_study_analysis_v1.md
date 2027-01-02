# HTTP-003 — Non-monotonic revision of MAY to prose in cache-validation failure handling

**Analysis ID:** `HTTP-003-VERSION-LINEAGE-RECONSTRUCTION-V1`  
**Status:** exact document lineage verified from the pre-change parent through the PR merge result and checked against RFC 9111 §4.3.3. Normative equivalence of lower-case `can` to BCP 14 `MAY` remains an interpretive question.  
**Case function:** contrast case for non-monotonic commit history; not a second discourse-rich annotation batch.

## 1. Why this case matters

HTTP-003 provides a deliberately different test from HTTP-007. It contains a compact textual change but a complicated branch history. The initial patch changes the modal surface from RFCXML `&MAY;` to lower-case `can` and adds retrying the validation request as another option. During later branch integration, an upstream merge reintroduces `&MAY;`; a review-revision commit changes it back to `can`. The final PR merge and published RFC retain `can` plus the retry option.

The sequence shows why a framework cannot equate one commit diff, a PR aggregate diff or a merge event with the full evolution of a normative proposition. It must preserve branch ancestry and inspect the resulting document at merge points.

## 2. Source coverage: an important limitation

The normalized source snapshot contains 19 records: one issue, five timeline events, six PR commits, one PR record, four review submissions and two inline review comments. However, the text-bearing discussion is very small: the issue description, the short PR description (“Fixes #462”), and two inline review comments. The two inline comments contain the same one-line suggested wording. The four review submissions have empty bodies.

There are two `APPROVED` review submissions and two `COMMENTED` submissions. One of the two identical inline suggestion threads is marked resolved and the other unresolved in the captured review-thread state. This is process metadata, not a substantive consensus transcript. Accordingly, HTTP-003 is suitable for testing version-history reconstruction, but not for estimating discourse-classification reliability or claiming that the discussion contains a rich sequence of arguments.

## 3. Exact version lineage

Nine immutable XML versions were retrieved for the focal `validation.response` list item. Full raw excerpts, commit-pinned blob URLs, blob SHAs, line locators and parent commit IDs are preserved in `versioned_requirement_contexts_v1_1.jsonl`.

| Order | Revision | Date (UTC) | Focal wording |
|---:|---|---|---|
| 0 | Parent of first patch: `1e1fd0f` | 8 Oct 2020 | `&MAY;`; no retry option in the list item |
| 1 | Initial patch: `8bc0ea53` | 9 Oct 2020 | `can`; adds retry option |
| 2 | Change-note commit: `2320687d` | 9 Oct 2020 | Same requirement text; adds change-log entry |
| 3 | Upstream sync: `d4ed2b60` | 23 Oct 2020 | `can`; retry retained |
| 4 | Upstream sync: `49dedf26` | 27 Oct 2020 | `can`; retry retained |
| 5 | PR base: `91d81ffb` | 29 Oct 2020 | `&MAY;`; constraints qualification present; no retry |
| 6 | Two-parent merge: `c3fbc4e2` | 29 Oct 2020 | `&MAY;`; retry retained; constraints qualification present |
| 7 | Review revision: `5c377a6f` | 12 Nov 2020 | `can`; retry and constraints retained |
| 8 | PR merge result: `417261ca` | 12 Nov 2020 | Same as review revision |

The key ancestry is:

- `8bc0ea53` is based on `1e1fd0f` and introduces the `can` wording plus retry.
- `2320687d` is a change-note commit; its focal requirement text is unchanged.
- `d4ed2b60` and `49dedf26` are upstream synchronization merges; the focal item remains `can` in both resulting blobs.
- The PR base on 29 October (`91d81ffb`) still has `&MAY;` and has a stored-response constraints qualification.
- The two-parent merge `c3fbc4e2` takes the PR branch's earlier work together with the upstream base. Its resulting focal clause again uses `&MAY;`, while retaining retry and the constraints qualification.
- The final review-revision commit `5c377a6f` changes the clause back to lower-case `can`, preserving retry and the constraints qualification.
- The PR merge result `417261ca` contains that final wording.

This is a non-monotonic **branch-history trajectory** in the modal surface: `MAY → can → MAY → can`. It should not be misread as four separate policy decisions. The reintroduction at `c3fbc4e2` follows a merge with the upstream PR-base branch; it is a document-integration event. The final change is a code-review revision. The source history establishes what text is present at each snapshot; the short review record does not establish a detailed rationale for every transition.

## 4. What changed in the requirement

The issue opened on 8 October 2020 quotes the then-current rule:

- if a cache receives a 5xx response while attempting validation, it can forward that response or act as if the server failed to respond;
- in the latter case, the cache `MAY` send a previously stored response.

The issue author explicitly proposes that the uppercase `MAY` be written in prose and that retrying the request be listed as another option. The first patch implements both: `&MAY;` becomes `can`, and `or retry the validation request` is added.

The final PR base and later merge also include the qualification that a previously stored response is sent “subject to its constraints on doing so”. The final PR merge and RFC 9111 §4.3.3 preserve the `can` wording, this qualification and the retry alternative.

There are therefore two analytically distinct dimensions:

1. **Modal surface form:** BCP 14 `MAY` is replaced by ordinary-language `can`.
2. **Action-option set:** retrying the validation request is explicitly added as an alternative.

The issue statement supports the interpretation that the author intended the MAY-to-prose change as a wording change, but the captured discussion does not include substantive deliberation about whether `can` preserves precisely the same deontic force. Lower-case `can` can express ability or possibility in ordinary language. A computational reconstruction should therefore record the surface change and the author's stated intention separately from a researcher-adjudicated conclusion about semantic equivalence.

## 5. Formal representation

Let (F) be receipt of a 5xx response during validation; (T) the cache's choice to act as if the server failed to respond; (S) sending a previously stored response; and (R) retrying the validation request.

The original list item states a permission involving (S) under (F land T). The revised wording makes the alternative set explicit:

[
F land T Rightarrow operatorname{Option}(S) lor operatorname{Option}(R)
]

This shorthand represents the described option structure, not a complete formal semantics of the HTTP cache specification. In particular, it does not settle whether ordinary-language `can` is exactly equivalent to BCP 14 `MAY`. The final stored-response option remains subject to the constraints cited in the clause.

## 6. Published-standard check

RFC 9111 §4.3.3 (June 2022) states that when a cache receives a 5xx response while validating, it can forward the response or act as if the server failed to respond; in the latter case, it can send a previously stored response subject to constraints, or retry the validation request ([RFC 9111 §4.3.3](https://www.rfc-editor.org/rfc/rfc9111.html#section-4.3.3)). The published wording therefore matches the final PR merge result on the focal wording.

## 7. What the framework can and cannot reconstruct here

**Supported by evidence:**

- the original list item and the initial change;
- the explicit addition of retry as an option;
- the exact reappearance of `&MAY;` in the upstream merge result;
- the final review-revision commit restoring `can`;
- the final PR merge result and the published RFC wording.

**Not supported by the captured discussion:**

- a detailed account of why the final reviewer requested the exact modal wording;
- a group-level debate or explicit consensus process on modal semantics;
- a definitive claim that `can` and `MAY` are semantically identical in this context.

The case therefore supports a strong version-history reconstruction and a qualified normative interpretation, not a strong discourse reconstruction. That distinction is itself a useful test of the framework's evidence-calibration behaviour.

## 8. Implications for the wider study

HTTP-007 tests a dense discussion with 41 adjudicated text-bearing units and a comparatively straightforward base/head/merge textual narrowing. HTTP-003 tests the opposite configuration: sparse deliberative text but a non-monotonic Git history and an ambiguous modal-surface change. The two cases demonstrate why source coverage, discourse coverage and version-history coverage must be measured separately.

A more solid study still needs additional case types: at least one proposal/final-rule disagreement such as HTTP-006; one semantic-scope change where the modal token remains stable such as HTTP-004; and at least one negative or inconclusive case where there is discussion but no verified normative change. The initial nine-episode corpus should be screened systematically before selecting further deep dives, rather than adding only clear positive examples.

## Sources

- [Issue #462](https://github.com/httpwg/http-core/issues/462)
- [PR #468](https://github.com/httpwg/http-core/pull/468)
- [Initial change commit](https://github.com/httpwg/http-core/commit/8bc0ea53faf2cafc076315bd56541781743781e2)
- [Upstream merge restoring MAY](https://github.com/httpwg/http-core/commit/c3fbc4e25bd8d6e144aeeeb0b4bab714eb6b80b4)
- [Review revision restoring prose can](https://github.com/httpwg/http-core/commit/5c377a6f720fef7e485ae59282399e0770d119ea)
- [PR merge result](https://github.com/httpwg/http-core/commit/417261caf72d519a0ad619477d505acc6338899e)
- [RFC 9111 §4.3.3](https://www.rfc-editor.org/rfc/rfc9111.html#section-4.3.3)
