# HTTP-004 proposition lineage — batch 2 ratification and amendment

**Decision date:** 2027-01-01  
**Status:** LREL-006–008 and LREL-010–011 researcher-ratified; LREL-009 superseded; no active lineage relation remains pending.

## Decisions recorded

| Relation | Decision | Reason |
|---|---|---|
| LREL-006 | **Ratified** | The 30 September 2019 change-note commit adds a Changes entry while the focal recommendation stays unchanged. |
| LREL-007 | **Ratified** | The 29 October 2019 final PR head preserves the recommendation despite unrelated surrounding-section edits. |
| LREL-008 | **Ratified** | The final PR head and PR merge result have the same target-section Git blob SHA, `6ce72f2bc17c9e626d8910991a56f1c9e590b1e0`. |
| LREL-009 | **Superseded, not ratified** | The direct PR-merge-to-RFC edge skips a source-verified intermediate Internet-Draft. |

The user approved the revised approach: add `draft-ietf-httpbis-semantics-19` as an intermediate checkpoint, then separate continuity into two links. The original LREL-009 remains in the v1 proposal file as review history. It is not included in the adjudicated relation layer.

## New intermediate source checkpoint

The official IETF Datatracker version page identifies `draft-ietf-httpbis-semantics-19` as an older version of the document that was ultimately published as RFC 9110. Its title page is dated **10 September 2021**; Datatracker metadata reports the latest revision as **12 September 2021**. Section 4.1 contains the same focal sentence:

> It is RECOMMENDED that all senders and recipients support, at a minimum, URIs with lengths of 8000 octets in protocol elements.

The sentence preserves the actor, action, uppercase BCP 14 recommendation force, URI object and protocol-elements scope that appear in RFC 9110 §2.3. The text is verified in the official [IETF Datatracker version 19](https://datatracker.ietf.org/doc/draft-ietf-httpbis-semantics/19/#section-4.1), at rendered text lines 1292–1296. Datatracker's version metadata states that this older draft was ultimately published as [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html#section-2.3).

The draft is stored as an external source candidate with a section-level locator. No raw character offsets, full-document digest, Git blob, or episode evidence ID is claimed. The candidate is not added to proposition v4.

## Replacement chain proposed for review

| Relation | From → to | Interpretation |
|---|---|---|
| LREL-010 | PR merge result → draft-ietf-httpbis-semantics-19 §4.1 | Recommendation retained in the intermediate Internet-Draft. |
| LREL-011 | draft-ietf-httpbis-semantics-19 §4.1 → RFC 9110 §2.3 | Same recommendation carried into the published standard. |

The user explicitly ratified both replacement relations. The decisions and adjudicated edges are now recorded in separate machine-readable files; the proposal remains unchanged as review history.

## Resulting status

- LREL-001–008: eight researcher-ratified temporal lineage relations.
- LREL-009: superseded by the refined checkpoint chain; not accepted as an edge.
- LREL-010–011: two researcher-ratified replacement relations.
- The original nine-edge v1 proposal remains immutable review history.
- The active candidate sequence now has seven source snapshots, including draft-19 and RFC 9110 at the final two positions.
- The cumulative 46-record proposition reference set, its proposition spans, and the HTTP-004 discussion-to-claim crosswalk remain unchanged.
- The HTTP-004 change record remains `published_with_lineage_pending` pending final relation review and reconciliation.

## Artifacts

- `http004_proposition_lineage_candidates_v2_proposed.jsonl`
- `http004_proposition_lineage_relations_v2_amendment_proposed.jsonl`
- `http004_proposition_lineage_draft19_source_provenance_v1.jsonl`
- `http004_proposition_lineage_relations_v1_adjudicated.jsonl` (now eight ratified relations)
- `http004_proposition_lineage_batch2_decisions_v1.jsonl`
- `http004_proposition_lineage_amendment1_decisions_v1.jsonl`
- `test_http004_proposition_lineage_batch2_amendment.py`

Integrity tests are authored but not executed.

## Final amendment ratification — draft-19 bridge accepted

**Decision:** Both replacement edges were explicitly researcher-ratified on 1 January 2027.

| Relation | Accepted interpretation |
|---|---|
| LREL-010 | The generalized 8,000-octet URI recommendation is retained from the PR merge into draft-ietf-httpbis-semantics-19 §4.1. |
| LREL-011 | The same recommendation in draft-19 §4.1 is carried into published RFC 9110 §2.3. |

The two decisions are recorded in `http004_proposition_lineage_amendment1_decisions_v1.jsonl`. Both edges have been appended to the adjudicated relation layer. The amendment proposal file remains unchanged as the proposed version submitted for review. LREL-009 remains superseded and is not included in the adjudicated relation layer.

## Final active-lineage status

- LREL-001–008, LREL-010 and LREL-011: **ten researcher-ratified temporal lineage relations**.
- LREL-009: superseded; not a current lineage edge.
- Pending active lineage relations: **zero**.
- The seven-node active candidate sequence includes RFC 7230 predecessor context, the draft commit checkpoints, draft-19 and RFC 9110.
- The cumulative proposition reference set remains at 46 records. No proposition spans were altered, and draft-19 remains a lineage candidate/source checkpoint rather than a new v4 proposition-span row.
- The broader five-case benchmark remains partial pending complete claim-to-discussion-to-proposition-to-version-to-source crosswalks.

The amendment decision schema and the batch-2 integrity test were updated to cover the ratified edges. Tests remain authored but not executed.

