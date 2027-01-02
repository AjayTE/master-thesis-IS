# HTTP-007 empirical case-study analysis

**Analysis ID:** `HTTP-007-DISCOURSE-RECONSTRUCTION-V1`  
**Status:** Source-grounded case analysis completed for the selected discussion and three version anchors.  
**Adjudication method:** Researcher-led, AI-assisted adjudication of 41 discussion units.  
**Scope warning:** This is one purposively selected case study. The results are descriptive and do not yet establish cross-episode reliability or model performance.

## 1. Research question and case

This analysis asks whether a distributed technical discussion can be reconstructed as a traceable pathway from an initial problem, through competing positions and normative deliberation, to a verifiable change in a standards document.

HTTP-007 concerns the status-code-understanding condition in HTTP cache storage. Issue [#120](https://github.com/httpwg/http-core/issues/120) questioned the general prerequisite in RFC 7234. Pull request [#241](https://github.com/httpwg/http-core/pull/241), opened 2 September 2019 and merged 3 February 2020, introduced the `must-understand` mechanism and revised the condition.

The normalized episode snapshot contains 101 records. The annotation corpus contains 41 non-empty textual contributions: 17 from the issue thread and 24 from the pull-request discussion/review. Blank bodies and timeline-event duplicates were excluded. The 41-unit package includes the issue opening, issue comments, PR description, PR comments, review bodies and inline review comments. Each unit has a stable annotation ID, source locator, date, speaker pseudonym and supplied thread context.

## 2. Annotation and reliability

All 41 units received final labels through **researcher-led, AI-assisted adjudication**. The researcher reviewed the utterance, its supplied context, both first-pass annotations and the provisional recommendation. Thirty-eight candidate interpretations were accepted, three were edited, and none were deferred. The adjudicated labels are in `adjudicated_discourse_annotations_v1.jsonl`; the original A/B submissions and full decision rationales remain separate.

The original first-pass agreement results are:

| Dimension | Raw agreement | Cohen's κ |
|---|---:|---:|
| Primary move | 80.5% | 0.7770 |
| Secondary move | 65.9% | 0.5144 |
| Normative stance | 56.1% | 0.4101 |
| Relation to change | 65.9% | 0.5648 |
| Decision signal | 68.3% | 0.2331 |
| Reply relation | 58.5% | 0.3997 |
| Confidence (weighted) | 87.8% | 0.2205 |

The confidence statistic uses linear weighted κ. The high raw agreement for confidence coexists with a much lower weighted coefficient, so raw percentage agreement alone would be misleading. The largest disagreement is in decision-signal classification (κ = 0.2331), indicating that annotators did not consistently distinguish explicit acceptance, rejection and deferral from ordinary discussion.

Target-span selection was also asymmetric: both annotators left 25 units blank; both selected a span in five units (with two exact matches); annotator A alone selected spans in 11 units, while annotator B alone selected none. This is evidence that span-selection guidance needs further refinement. In the final adjudicated labels, nine units retain a target normative span.

Six first-pass cells across five units used `clarifies` in `relation_to_change`, which is not an allowed v1.1 value for that field. Those original values are preserved. Final adjudicated values use the schema vocabulary; for DM-036 the relation-to-change label is `unclear`, because the utterance asks a scope question but does not itself assert a broader or narrower requirement.

These agreement figures describe only the independent A/B first pass. The adjudicated dataset is not a third independent annotation and must not be used to inflate inter-annotator agreement.

## 3. Descriptive structure of the discussion

### 3.1 Primary discourse moves

| Primary move | n | Share |
|---|---:|---:|
| Objection | 7 | 17.1% |
| Clarification | 6 | 14.6% |
| Procedural update | 6 | 14.6% |
| Editorial suggestion | 5 | 12.2% |
| Rationale | 4 | 9.8% |
| Proposal | 4 | 9.8% |
| Question | 4 | 9.8% |
| Acceptance | 2 | 4.9% |
| Meta-discussion | 2 | 4.9% |
| Problem statement | 1 | 2.4% |

The largest single category is objection, followed by clarification, procedural update and editorial suggestion. This is not a transcript containing only proposals and votes. A substantial part of the observed work consists of explaining, challenging, clarifying and reformulating the proposed rule.

### 3.1.1 Temporal phases

| Phase | Contribution range | Units | Main analytical role |
|---|---|---:|---|
| Initial issue framing and alternatives | DM-001–DM-010 | 10 | Problem definition and candidate mechanisms |
| Concrete proposal and normative discussion | DM-011–DM-016 | 6 | `must-understand` proposal and explicit normative-impact discussion |
| PR opening and initial review | DM-017–DM-030 | 14 | Review of 206/304 exceptions and first list-structure objections |
| Later wording, scope and structure review | DM-031–DM-040 | 10 | Logical grouping, scope, readability and alternatives |
| Late directive-naming suggestion | DM-041 | 1 | Naming proposal close to the merge |

Twenty of the 41 units (48.8%) fall in September 2019. The issue opening on 5 July 2018 precedes the concrete proposal on 5 July 2019 by 365 days; the proposal precedes the PR opening by 59 days; the PR then remains open for 154 days before its 3 February 2020 merge. These intervals describe the captured workflow, not necessarily the total deliberation, because related meeting and mailing-list discussions are not fully represented.

### 3.2 Relationship to the focal change

| Relation to change | n | Share |
|---|---:|---:|
| Revises wording | 16 | 39.0% |
| Explains | 11 | 26.8% |
| Records status | 5 | 12.2% |
| Introduces | 4 | 9.8% |
| Unrelated | 2 | 4.9% |
| Contests | 1 | 2.4% |
| Broadens | 1 | 2.4% |
| Unclear | 1 | 2.4% |

The prevalence of `revises_wording` is consistent with the dense PR review phase. However, it should not be equated automatically with purely editorial work: some wording changes encode substantive scope or condition logic. The qualitative reconstruction below therefore distinguishes the technical rule from the presentation of that rule.

### 3.3 Decision signals are sparse and local

Thirty-five of 41 contributions (85.4%) carry `no_signal`; three are labelled `accept`, two `reject`, and one `defer_or_open`. The defer/open signal is the November 2018 note that no conclusion was reached at the Bangkok meeting. The two rejection signals concern the clarity of alternative wording or document structure, not rejection of the overall must-understand policy. The accept labels are local responses to particular edits or suggestions.

A `no_signal` label means that the utterance itself does not explicitly signal acceptance, rejection or deferral. It does **not** establish that the wider group had no consensus. Conversely, local acceptance of a wording edit is not evidence of consensus on the full normative change. The PR merge is evidence that text was integrated, not by itself a formal consensus record.

## 4. Reconstructed deliberative pathway

### Phase 1 — Problem framing and competing alternatives (5 July 2018–25 March 2019)

Issue #120 begins by questioning the RFC 7234 condition that a cache understand a response's status code before storing it (DM-001). Early discussion distinguishes two questions: whether a status code is heuristically cacheable by default, and whether a response with explicit freshness information can be stored even when a cache does not understand that code. One contribution notes that connection-level status codes may require different treatment (DM-002); another clarifies the intended behaviour for extension status codes with explicit freshness (DM-003).

An alternative design direction also appears: new status codes that cannot be cached should not carry freshness information (DM-004). By November, a participant challenges the value of allowing caches that do not understand new status codes to cache them, and the thread records that no conclusion was reached at the Bangkok meeting (DM-006–007). In December, the discussion explores an `ignore` directive as an in-protocol way to identify response cases requiring special handling (DM-008–009). A March 2019 note records discussion at IETF 104 and the possibility of agreement around such a mechanism (DM-010).

**Interpretation:** the eventual `must-understand` rule did not emerge from a single self-contained proposal. The issue preserves multiple candidate solutions and an explicitly unresolved stage. The `ignore` mechanism is an explored alternative, not the mechanism adopted in the captured final text.

### Phase 2 — Concrete proposal and explicit normative-impact discussion (5 July 2019)

DM-011 proposes that all response status codes can be cached with explicit freshness, but that a response carrying `Cache-Control: must-understand` must not be stored unless the cache understands and implements the relevant status-code semantics. A reviewer asks whether the intended wording is “MUST NOT” (DM-012), and the proposer confirms and edits it (DM-013).

A reviewer then asks directly whether this is a new normative requirement (DM-014). The response is explicit: “Yes. That's where discussion took us” (DM-015). This is unusually useful evidence for a reconstruction framework: the relationship between the technical proposal and its normative impact is stated in the discussion rather than inferred solely from later document text.

**Interpretation:** DM-011 and DM-014–015 jointly connect the proposed mechanism to an acknowledged normative change. This supports a strong claim of explicit normative deliberation, but not a claim that every participant agreed.

### Phase 3 — PR review adds a special case for 206 and 304 (2 September 2019)

PR #241 carries the issue into a concrete text change. A reviewer asks why 206 and 304 now appear in the status-code-understanding clause and whether they address the same issue (DM-019). The proposer explains that partial-content and validation responses require caches to understand response semantics; otherwise bad outcomes can occur, and these responses often carry caching metadata (DM-022). A review also explicitly requests documentation of the normative changes (DM-021).

This exchange matters substantively. The final condition is not simply “understand the status code when `must-understand` is present.” It also preserves a separate requirement for status codes 206 and 304, even when the directive is not present.

**Interpretation:** the review discussion supplies a rationale for the two exceptional status codes. The exceptions should be represented as part of the evolved rule, not treated as incidental formatting.

### Phase 4 — Logical grouping, readability and scope negotiation (September–October 2019)

A sequence of comments questions whether the list's conditional structure is comprehensible (DM-025–030). A reviewer offers a combined formulation that includes the `must-understand` condition and the 206/304 exception (DM-031). The response objects that the conjunction/disjunction grouping is ambiguous and explains why the conditions were split into separate list items (DM-032). Subsequent comments address punctuation and section naming (DM-033–034).

A later reviewer asks whether the rule applies only to the status code or also to other elements of the response (DM-036). The response clarifies that it applies to the status code and whatever else it requires (DM-037). Further review challenges the big-list presentation and proposes splitting complex requirements into paragraphs (DM-039), while another participant suggests replacing the duplicated requirements with an informative checklist (DM-040).

**Interpretation:** the review trail reveals that normative reconstruction must preserve the difference between (a) the condition's intended semantic scope, (b) the exceptional cases, and (c) the editorial structure used to express them. A system that labels every comment in this phase simply as “objection” would lose whether the objection targets policy, logic, scope or readability.

### Phase 5 — Naming suggestion and final text anchor (January–February 2020)

A January 2020 review comment suggests renaming the directive to `must-understand-status` (DM-041). The captured PR head and merged RFCXML still use `must-understand`. The suggestion is therefore evidence of a considered alternative, not evidence of adoption.

The immutable PR base, head and merge snapshots provide the exact document lineage. The PR base has a general requirement that “the response status code is understood by the cache” (base SHA `ddc769a6954324e481a49bf6a04692eb8c4763c4`, `response.cacheability`, line 339). The PR head replaces it with the condition:

> if the "must-understand" cache directive is present or the response status code is 206 or 304: the cache understands the response status code;

(PR-head SHA `93f0cace285ab9496d09ca4ec9e6a89a69268055`, `response.cacheability`, line 341.)

The merged result (SHA `cd4b9f59c7642bf3aacc2abb418ee9462ec9c750`) retains the same captured section text as the PR head.

### Published specification check

The later published standard confirms that the revised condition survived beyond the PR merge. RFC 9111, published in June 2022, states in §3 that the cache must understand the status-code semantics when the response status is 206 or 304, or when the `must-understand` cache directive is present ([RFC 9111 §3](https://www.rfc-editor.org/rfc/rfc9111.html#section-3)). The final RFC reverses the order of the two alternatives compared with the captured PR-head clause, but the logical condition is equivalent: \\(S \\lor M\\) implies \\(U\\). RFC 9111 is an Internet Standards Track document and describes itself as representing IETF community consensus. This publication record is stronger evidence of the final standardized outcome than the GitHub merge event alone.

## 5. Formal statement of the textual change

Let:

- \\(M\\) means that the response carries the `must-understand` cache directive;
- \\(S\\) means that the response status code is 206 or 304;
- \\(U\\) means that the cache understands the response status-code semantics.

The old status-code gate required \\(U\\) generally. The revised gate is:

\[
(M \lor S) \Rightarrow U
\]

Equivalently, the status-code-understanding condition is satisfied when \(\neg(M \lor S) \lor U\).

This is a narrowing of the *applicability of the status-code-understanding prerequisite*: the condition is no longer imposed on every response, but it remains mandatory when the directive is present or when the status is 206/304. The general MUST NOT-store rule remains, as do other independent storage conditions. Satisfying this one gate does not, by itself, make a response cacheable.

## 6. What the framework can reconstruct in this case

The combined evidence supports the following reconstruction components:

1. **Problem provenance:** the initial general status-code-understanding condition and the issue that questioned it.
2. **Alternative pathways:** explicit freshness, a design constraint on new status codes, and the explored `ignore` directive.
3. **Normative proposal:** the `must-understand` mechanism and explicit recognition that it adds a normative requirement.
4. **Rationale for exceptions:** discussion of the semantic handling required for 206 and 304 responses.
5. **Deliberative structure:** objections, clarifications, acceptance/rejection of local formulations, editorial suggestions and procedural updates.
6. **Versioned outcome:** a base-to-head change and a merge result that preserves the head clause, each anchored to immutable commit-pinned source locations.

This case demonstrates that a reconstruction should be represented as a linked evidence graph, not merely as a summary of the issue or a diff of the final document. The discussion explains why the 206/304 exceptions appear; the versioned text establishes what changed; the source locators allow the two to be checked independently.

## 7. Limitations and unresolved work

- **Single-case scope:** this is one purposively selected HTTP Core episode. It cannot establish general reliability across IETF topics, other standards bodies or other repositories.
- **No model-performance claim:** the adjudicated labels provide a reference for future evaluation. No classifier or LLM has yet been scored on this 41-unit set in this analysis.
- **Not independent third annotation:** adjudication was researcher-led and AI-assisted. The final labels must not be presented as a third independent rater or independent consensus.
- **First-pass disagreement remains material:** decision-signal agreement is low relative to primary-move agreement; span selection is asymmetric. This exposes codebook and annotation-design work still needed.
- **No complete intermediate rule lineage yet:** the exact base, head and merge sections are verified, but intermediate commits have not all been compared at the requirement level.
- **External deliberation context is incomplete:** referenced mailing-list and meeting discussions are not fully integrated into this episode's evidence graph.
- **Merge is not consensus proof:** GitHub workflow events document integration, not the entirety of IETF consensus formation.

## 8. Research implications and next experiment

HTTP-007 is a positive case for testing whether the framework can connect discourse functions to an exact normative scope change. The next replication should use a deliberately contrasting case with non-monotonic document history, such as HTTP-003. The same analysis protocol should be applied without reusing HTTP-007-specific labels as assumptions.

The next validation step should compare machine-produced reconstructions against adjudicated evidence at separate levels: source retrieval, event/discourse classification, version alignment, normative-force interpretation, and end-to-end reconstruction completeness. Metrics should not collapse these tasks into one score.

## Sources and machine-readable artifacts

- [Issue #120](https://github.com/httpwg/http-core/issues/120)
- [PR #241](https://github.com/httpwg/http-core/pull/241)
- [DM-011 proposal](https://github.com/httpwg/http-core/issues/120#issuecomment-508625404)
- [DM-014 normative-impact question](https://github.com/httpwg/http-core/issues/120#issuecomment-508653577)
- [DM-015 response](https://github.com/httpwg/http-core/issues/120#issuecomment-508672186)
- [DM-019 review question](https://github.com/httpwg/http-core/pull/241#discussion_r319836056)
- [DM-022 rationale for 206/304](https://github.com/httpwg/http-core/pull/241#discussion_r319838291)
- [DM-031 alternative formulation](https://github.com/httpwg/http-core/pull/241#pullrequestreview-283322366)
- [DM-032 response on logical grouping](https://github.com/httpwg/http-core/pull/241#issuecomment-527739443)
- [PR-base RFCXML](https://github.com/httpwg/http-core/blob/ddc769a6954324e481a49bf6a04692eb8c4763c4/draft-ietf-httpbis-cache-latest.xml#L331-L369)
- [PR-head RFCXML](https://github.com/httpwg/http-core/blob/93f0cace285ab9496d09ca4ec9e6a89a69268055/draft-ietf-httpbis-cache-latest.xml#L331-L370)
- [Merged RFCXML](https://github.com/httpwg/http-core/blob/cd4b9f59c7642bf3aacc2abb418ee9462ec9c750/draft-ietf-httpbis-cache-latest.xml#L331-L370)
- Machine-readable label summary: `discourse_label_summary_v1.json`
- Reconstruction timeline: `reconstruction_timeline_v1.jsonl`
- Timeline figure source: `http007_timeline.mmd`
