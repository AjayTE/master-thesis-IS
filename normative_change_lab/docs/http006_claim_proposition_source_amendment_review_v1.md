# HTTP-006 claim-to-proposition/source crosswalk — intermediate-span amendment review v1

**Status:** Research proposal pending researcher ratification. The already-ratified v1 crosswalk (nine rows, 22 direct links, three contextual links) and its nine-decision ledger are not modified.

## Why this amendment is now possible

The cumulative v6 proposition reference set contains 49 HTTP-006 proposition records. The latest source-span audit added exact proposition spans across VERSION-003–VERSION-010. Those source-specific records now let us revisit a small set of claim/source alignments that previously had no proposition-span pointer.

This amendment uses only exact shared evidence IDs plus the pinned version/source metadata. The relation semantics remain `shared_episode_evidence_pointer_not_independent_evidence_claim`: a link records a common documentary pointer, not a new independent observation and not automatic semantic entailment.

## Proposed additions

| Claim | Existing direct links | Proposed additions | Direct links if accepted |
|---|---:|---:|---:|
| C05 — baseline rule | 4 | 4 | 8 |
| C06 — intermediate-to-final version history | 8 | 26 | 34 |
| C07 — normative characterization / change-note discussion | 4 | 8 | 12 |
| C09 — analyst interpretation of the documentary path | 5 | 8 | 13 |
| **Total** | **21** | **46** | **67** |

*Correction to the aggregate comparison:* the v1 source-crosswalk layer has 22 direct links across all nine claims. The table above covers the four affected rows only, whose existing subtotal is 21; if all additions are accepted, the portfolio total becomes **68 direct links**. The three contextual links remain unchanged.

### C05 — four PR-base pointers via E11

Propose the four VERSION-009 (PR-base) requirement-family spans. E11 explicitly compares the PR base with the upstream-synchronized branch head. The PR-base state preserves the general baseline rule described by C05. Do not equate VERSION-009 with the earlier pre-change parent VERSION-001, and do not add VERSION-010 to C05.

### C06 — 26 intermediate pointers

- E06 → four core spans at VERSION-003.
- E07 → four core spans plus the literal field-name anomaly at each of VERSION-004 and VERSION-005 (ten pointers total).
- E10 → four core spans at VERSION-008.
- E11 → four core spans at VERSION-009 and four at VERSION-010.

The two E07 commits remain distinct. The two E11 version contexts remain distinct. The two anomaly links are included because the claim expressly mentions the erroneous If-Modified-Since paragraph.

### C07 — eight source pointers via E09 and E10

- E09 → four core spans at VERSION-007.
- E10 → four core spans at VERSION-008.

The anomaly-only span at VERSION-007 is deliberately excluded: C07 concerns the normative characterization and change-note wording, not the field-name typo. The already-ratified RFC relationship remains contextual-only.

### C09 — eight PR comparison-state pointers via E11

Propose four core spans at VERSION-009 (PR base) and four at VERSION-010 (upstream sync). They locate the two documentary states discussed in the analyst interpretation; they do not prove the causal path from the issue author's 412 proposal.

## Deliberate non-additions

- **E08 remains unlinked** for C06 and C07. It is aggregate review-thread discussion and does not have an exact commit-specific source trace, even though a nearby review revision is represented in the episode's version context inventory.
- C01–C04 and C08 are unchanged.
- C06's E07 links are grouped under one evidence record spanning two commits; they are not ten independent evidence observations.
- The four If-Modified-Since anomaly records remain outside the five established requirement families.
- No temporal edges, adoption relations, or causal conclusions are proposed.

## Decisions requested

Four amendment decisions are pending: C05, C06, C07 and C09. Each decision proposal lists exact proposition IDs, shared evidence IDs, pinned version IDs, source locators, Git blob SHA-1, full-source SHA-256 and source-record IDs.

The v1 adjudicated crosswalk and v1 decision ledger remain frozen. If these amendments are accepted, a new adjudicated amendment layer will be produced; the original adjudicated files will remain as the historical ratification record.

**Researcher review:** please ratify or modify the four claim-row additions.