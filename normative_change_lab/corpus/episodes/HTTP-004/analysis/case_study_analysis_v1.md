# HTTP-004 — Generalising the 8,000-octet URI-length recommendation

**Analysis ID:** `HTTP-004-SCOPE-GENERALISATION-RECONSTRUCTION-V1`  
**Status:** exact PR base, initial HTTP/HTTPS edits, relocation commit, upstream merge, change-note commit, final branch head and PR merge text have been inspected at immutable Git revisions. The final recommendation is confirmed in RFC 9110 §2.3. The 20-unit discourse batch has completed independent A/B annotation and researcher-led, AI-assisted adjudication. The first-pass report is preserved separately from the adjudicated labels.

## 1. Why this is a useful contrast case

HTTP-004 tests a different type of normative evolution from HTTP-007 and HTTP-006. The uppercase BCP 14 modal surface `RECOMMENDED` remains unchanged throughout the focal edit. What changes is the **object and scope** of the recommendation: the draft first adds separate minimum-length recommendations for HTTP and HTTPS URIs, then moves and generalises the statement to URI lengths in protocol elements.

A keyword-based method could therefore conclude that nothing normative changed because the same modal token remains in place. A semantic reconstruction must notice that the class of objects to which the recommendation applies, and the section in which it is expressed, have changed.

## 2. Issue context and competing views

Issue #169 (opened 11 November 2018) observes that the existing RFC 7230 guidance recommends support for request-line lengths of at least 8,000 octets, while its purpose is understood to be encouraging support for longer URIs. The author looks for this guidance in HTTP Semantics and proposes an explicit 8,000-octet recommendation for HTTP(S) URIs.

The thread develops several distinctions:

- Whether the relevant object is a URI, a URI reference, or the serialized HTTP/1.1 request line.
- Whether the recommendation should be written as ordinary-language “recommended” or uppercase BCP 14 `RECOMMENDED`.
- Whether a separate recommendation is needed at all, given existing generic text on parsing and processing protocol-element lengths.
- Whether advice should be specific to HTTP(S), or apply to all URI schemes and protocol elements.
- Whether such advice should appear in scheme-specific sections, in the general URI section, or in a separate limits section.

One participant argues that the existing Messaging recommendation is already uppercase `RECOMMENDED` and that an additional requirement on the Web itself cuts across too many issues. Another points out that implementers benefit from concrete lower bounds, while a further contribution explains how an 8,000-octet URI affects request buffers, decompressed header values and protocol processing beyond HTTP/1.1 serialization. On 25 July 2019 the issue records that the proposal has been discussed in Montreal and should apply to “all uri schemes”.

## 3. Exact document lineage

Eight version-context rows are preserved in `versioned_requirement_contexts_v1_1.jsonl`. They include raw RFCXML sections, immutable commit-pinned blob URLs, blob SHAs, line locators, dates and source-evidence links. The base is a comparison anchor rather than a chronological parent in the feature branch.

| Revision | Date (UTC) | Focal text |
|---|---|---|
| PR base `80883c3e` | 28 Oct 2019 | General URI section has no 8,000-octet recommendation |
| Initial commit `b194a8d1` | 2 Sep 2019 | Adds separate `&RECOMMENDED;` paragraphs in HTTP and HTTPS URI scheme sections |
| Relocation `efb66fc8` | 4 Sep 2019 | Removes both scheme-specific paragraphs and adds one `&RECOMMENDED;` paragraph in the general URI section |
| Upstream merge `04e2772d` | 4 Sep 2019 | General URI wording preserved |
| Change-note `3307b221` | 30 Sep 2019 | Focal URI paragraph unchanged; a Changes-section entry is added |
| Final branch head `9451ae09` | 29 Oct 2019 | General URI wording retained |
| PR merge `2b190fc3` | 29 Oct 2019 | Same target section blob as final branch head |

### The two substantive versions

The initial PR commit adds separate paragraphs, each with the same uppercase modal:

> It is RECOMMENDED that all senders and recipients support, at a minimum, http URIs with lengths of 8000 octets.

and an equivalent paragraph for https URIs.

Two days later, the relocation commit removes those scheme-specific paragraphs and adds one statement to the general Uniform Resource Identifiers section:

> It is RECOMMENDED that all senders and recipients support, at a minimum, URIs with lengths of 8000 octets in protocol elements.

This is not only moving text to a different heading. The new wording no longer enumerates HTTP and HTTPS as the relevant URI schemes; it uses the generic URI concept and situates the recommendation in the set of protocol elements that can carry URIs.

The 4 September upstream merge carries this text into the integrated branch. A 30 September commit adds a change-note entry. The final branch head on 29 October and the PR merge result contain the same target-section blob (`6ce72f2bc17c9e626d8910991a56f1c9e590b1e0`).

## 4. Formal representation of the scope change

Let (S) be the set of URI schemes that can appear in the relevant HTTP protocol elements, (E) the set of protocol elements that can carry URI values, and (L(u)) the length in octets of a URI (u).

The initial PR formulation can be represented as a recommendation over the two enumerated schemes:

[
operatorname{RECOMMENDED}ig(
  	ext{support}(u) mid
  operatorname{scheme}(u) in {	ext{http},	ext{https}},
  L(u) ge 8000
ig).
]

The relocated formulation generalises the reference class:

[
operatorname{RECOMMENDED}ig(
  	ext{support}(u) mid
  u 	ext{ occurs in } e in E,,
  L(u) ge 8000
ig).
]

