# HTTP-001 — Request content on GET and DELETE

**Status:** reconstructed case study; mixed provenance. Official meeting minutes and final RFC wording have been source-verified in this workspace. Detailed intermediate commit chronology is inherited from the earlier local-repository reconstruction and must be re-run against the original Git bundle before final publication.

## Why this case matters

This case is methodologically valuable because one broad question about request content on GET and DELETE was split into two related but distinct normative questions. The working-group record documents a decision to strengthen GET language while discussing DELETE separately. The later text for both methods is similar in structure but contains method-specific wording and scope. This is a useful stress test for a framework that must distinguish semantic similarity from identical deliberative histories.

## Evidence-backed timeline

| Date | Event | What it establishes | Provenance |
|---|---|---|---|
| 2019-03-19 | Issue #202 opened: “Tighten language around GET request bodies” | Raises ambiguity around how “no defined semantics” is understood for request content, including GET and DELETE. | Primary issue page viewed: https://github.com/httpwg/http-core/issues/202 |
| 2019-03 (IETF 104) | HTTP Core agenda/minutes discuss issue #202 | Minutes state: clarity is desired but may not exist; ask whether DELETE is like GET or OPTIONS; decision is strengthen GET language and open a separate issue to discuss DELETE. | Primary working-group minutes viewed: https://httpwg.org/wg-materials/ietf104/minutes.html |
| 2019-09-30 | Separate DELETE issue #258 opened | The prior reconstruction identifies the DELETE topic as split into a dedicated issue, allowing its semantics to be debated independently. | Inherited prior-session reconstruction; source page not re-opened in this workspace: https://github.com/httpwg/http-core/issues/258 |
| 2019-09–11 | PR #250 and associated discussion | GET wording revised; a proposed DELETE recommendation was removed from this line of work while an interoperability warning remained. | Inherited local Git and discussion reconstruction; https://github.com/httpwg/http-core/pull/250 |
| 2019-11-03 (reported) | PR #250 merged | The GET wording change entered the mainline specification. | Inherited local Git reconstruction; exact timestamp/merge metadata must be re-verified. |
| 2020-02-03 to 2020-02-04 | PR #300 discussion and merge | DELETE-specific recommendation was reintroduced in the separate line of work. The previous reconstruction identified an intermediate trimming of explicit request-smuggling rationale before merge. | Inherited local Git reconstruction; https://github.com/httpwg/http-core/pull/300 |
| 2022-06 | RFC 9110 published | Final consolidated GET and DELETE sections retain the non-interoperability warning and scoped client recommendations. | Primary RFC page viewed: https://www.rfc-editor.org/rfc/rfc9110.html |

## What the final specification says

RFC 9110 §9.3.1 and §9.3.5 both state that content in these requests has no generally defined semantics, cannot alter the meaning or target of the request, and might lead implementations to reject the request and close the connection because of request-smuggling potential. Both sections contain a client `SHOULD NOT` recommendation, with an exception tied to direct communication with an origin server that has indicated the content has a purpose and is adequately supported. The DELETE section additionally states that an origin server `SHOULD NOT` rely on private agreements because participants may be unaware of intermediaries.

Primary source: https://www.rfc-editor.org/rfc/rfc9110.html (see §§9.3.1, 9.3.5).

## Analytical interpretation

1. **Issue decomposition is itself a process event.** The meeting record gives direct documentary evidence that the broader question was split: GET was to be strengthened, while DELETE was sent to a separate discussion.
2. **Do not collapse related method histories.** Both final provisions discuss request content, interoperability and intermediaries, but DELETE received a separate episode of deliberation. A corpus model should represent a parent topic with linked sub-episodes rather than force a single linear timeline.
3. **Normative force is conditional, not a blanket prohibition.** The final client recommendation is qualified by direct communication with an origin server that has indicated the request content is purposeful and supported. A binary classifier that only records “SHOULD NOT” would miss the condition and actor-specific exception.
4. **Actor and recipient distinctions matter.** The final text addresses client generation and origin-server reliance on private agreements. These are different normative propositions even though they are adjacent in the same paragraph.
5. **Security rationale must be source-attributed.** Request smuggling is part of the final technical rationale. Participants' claims about implementation behaviour or observed interoperability must remain attributed to those participants unless independently tested.
6. **A merge is not a consensus proxy.** The official meeting minutes are stronger decision evidence than either PR merge. The PR merge establishes document integration, not by itself the nature of agreement.

## Change dimensions to annotate

- actor: client; origin server;
- action: generate content; rely on private agreements;
- modal force: SHOULD NOT;
- scope: GET / DELETE request content;
- condition/exception: direct to origin server with prior indication and adequate support;
- rationale: undefined semantics, no alteration of request meaning/target, interoperability, request-smuggling risk, intermediary awareness;
- process: issue splitting, revision, removal/reintroduction of recommendation, final consolidation.

## Important unresolved verification tasks

- Re-open #258, #250 and #300 and export all comments, review events and commit links.
- Re-run first-parent diffs for integration commits, separating PR net changes from upstream sync merges.
- Verify exact dates and identities for all commit prefixes listed in the inherited provenance ledger.
- Capture each intermediate normative sentence verbatim with line/commit provenance.
- Check the IETF 104 meeting context and any later meeting records before making claims about formal consensus.
- Compare the final RFC 9110 wording against the draft versions as a separate finalisation step; do not assume every final-RFC phrase was present at PR merge time.

## Primary sources

1. Issue #202: https://github.com/httpwg/http-core/issues/202
2. Issue #258: https://github.com/httpwg/http-core/issues/258
3. PR #250: https://github.com/httpwg/http-core/pull/250
4. PR #300: https://github.com/httpwg/http-core/pull/300
5. IETF 104 HTTP Core minutes: https://httpwg.org/wg-materials/ietf104/minutes.html
6. RFC 9110: https://www.rfc-editor.org/rfc/rfc9110.html

## Evidence confidence

- High: issue #202's opening context; IETF 104 decision wording; final RFC language.
- Medium (inherited, pending re-open): detailed intermediate sequence across PR #250/#300 and commit-level normative changes.
- Not established: empirical prevalence of servers/intermediaries rejecting request content; participant reports are not independent measurements.
