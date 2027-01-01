# HTTP-004 discussion-to-claim crosswalk — review and adjudication v1

**Scope:** 20 non-empty discussion contributions. The episode has eight claims and nine evidence records. The crosswalk joins each contribution to its source locator and researcher-adjudicated discourse labels. It does not modify the source discussion corpus, episode claims/evidence, or the 46-row proposition-span gold set.

## Evidence-model distinction

The thread-level discussion evidence record E09 names fifteen source-record IDs. This gives traceable bundle membership, but it does not mean that each contribution independently supports every claim linked from E09. The crosswalk maintains this distinction:

- one issue-opening source match (DM-001 ↔ E01);
- fifteen source IDs listed in aggregate E09 (bundle membership only);
- four units with no exact episode evidence-catalog link (DM-002, DM-003, DM-006 and DM-014).

No missing evidence IDs have been invented. Every discussion contribution still has its individual source-map URL and source ID where supplied.

## Batch 1 adjudication: DM-001–DM-005

The researcher ratified four records as proposed and modified one mapping:

| Unit | Ratified claim(s) | Decision |
|---|---|---|
| DM-001 | C01 | Accept as proposed: originating issue proposal. |
| DM-002 | C08 only | Modify: scope-clarification question in deliberation; remove C01 because it does not originate the proposal. |
| DM-003 | C01, C08 | Accept: concrete HTTP/HTTPS scheme-specific proposal and deliberation component. |
| DM-004 | C08 | Accept: formal-versus-informal recommendation wording question. |
| DM-005 | C08 | Accept: explains why uppercase RECOMMENDED is normative, not merely editorial. |

The five decisions are recorded in `HTTP-004_discussion_claim_decisions_v1.jsonl`. The accepted claim alignments are in the separate adjudicated crosswalk; the original pending proposal file is preserved unchanged. C01 remains the only ratified claim in this batch that propagates to the two already-ratified focal HTTP-004 scheme-specific proposition records. C08 is a discussion-summary claim and does not by itself establish an individual proposition lineage.

## Batch 2 review: DM-006–DM-010

All five candidate links point to C08, the case-level deliberation claim. The claim-level edge means “this contribution forms part of the recorded debate”, not “this contribution is direct evidence of the final wording”.

| Unit | Proposed link | Review rationale |
|---|---|---|
| DM-006 | C08 | Explains why an HTTP/1.1 request-line limit does not necessarily bound the full URI value when host names are long. Technical rationale, not a proposal for the final 8,000-octet text. |
| DM-007 | C08 | Objects to adding a separate numeric URI recommendation and points to an existing MUST parse/process constraint as an alternative. This is a material counterargument, not the adopted change. |
| DM-008 | C08 | Supports guidance for implementers but suggests an appendix of observed implementation limits as an alternative format. |
| DM-009 | C08 | Argues that limiting a serialized HTTP/1.1 representation is not the same as limiting the abstract URI value. |
| DM-010 | C08 | Explains the cross-layer implementation implications of protocol-element length limits, including buffers and header representations. |

The episode evidence trace marks DM-006 as lacking an exact episode evidence-catalog link; DM-007–DM-010 are named in aggregate E09, as bundle members only. All five are source-mapped and already have researcher-adjudicated discourse annotations. The proposed C08 links remain pending researcher ratification.

## Coverage and limits

- 20 discussion units, 20 source-map rows and 20 adjudicated discourse rows.
- 22 proposed discussion-to-claim links across the complete case.
- Five of the twenty unit-level claim alignments have now been researcher-ratified, including the DM-002 correction.
- The other fifteen unit-level alignments remain proposed and pending.
- No proposition span, evidence row or claim has been edited.
- The HTTP-004 proposition gold remains seven records; cumulative v4 remains 46 records.
- Integrity tests for the adjudicated crosswalk are authored but not executed.

Next review batch: DM-006–DM-010.
