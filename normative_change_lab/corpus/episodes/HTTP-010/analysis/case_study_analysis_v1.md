# HTTP-010 — WWW-Authenticate: informative interoperability warning without a normative grammar change

**Analysis ID:** `HTTP-010-INFORMATIVE-ONLY-NEGATIVE-CONTROL-V1`  
**Status:** exact PR base/head/merge section comparison verified; final wording confirmed in RFC 9110 §11.6.1. All 37 text-bearing contributions have completed independent A/B annotation and researcher-led, AI-assisted adjudication. First-pass agreement and final labels are reported separately.  
**Case function:** negative control for normative-rule-change detection; informative documentary change, no direct BCP 14 requirement delta.

## 1. Why this is the negative control the study needs

The original nine candidate episodes were selected because they appeared to contain normative changes. That is a positive-enriched sample and cannot establish how reliably the framework distinguishes normative changes from discussions that result only in explanation, clarification or editorial warning.

Issue #136 and PR #438 provide a useful contrast. The issue has 35 comments across nearly two years and discusses whether browsers' handling of multiple `WWW-Authenticate` challenges should cause a standards change. The eventual PR adds an interoperability warning and a Changes-section entry. Yet the field grammar and the existing BCP 14 server/proxy requirements remain unchanged.

This is not a case where “nothing happened”: the standard gains a meaningful warning about interoperability. It is a **negative case for normative requirement change**, not for all documentary change.

## 2. Discussion and decision pathway

Issue #136 opens on 21 September 2018. It reports that browsers do not handle a valid `WWW-Authenticate` field value containing multiple challenges on one field line, although the same challenges work when sent on separate lines.

The discussion exposes two competing concerns:

- **Preserve the existing protocol grammar.** Participants argue that intermediaries can combine field lines, that the list grammar allows multiple challenges, and that browser parsers should implement the specification rather than forcing the specification to conform to a subset of browser behaviour.
- **Avoid breaking deployed behaviour.** Other participants worry that changing how browsers parse this security-sensitive field could create new bugs, particularly given uncertain behaviour of intermediaries and long-standing implementation quirks.

The thread also clarifies that parsing cannot be reduced to splitting on every comma because quoted authentication parameters can contain commas. A proposed one-challenge-per-field restriction is challenged on the grounds that HTTP intermediaries are allowed to coalesce field instances and that multiple authentication schemes are already used by non-browser clients.

On 7 January 2020, a participant proposes closing the issue with no action. In August 2020, the editor lists three options: do nothing; add a warning that multiple challenges on a single field line may not be interoperable; or create a formal exception like the one for Set-Cookie. A participant prefers doing nothing but is open to the warning. The issue then asks whether anyone objects to the warning. Six days later, PR #438 implements that narrow, informative option.

The sequence matters: the final outcome is neither a grammar change nor a field-specific exception. It is a documented interoperability caveat.

## 3. Exact PR base / head / merge comparison

Three immutable versions of `draft-ietf-httpbis-semantics-latest.xml` are preserved in `versioned_requirement_contexts_v1_1.jsonl`:

| Version | SHA | Focal status |
|---|---|---|
| PR base | `298e0ce67e793dddea0fb4a294a19e7f3660b4b2` | Existing grammar and MUST/MAY statements; no interoperability warning |
| PR head | `4abe5262608b5b1e75cc25af854eec40a72367ac` | Adds one informative paragraph and a Changes entry |
| PR merge | `c9b6682853e04071695e9d9d314520c41e60297e` | Same target file blob as PR head |

The grammar line is identical in base and head:

```text
WWW-Authenticate = #challenge
```

The existing BCP 14 requirements also remain the same:

- A server generating a 401 response **MUST** send a WWW-Authenticate field with at least one challenge.
- A server **MAY** send the field in other responses.
- A proxy forwarding a response **MUST NOT** modify WWW-Authenticate fields.

The PR adds only this explanatory statement to the focal section:

> Some user agents do not recognise this form, however. As a result, sending a WWW-Authenticate field value with more than one member on the same field line might not be interoperable.

The word “might” is not a BCP 14 modal keyword in this context. The sentence reports a possible interoperability limitation; it does not create a new sender, recipient or intermediary MUST/SHOULD/MAY requirement. The PR also adds a corresponding item to the Changes section. That change-log entry is evidence that the document changed, not evidence that a new normative requirement was introduced.

## 4. Published-standard check

