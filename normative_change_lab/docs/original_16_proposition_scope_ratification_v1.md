# Researcher ratification of the HTTP-003 / HTTP-004 proposition scope crosswalk

**Status:** ratified 2027-01-01. This records the user's agreement with all five scope decisions after the decision set was explicitly presented for ratification.

## Decision record

The researcher accepted the five decisions in `proposition_scope_review_decisions_v1.jsonl`. The accepted classification is stored separately from the original proposal in:

- `corpus/experiments/proposition_reference_audit_v1/proposition_scope_crosswalk_v2_adjudicated.jsonl` — 16 proposition-level scope records.
- `corpus/experiments/proposition_reference_audit_v1/proposition_scope_review_decisions_v2_ratified.jsonl` — five ratified decision records.

The proposal files remain unchanged to preserve the review history. This does not revise the wording, span annotations, hashes, source offsets, or provenance of the 46 proposition records in cumulative v4.

## Ratified evaluation scope

| Episode | Focal lineage | Context/control | Evaluation treatment |
|---|---:|---:|---|
| HTTP-003 | 4 | 5 | Four stored-response/retry proposition versions form the focal requirement lineage. Four unchanged 5xx-handling propositions are paired conditional context. The separate cacheability permission is unrelated same-document context. |
| HTTP-004 | 3 | 4 | The two scheme-specific URI recommendations and generalized URI recommendation form the focal lineage. The IANA registry instruction and three attack-injection recommendations are unrelated context/control records. |
| **Total** | **7** | **9** | All 16 source-anchored propositions remain available; only their evaluation stratum is resolved. |

## Important interpretation safeguards

1. **Context is not noise.** The HTTP-003 5xx-handling sentence is necessary to interpret the following phrase “in the latter case.” It remains available for context-sensitive reconstruction, but is not scored as a separately changed requirement.
2. **Proximity is not lineage.** The cacheability permission, IANA registry instruction, and attack-injection guidance are same-document controls, not members of the selected focal change.
3. **Modality is not flattened.** The HTTP-004 focal lineage retains RECOMMENDED across its scope generalization. The IANA “Please update” instruction remains outside the focal lineage; its actor and imperative-force interpretation are context-dependent and are not silently reclassified here.
4. **No evidence is fabricated.** Five proposition rows still lack episode-level evidence IDs and source-record IDs. Their full-document commit-pinned blob anchors and exact-span provenance remain intact, but they are not assigned invented claim/evidence edges.
5. **No gold-span rewrite.** The scope crosswalk is a distinct researcher-ratified evaluation layer. The cumulative proposition gold remains 46 records: HTTP-003=9, HTTP-004=7, HTTP-006=13, HTTP-007=5, HTTP-010=12.

## Remaining benchmark work

This ratification closes the original HTTP-003/HTTP-004 focality decision. It does **not** close the larger end-to-end annotation task. The next required layer is a complete, auditable crosswalk from discussion contribution IDs and discourse relations to episode claims, focal/context proposition IDs, version states, evidence records, and immutable source locators. The five evidence/source-record gaps listed in the preceding scope audit remain visible until independently grounded records are found.

Integrity tests for the ratified crosswalk have been authored in `tests/test_proposition_scope_crosswalk_v2_adjudicated.py`; they have not been executed in this environment.
