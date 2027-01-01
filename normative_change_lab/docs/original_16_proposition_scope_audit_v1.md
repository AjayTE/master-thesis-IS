# Original HTTP-003 / HTTP-004 proposition scope audit — proposal v1

**Status:** analytical proposal prepared 2027-01-01; five scope decisions remain pending explicit researcher ratification. This audit does not modify the 16 adjudicated proposition spans or the cumulative v4 gold set.

## Purpose

The earlier scope crosswalk v1 labelled 11 of the 16 HTTP-003/HTTP-004 propositions focal and five adjacent/contextual. Those labels were analyst classifications, not ratified reference labels. Reviewing the proposition text against the selected change descriptions, episode claims/evidence, source-span provenance and version snapshots suggests that the initial split over-includes unchanged context in HTTP-003.

The proposed crosswalk is `corpus/experiments/proposition_reference_audit_v1/proposition_scope_crosswalk_v2_proposed.jsonl`. Five decisions are listed in `proposition_scope_review_decisions_v1.jsonl`. Both are deliberately marked pending researcher ratification.

## Proposed scope split

| Case | Focal propositions | Context/control propositions | Proposed interpretation |
|---|---:|---:|---|
| HTTP-003 | 4 | 5 | Four versions of the stored-response/retry sentence are focal; the unchanged 5xx-handling sentence is necessary conditional context, and one cache-storage sentence is unrelated context. |
| HTTP-004 | 3 | 4 | Two initial HTTP(S)-specific recommendations and the generalized URI recommendation form the focal lineage; the IANA registry instruction and three attack-injection recommendations are unrelated context. |
| **Total** | **7** | **9** | All 16 source propositions remain in the adjudicated span set. |

### HTTP-003

The selected change record describes a MAY-to-prose/modal-surface change and an expanded action space: in the "latter case", a cache may send a previously stored response and, in later versions, may retry validation. The first sentence—what a cache can do after receiving a 5xx response while validating—is the antecedent that defines the "latter case". It remains the same across the four sampled version checkpoints. The changed proposition is therefore the following stored-response/retry sentence, not both sentences indiscriminately.

The proposed focal nodes are:

- `HTTP-003-PROP-bb3b51ed7ad9689f7e69` — pre-change MAY baseline;
- `HTTP-003-PROP-0a3f994fe34424d00a6f` — initial lower-case can plus retry;
- `HTTP-003-PROP-310c1475d8c6eef8b0eb` — intermediate merge state with MAY retained alongside retry/constraints;
- `HTTP-003-PROP-1d9a46c5b2823070ad53` — final selected draft wording with can, constraints and retry.

Their four paired 5xx-handling propositions are retained as necessary context:

- `HTTP-003-PROP-460406779f2804f2833e`;
- `HTTP-003-PROP-86c4acf9193ec661d892`;
- `HTTP-003-PROP-e383eba8204c2d830c19`;
- `HTTP-003-PROP-220981d5f9aa705a101b`.

They are explicitly linked to the corresponding stored-response proposition via `proposed_context_for_proposition_ids`, not counted as independent focal changes. `HTTP-003-PROP-57fde11878ca3553a5cb` is a separate response.cacheability permission and remains an unrelated same-document context/control.

### HTTP-004

The focal lineage is narrower and unchanged from the earlier proposal:

- `HTTP-004-PROP-98efc3e3c78113abc489` — HTTP-scheme recommendation;
- `HTTP-004-PROP-dbd441085404e941f80c` — HTTPS-scheme recommendation;
- `HTTP-004-PROP-e862c18618b42a260fa5` — generalized URI recommendation for protocol elements.

The adjacent records remain outside this lineage:

- `HTTP-004-PROP-d9075c4df6d62fbc607b` — an IANA Media Types registry instruction. Its actor is context-inferred and its “Please update” wording should not be pooled as an ordinary BCP 14 obligation without further force analysis.
- `HTTP-004-PROP-7783be8876a8c5421d4b`, `HTTP-004-PROP-e7bc4a1941cd7da3b4af`, and `HTTP-004-PROP-bb802417e90a0d55fe5f` — “ought to” guidance in the attack-injection security-considerations section, not in the URI recommendation lineage.

## Claim, evidence and source audit

The v2 proposed crosswalk maps the seven proposed focal propositions to the episode's direct claims and evidence. It does not create direct claim links for context-only propositions merely because they occur nearby in the same document.

The five existing records without episode-level `evidence_ids` and `source_record_ids` are:

1. `HTTP-003-PROP-57fde11878ca3553a5cb`;
2. `HTTP-004-PROP-d9075c4df6d62fbc607b`;
3. `HTTP-004-PROP-7783be8876a8c5421d4b`;
4. `HTTP-004-PROP-e7bc4a1941cd7da3b4af`;
5. `HTTP-004-PROP-bb802417e90a0d55fe5f`.

No source record IDs or evidence IDs have been invented for these rows. Instead, the crosswalk now links each of the 16 propositions to its immutable source document URI, full-document SHA-256, Git blob SHA-1, line locator, Unicode-codepoint offsets, exact proposition-surface SHA-256 and source-provenance candidate ID.

All 16 propositions have a commit-pinned full-document blob anchor and an exact-span provenance record. Eleven target spans also fall within the curated version-context excerpts. Five do not: the excerpts were designed to capture the focal section, not every unrelated passage in the full document. For those five, the full commit-pinned document and span-provenance sidecar remain the source anchor; the crosswalk does not claim that the narrower excerpt itself contains the passage.

Four HTTP-003 context propositions carry legacy evidence pointers inherited from the focal passage. They remain unchanged in the gold records but are explicitly marked as non-direct for the unchanged 5xx context clause. Seven focal proposition rows have direct evidence and claim alignment in the proposed crosswalk. The five context propositions without source/evidence catalog entries remain visibly unlinked at that layer.

## Annotation and evaluation cautions

The scope audit does not alter span adjudication or turn researcher reconstruction into independent annotation. Existing A/B span agreement is reported only where the provenance sidecar records it. The HTTP-003 single-annotator/source-corrected spans and HTTP-004 researcher-reconstructed contextual spans retain their individual provenance method labels.

The proposed 7/9 split is intended to define a cleaner evaluation stratum for the selected change; it is not a population estimate, and it does not mean that contextual propositions are unimportant. The four 5xx antecedent propositions are particularly useful context tests. The three attack-injection recommendations and IANA instruction are useful same-document distractors.

## Files and status

- `proposition_scope_crosswalk_v1.jsonl` — earlier provisional 11/5 analyst split, preserved unchanged.
- `proposition_scope_crosswalk_v2_proposed.jsonl` — 16-row source-anchored replacement proposal.
- `proposition_scope_review_decisions_v1.jsonl` — five explicit decisions, all pending researcher ratification.
- `tests/test_proposition_scope_crosswalk_v2_proposed.py` — structural and provenance integrity tests, authored but not executed.
- `adjudicated_propositions_v4.jsonl` — unchanged 46-record cumulative gold set.

The full claim-to-discussion-unit crosswalk has not yet been completed. This proposal establishes proposition-to-claim/evidence/version/source links where supported; discussion contribution identifiers and discourse-relation edges remain a separate required layer before end-to-end reconstruction scoring.