This is an analytical shorthand for the scope of the text, not a fully formalized semantics of every URI-bearing protocol element. It highlights the key dimensions: the modal strength remains `RECOMMENDED`; the object class is generalized; and the text is located in the generic URI section.

The text also explicitly warns that an on-wire structure such as an HTTP/1.1 request line can be larger than the URI itself. The 8,000-octet recommendation therefore should not be misrepresented as a maximum request-line length or as a guarantee that every serialized structure is exactly 8,000 octets.

## 5. Normative status and change documentation

The issue discussion explicitly raises whether using uppercase `RECOMMENDED` rather than lower-case “recommended” would be an editorial or normative change. One participant argues that the pre-existing Messaging text already uses the BCP 14 form and that the additional recommendation does not introduce a wholly new modal strength. In the PR review, a reviewer nevertheless explicitly calls the edit a normative change and requests that it be recorded in the Changes from RFC 723x material. The 30 September change-note commit adds an entry stating that minimum URI lengths to be supported by implementations are now recommended.

These sources are compatible if the analysis distinguishes (a) the retained normative strength, (b) the generalisation of the recommendation's scope and object, and (c) the document's own decision to report the edit as a normative change. The paper should not reduce these to one binary “new normative requirement” variable.

## 6. Published-standard check

RFC 9110 §2.3 (June 2022) retains the uppercase `RECOMMENDED` and the generalized wording: senders and recipients are recommended to support URIs of at least 8,000 octets in protocol elements ([RFC 9110 §2.3](https://www.rfc-editor.org/rfc/rfc9110.html#section-2.3)). It further explains that serialized structures such as request lines can necessarily be larger than the URI. The final RFC therefore confirms the generalized scope represented in the PR merge result.

## 7. What the framework can reconstruct in this case

This case allows the framework to test whether it can recover:

1. **The starting rationale:** request-line guidance was intended to improve support for long URIs.
2. **Competing scopes:** request lines, HTTP(S) URI values, and URI values across protocol elements.
3. **Modal continuity:** uppercase `RECOMMENDED` is present in the initial and final edit.
4. **A scope-changing document transition:** two scheme-specific paragraphs are replaced by one general URI recommendation.
5. **Deliberative explanation:** participants discuss the technical distinction between abstract URI length and serialized request-line length.
6. **Normative meta-discussion:** participants debate whether uppercase wording is editorial or normative and whether the change belongs in the Changes section.
7. **Versioned verification:** the final branch head and PR merge contain the same focal section text, later retained in RFC 9110.

## 8. Annotation and evaluation status

A first-pass discourse annotation batch of 20 distinct non-empty contributions is prepared in `annotation_batches/HTTP-004-discourse-v1/`. It includes one issue opening, 12 issue comments, one PR description, three non-empty PR review bodies and three PR comments. Timeline events and blank review submissions are excluded.

The A/B submissions contain the same 20 IDs in different orders. First-pass raw agreement / Cohen's κ was: primary move 90.0% / 0.886; secondary move 70.0% / 0.577; normative stance 80.0% / 0.705; relation to change 70.0% / 0.643; decision signal 90.0% / 0.778; reply relation 50.0% / 0.167; confidence 85.0% / 0.000 (linear-weighted). Exact all-seven-field agreement was 2/20 (10%). Target spans: both blank 16; both selected 3 (all three exact); A-only 1; B-only 0. Three first-pass `relation_to_change` cells used `clarifies`, which is outside the v1 enum; raw values are retained, and the 17-row schema-valid paired subset had 82.4% agreement (κ=0.783). The unit and source-map JSONL files preserve annotation text separately from source IDs and author mapping. The final reference layer contains 20 researcher-approved decisions with rationales. This was researcher-led, AI-assisted adjudication, not a third independent annotation.

## 9. Limitations

- This remains a purposive single-case sample; the annotation metrics describe these 20 contributions and do not establish population-level reliability.
- The case comes from one IETF repository and one URI-length discussion; it does not establish generalization across standards bodies.
- The exact text lineage confirms scope generalisation, but does not itself quantify how reliably a model can infer that change from the discussion.
- GitHub review status and merge are workflow evidence, not by themselves a complete formal consensus record.
- The existing generic parsing requirement in HTTP Semantics and the earlier RFC 7230 request-line recommendation complicate the binary question of whether this is an entirely new normative obligation. The analysis therefore treats the scope change and the modal force as separate dimensions.

## Sources

- [Issue #169](https://github.com/httpwg/http-core/issues/169)
- [PR #243](https://github.com/httpwg/http-core/pull/243)
- [Initial scheme-specific change](https://github.com/httpwg/http-core/commit/b194a8d1040ff69a2287edbb5882f5fe50975afe)
- [Relocation to the general URI section](https://github.com/httpwg/http-core/commit/efb66fc82a3fc8402eed7521d6cf0b198d989448)
- [Upstream merge](https://github.com/httpwg/http-core/commit/04e2772d2a2dce427e86c6853c3dbeddc200cb96)
- [Change-note commit](https://github.com/httpwg/http-core/commit/3307b22107b287c857e2cb2d48b26e6a6b6dc08e)
- [Final PR merge](https://github.com/httpwg/http-core/commit/2b190fc3a46f74e812a9d032a7d2626d23ef550b)
- [RFC 9110 §2.3](https://www.rfc-editor.org/rfc/rfc9110.html#section-2.3)
