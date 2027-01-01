# HTTP-004 discussion-to-claim crosswalk — review proposal v1

**Status:** proposed pending researcher ratification. Prepared 2027-01-01 from the 20 source-mapped and adjudicated HTTP-004 discourse units. No existing claim, evidence, proposition, source-map, or annotation record is modified.

## Why this layer is needed

HTTP-004 has 20 non-empty discussion contributions, each with a source-map row and a researcher-adjudicated discourse annotation. The episode has eight claims and nine evidence records. The existing evidence graph contains a thread-level discussion evidence record (E09), but its notes list 15 individual contribution IDs. That is traceable source membership, not proof that each listed contribution independently supports every claim supported by E09.

This proposal makes three distinctions explicit:

1. a proposed semantic link from a contribution to an episode claim;
2. the exact source record locator for that contribution;
3. whether an episode evidence row identifies that record, and whether that is direct item-level linkage or only membership in an aggregated thread record.

## Coverage audit

| Layer | Count | Interpretation |
|---|---:|---|
| Discussion units | 20 | All text-bearing units in the HTTP-004 discourse set |
| Source-map rows | 20 | Every unit has a GitHub source locator |
| Researcher-adjudicated discourse rows | 20 | All are joined by annotation ID |
| Proposed discussion-to-claim records | 20 | All pending ratification |
| Unit with same-issue opening evidence match | 1 | DM-001 ↔ E01 |
| Units named in aggregate discussion evidence E09 | 15 | Bundle membership only; not per-unit evidence support |
| Units without an exact episode evidence-catalog link | 4 | DM-002, DM-003, DM-006 and DM-014 |

The aggregate E09 record names these source-record IDs: 467091728, 467222604, 467691777, 467715437, 467715984, 467717978, 467718472, 508666292, 515215149, 282435461, 283318678, 283410222, 527039902, 527041368 and 527738691. Those IDs map to DM-004, DM-005, DM-007–DM-013 and DM-015–DM-020. The issue opening DM-001 is separately represented by E01. The four remaining units have individual source URLs/source-map records but no exact matching evidence ID in the episode catalog. No missing evidence ID is manufactured.

## First review batch: DM-001–DM-005

| Unit | Proposed claim link | Rationale |
|---|---|---|
| DM-001 | C01 | Originating issue statement proposes moving the 8,000-octet guidance from request-line wording toward URI support in Semantics. |
| DM-002 | C01 | Clarifies whether the intended object is URI references; a scope question, not adopted text. |
| DM-003 | C01; C08 | Supplies concrete proposed HTTP/HTTPS scheme wording and is part of the documented deliberation. |
| DM-004 | C08 | Direct question about lower-case “recommended” versus uppercase RECOMMENDED. |
| DM-005 | C08 | Explains why uppercase RECOMMENDED would be a normative rather than merely editorial change. |

The full JSONL stores the exact source text, timestamps, speaker codes, source URLs/record IDs, adjudicated discourse labels, proposed link semantics, and evidence-bundle trace for every row. Claim C08 is a case-level deliberation summary; mapping a unit to it does not mean that it is standalone proof of the final document change.

## Interpretation and limits

The proposed links are not gold labels. Discourse relation_to_change is retained as annotation metadata but is not used as a substitute for claim alignment. Claims C03/C04/C05/C06/C07 are outcome, analyst-interpretation, or exact-version claims; discussion alone cannot verify the actual patch or published RFC text. Where a unit is part of deliberation but not the source of the final text, the proposal labels it as a deliberation component rather than direct textual support.

The two focal scheme-specific proposition records can be derived through the existing ratified C01-to-proposition links; no new proposition edge is independently asserted here. No unit-level focal proposition candidate is derived merely from C08. The later generalized URI proposition is anchored by the existing claim/evidence/version crosswalk, not by treating a reviewer comment as the final source.

## Artifacts

- HTTP-004_discussion_claim_crosswalk_v1_proposed.jsonl — 20 pending unit-level candidate rows.
- discussion_claim_crosswalk_candidate.schema.json — structural schema for the candidate record.
- test_http004_discussion_claim_crosswalk_v1_proposed.py — integrity tests authored but not executed.
- http004_discussion_claim_crosswalk_review_v1.md — this review note.

The review unit is a single contribution. The first approval batch is DM-001 through DM-005; later batches can be adjudicated in groups of five. Full five-case claim-to-discussion crosswalks are not complete.
