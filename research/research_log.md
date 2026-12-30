# Research Log

## 2026-12-29 — Project consolidation

- Research specification v0.2 drafted.
- Initial literature review completed provisionally.
- HTTP Core issue #202 / #258 identified as primary pilot candidate.
- TLS 1.3 0-RTT anti-replay identified as secondary candidate.
- Technical issue episode adopted as primary unit of analysis.
- Many-to-many relationships and issue splitting/merging added to design.
- Dataset source inventory completed at URL/source-identification level; raw local acquisition remains outstanding.
- First Pydantic schema and experimental prompts drafted.
- No live LLM inference has been run; no benchmark scores exist.

## Next

Acquire original HTTP Core records, verify the preliminary episode record, then build first manually annotated reference data and run a controlled LLM pilot.




## Observation 001 — Separation of GET and DELETE changes

**Date:** 29 December 2026  
**Case:** HTTP-EPISODE-001  
**Source commit:** `b537743e01b763288176050d9f4d0fa9fa3d4828`

### Observation

Commit `b537743e` modifies the HTTP Semantics source document by removing the newly proposed `SHOULD NOT` recommendation for DELETE request bodies.

The earlier wording concerning undefined semantics and possible rejection by existing implementations is retained.

The commit also revises the document change history, removing the DELETE modification from the description associated with issue #202.

### Interpretation

The proposed modification to GET and DELETE request-body semantics was initially developed together. However, the DELETE modification was subsequently withdrawn from PR #250, while the GET change remained.

This is consistent with the separation of the DELETE concern into issue #258.

### Research relevance

This is an example of a proposal changing scope during technical review.

A traceability system should therefore represent the removal of a proposed change separately from the later resolution of the underlying issue.

It should not classify the removal of a proposed modification as evidence that the underlying technical concern was abandoned.

### Evidence

- Original commit and diff: `b537743e`.
- GitHub PR #250.
- GitHub issue #258.
- Relevant HTTP Semantics document versions.

**Status:** Source-level observation verified; complete discussion context remains to be reconstructed.

## Observation 002 — Evolution of normative language in PR #250

**Date:** 29 December 2026  
**Case:** HTTP-EPISODE-001  
**Relevant commits:** `2ec16df9`, `b537743e`

### Observation

Commit `2ec16df9` modifies the specification language concerning GET and DELETE request bodies.

For GET, the previous recommendation that senders SHOULD NOT generate a body is reformulated to distinguish undefined payload semantics from the recommendation directed at clients.

For DELETE, the existing conditional MUST requirement concerning the Content-Type header is removed. The text is replaced with an explicit recommendation that clients SHOULD NOT generate a body.

Commit `b537743e`, dated 30 September 2019, subsequently removes this stronger DELETE recommendation while retaining the language concerning undefined semantics and potential rejection by existing implementations.

### Interpretation

The proposed treatment of GET and DELETE request bodies underwent substantive normative changes during development.

The DELETE recommendation was initially strengthened, subsequently withdrawn from PR #250, and later addressed through a separate issue and pull request.

### Research relevance

The observation suggests that issue traceability should capture changes in normative meaning, not merely textual similarity.

A document-version analysis component should investigate:

- Introduction and removal of normative requirements.
- Changes in normative strength.
- Changes in the scope of recommendations.
- Clarification without substantive normative change.

### Proposed methodological extension

Introduce a representation of normative-language changes, distinguishing the relevant modal terms and their surrounding context.

The initial categories may include introduction, strengthening, weakening, removal and clarification.

These classifications will require careful manual verification and should not rely on isolated keyword matching.

**Status:** Source-level observation verified from the two Git commits. Subsequent DELETE treatment remains to be examined alongside issue #258 and PR #300.

## Observation 003 — Initial normative proposals for GET and DELETE

**Case:** HTTP-EPISODE-001  
**Source commits:** `11a5c88a`, `b88a2bdd`  
**Date:** 3 September 2019

### Observation

The initial modifications to GET and DELETE request-body semantics introduced different normative propositions.

Commit `11a5c88a` introduced a SHOULD NOT recommendation against generating a GET request body while retaining the existing explanation concerning undefined semantics and interoperability.

Commit `b88a2bdd` modified the DELETE wording differently. It introduced a conditional MUST requirement concerning the Content-Type header for clients generating DELETE requests with payload bodies. The explanation that the specification did not define a use for such payloads, and that some implementations might reject them, was retained.

Subsequently, commit `2ec16df9` replaced the conditional DELETE Content-Type requirement with a SHOULD NOT recommendation against generating a DELETE body.

Commit `b537743e` then removed that recommendation from PR #250.

### Interpretation

The initial proposed changes for GET and DELETE addressed related concerns but did not introduce equivalent normative requirements.

The subsequent modifications demonstrate that the normative treatment of DELETE changed substantially during development, before its separation into issue #258.

### Research relevance

This sequence demonstrates that tracking normative changes requires more than detecting the introduction, removal or replacement of keywords such as MUST and SHOULD.

The system must also identify the proposition to which the normative expression applies.

A change from a conditional MUST concerning Content-Type to a SHOULD NOT concerning body generation represents a change in the nature of the requirement, rather than a straightforward weakening of the same obligation.

### Proposed methodological extension

Investigate whether LLM-based methods can classify changes in normative propositions using:

- Normative keyword identification.
- Subject and actor extraction.
- Conditional clause identification.
- Action and object identification.
- Comparison of the resulting normative propositions across document versions.

**Status:** Source-level changes verified from Git commits. Semantic interpretation recorded as a preliminary human annotation requiring further examination.

## Observation 004 — Final DELETE recommendation and security rationale

**Case:** HTTP-EPISODE-001  
**Source commit:** `bfc79b8d80a641c053cfa478d7e0266c1091b4a3`  
**Date:** 3 February 2020

### Observation

Commit `bfc79b8d` modifies the specification's treatment of DELETE request bodies.

The revised wording introduces a SHOULD NOT recommendation against generating a body in a DELETE request.

It additionally clarifies that a received payload cannot alter the meaning or target of the request. The text identifies potential interoperability problems and introduces request smuggling as a security concern that may lead implementations to reject the request and close the connection.

The document change history is updated to associate the modification with issue #258.

### Comparison with earlier proposals

The normative treatment of DELETE evolved through several stages:

1. The original wording described undefined semantics and potential interoperability problems.
2. Commit `b88a2bdd` introduced a conditional MUST requirement concerning the Content-Type header.
3. Commit `2ec16df9` replaced this requirement with a SHOULD NOT recommendation.
4. Commit `b537743e` removed the stronger recommendation from PR #250.
5. Commit `bfc79b8d` subsequently introduced a SHOULD NOT recommendation in the separate DELETE issue, accompanied by additional semantic clarification and a security rationale.

### Research interpretation

The final modification represents more than a restoration of previously proposed wording.

It incorporates additional information concerning the semantics of DELETE requests and the security implications of request bodies.

The development history therefore contains changes in normative modality, the proposition being regulated and the technical justification supporting the recommendation.

### Methodological implications

The document-analysis component should investigate:

- Changes in normative modal expressions.
- Changes in the actors and actions governed by a requirement.
- Changes in conditional language.
- Changes in semantic scope.
- Additional security justifications.
- Removal and subsequent reintroduction of normative propositions.

Normative change classification should consider the full sentence and surrounding technical context rather than relying exclusively on keyword matching.

**Status:** Source-level observation verified against commit `bfc79b8d`. Full discussion-context validation remains outstanding.