RFC 9110 §11.6.1 retains `WWW-Authenticate = #challenge`, the existing server MUST/MAY rules and the proxy MUST NOT rule, while preserving the informative warning about multiple challenges on one field line ([RFC 9110 §11.6.1](https://www.rfc-editor.org/rfc/rfc9110.html#section-11.6.1)). This confirms the PR's informative-only outcome in the published standard.

## 5. Formal decision label

Let `G` be the `WWW-Authenticate = #challenge` grammar, `N` the set of BCP 14 requirements in the focal section, and `I` the informative interoperability explanation.

The version comparison establishes:

```text
G_base = G_head = G_merge
N_base = N_head = N_merge
I_base = absent; I_head = I_merge = present
```

Thus the documentary delta is non-zero, but the focal normative-rule delta is zero. This is the intended negative-control label. It does not imply the warning has no practical significance; it means that the PR does not change the protocol's normative grammar or BCP 14 obligations.

## 6. What the framework should learn from this case

A successful reconstruction should:

1. Recover the issue's implementation-compatibility debate and the explicit alternatives considered.
2. Link the final PR to the “add an interoperability warning” option rather than to the rejected grammar exception.
3. Detect the new informative sentence and change-log entry.
4. Verify that the grammar production and BCP 14 requirements are unchanged across base/head/merge.
5. Predict **no normative requirement change**, while still reporting an informative/documentary change.

A pipeline that treats any added prose, any “might”, or any Changes-section entry as a normative change will fail this case. Conversely, a pipeline that only searches for BCP 14 tokens may miss the meaningful informational outcome. The task therefore requires separate labels for normative-rule change and informative/documentary change.

## 7. Annotation status and limitations

The 37 text-bearing contributions comprise the issue opening, 35 issue comments and the PR description. First-pass raw agreement / Cohen's κ was: primary move 83.8% / 0.811; secondary move 59.5% / 0.352; normative stance 83.8% / 0.780; relation to change 64.9% / 0.584; decision signal 91.9% / 0.787; reply relation 64.9% / 0.334; confidence 94.6% / 0.000 (linear-weighted). Exact all-seven-field agreement was 9/37 (24.3%). Target spans: both blank 28; both filled 6 (3 exact, 3 different); A-only 3; B-only 0. Thirteen first-pass `relation_to_change` cells used `clarifies`, which is outside the v1 enum; the raw labels are preserved and the valid-pair subset is separately reported. All 37 units then received researcher-led, AI-assisted adjudication, which is not an independent third-annotator pass. Two empty PR approval reviews are retained in the normalized source snapshot but excluded from the text-bearing unit set.

The issue comments are a public, single-thread discussion. This negative-control case broadens the sample, but it does not establish generalization beyond IETF HTTP Core.

## Sources

- [Issue #136](https://github.com/httpwg/http-core/issues/136)
- [PR #438](https://github.com/httpwg/http-core/pull/438)
- [PR diff](https://github.com/httpwg/http-core/pull/438/files)
- [RFC 9110 §11.6.1](https://www.rfc-editor.org/rfc/rfc9110.html#section-11.6.1)


## Version-specific unchanged-rule reference candidates (2027-01-01)

A source-grounded reference package has been prepared for the negative-control target. It contains twelve version-specific proposition candidates: three unchanged BCP 14 requirements (server MUST send a challenge in a 401 response, server MAY generate the field in other responses, and proxy MUST NOT modify the field when forwarding a response) across four versions (PR base, PR head, merge result, RFC 9110 §11.6.1).

The WWW-Authenticate grammar production `WWW-Authenticate = #challenge` is represented separately as a syntax comparison, not as a deontic proposition. The interoperability warning is also represented separately as an informative/documentary change: absent from the PR base, added in the head, retained in the merge, and retained in RFC 9110. The draft spells “recognise”; the published RFC spells “recognize”. The RFC 9110 proxy prohibition uses “header fields” where the draft RFCXML has “fields”; this is retained as a lexical refinement rather than silently treated as a verbatim match.

The twelve version-specific proposition records have been researcher-ratified and are included in cumulative adjudicated proposition reference set v4. They preserve three distinct requirement families across PR base, PR head, merge result and RFC 9110 §11.6.1. Nine lineage edges record unchanged draft requirements and published continuation; the proxy clause's addition of “header” in RFC 9110 is represented as a lexical refinement rather than verbatim identity. Five researcher decisions separately retain grammar syntax and the informative warning outside the normative proposition set.

The proposition records are researcher-led, AI-assisted source adjudications, not independently dual-annotated proposition spans. The three draft checkpoints have exact RFCXML codepoint offsets, document SHA-256 and Git blob SHA-1; the published RFC uses RFC Editor line locators and does not claim raw HTML offsets or a full-document digest. See `corpus/annotations/adjudicated_propositions_v4.jsonl`, `http010_adjudicated_source_provenance_v1.jsonl`, `http010_proposition_relations_v1.jsonl`, `http010_researcher_decisions_v1.jsonl`, and `docs/http010_proposition_reference_review_v1.md`. The integrity tests have been updated to cover the ratified reference set but have not been executed.
