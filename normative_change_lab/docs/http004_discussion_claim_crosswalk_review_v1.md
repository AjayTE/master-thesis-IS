# HTTP-004 discussion-to-claim crosswalk — review and adjudication v1

**Scope:** 20 non-empty discussion contributions. The episode has eight claims and nine evidence records. The crosswalk joins each contribution to its exact source locator and researcher-adjudicated discourse labels. It does not modify the source discussion corpus, episode claims/evidence, or the 46-row proposition-span gold set.

## Evidence-model distinction

The thread-level discussion evidence record E09 names fifteen source-record IDs. This gives traceable bundle membership, but it does not mean that each contribution independently supports every claim linked from E09. The crosswalk maintains this distinction:

- one issue-opening source match (DM-001 ↔ E01);
- fifteen source IDs listed in aggregate E09 (bundle membership only);
- four units with no exact episode evidence-catalog link (DM-002, DM-003, DM-006 and DM-014).

No missing evidence IDs have been invented. Every discussion contribution retains its individual source-map URL and source ID where supplied. The adjudicated discussion-to-claim relation is not itself an assertion of direct evidential support.

## Batch 1 adjudication: DM-001–DM-005

The researcher ratified four records as proposed and modified one mapping:

| Unit | Ratified claim(s) | Decision |
|---|---|---|
| DM-001 | C01 | Accept: originating issue proposal. |
| DM-002 | C08 only | Modify: scope-clarification question in deliberation; remove C01 because it does not originate the proposal. |
| DM-003 | C01, C08 | Accept: concrete HTTP/HTTPS scheme-specific proposal and deliberation component. |
| DM-004 | C08 | Accept: formal-versus-informal recommendation wording question. |
| DM-005 | C08 | Accept: explains why uppercase RECOMMENDED is normative, not merely editorial. |

The five decisions are recorded in `HTTP-004_discussion_claim_decisions_v1.jsonl`. The accepted claim alignments are in the separate adjudicated crosswalk; the original pending proposal file is preserved unchanged. C01 is the proposal claim linked to the already-ratified focal HTTP-004 scheme-specific proposition records. C08 is a discussion-summary claim and does not by itself establish an individual proposition lineage.

## Batch 2 adjudication: DM-006–DM-010

The researcher ratified all five proposed links to C08, the case-level deliberation claim:

| Unit | Ratified link | Reason |
|---|---|---|
| DM-006 | C08 | Technical rationale: long host names can make a URI longer than the request-line lower limit. |
| DM-007 | C08 | Counterargument to a separate numeric URI recommendation, proposing an existing parse/process MUST as an alternative. |
| DM-008 | C08 | Alternative suggestion for an appendix of commonly encountered implementation limits. |
| DM-009 | C08 | Conceptual distinction between the serialized HTTP/1.1 representation and the abstract URI value. |
| DM-010 | C08 | Technical rationale about cross-layer implementation constraints, buffers and protocol elements. |

DM-006 has no exact episode evidence-catalog link. DM-007–DM-010 are named in aggregate E09, as bundle members only. These ratified mappings say that the contributions form part of the deliberation; they do not upgrade aggregate bundle membership into individual direct claim support or direct evidence of the final wording.

## Batch 3 adjudication: DM-011–DM-015

The researcher ratified all five proposed links as presented:

| Unit | Ratified link | Rationale |
|---|---|---|
| DM-011 | C08 | Short acceptance of the preceding technical explanation; part of deliberation, not independent normative text evidence. |
| DM-012 | C01 and C08 | Modified HTTP/HTTPS-specific proposal wording and explanatory rationale. |
| DM-013 | C08 | Records the broadening discussion toward all URI schemes, not proof of the later relocation commit. |
| DM-014 | C02 | “Fixes #169” is procedural issue/PR association only; it does not establish consensus or normative content. |
| DM-015 | C08 | Suggests a common location for the HTTP/HTTPS recommendation to avoid duplication. |

DM-014 retains its no-exact-episode-evidence-catalog-link status. DM-011–DM-013 and DM-015 are named in aggregate E09 as bundle members only. No aggregate membership is promoted to individual direct evidence.

## Batch 4 adjudication: DM-016–DM-020

The researcher ratified all five proposed links to C08:

| Unit | Ratified link | Interpretation |
|---|---|---|
| DM-016 | C08 | Discussion of the recommendation's location and structure. |
| DM-017 | C08 | Alternative suggestion for an implementation-limits section. |
| DM-018 | C08 | Argues for scheme-independent placement in the URI section. |
| DM-019 | C08 | Accepts the placement direction while raising a separate structural suggestion. |
| DM-020 | C08 | Characterizes the edit as normative and requests a change-history entry; this records the reviewer's position, not proof of the final change. |

All five are members of aggregate discussion evidence E09. Their ratification captures discussion-to-claim alignment only; it does not promote aggregate bundle membership to independent direct evidence. In particular, DM-020's characterization is not treated as proof of the final normative change.

## Coverage and limits

- 20 discussion units, 20 source-map rows and 20 adjudicated discourse rows.
- 20 of 20 discussion-to-claim unit mappings are researcher-ratified across four review batches.
- The accepted crosswalk contains 22 claim links. DM-002 is revised to C08 only; DM-003 and DM-012 each link to C01 and C08.
- DM-001, DM-003 and DM-012 connect to C01. Focal proposition candidates are propagated only through the existing ratified C01-to-proposition crosswalk. C08 and procedural C02 links do not create proposition lineage.
- Evidence trace remains: one issue-opening source match (E01), fifteen aggregate E09 bundle memberships, and four contributions without an exact episode evidence-catalog link.
- No proposition span, evidence row or episode claim has been edited. The HTTP-004 proposition gold remains seven records; cumulative v4 remains 46 records.
- Integrity tests for the adjudicated crosswalk are authored but not executed.

The four review batches are complete. The original candidate proposal remains preserved as review history; the separate adjudicated crosswalk and decision ledger hold the researcher-ratified mappings.
