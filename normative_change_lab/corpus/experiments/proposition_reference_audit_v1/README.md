# Cross-case proposition reference audit v1

This folder inventories the current proposition/evidence reference coverage for HTTP-003, HTTP-004, HTTP-006, HTTP-007 and HTTP-010.

Files:
- `coverage.json`: case counts, proposition-gold coverage, diagnostic baseline, limitations and input provenance.
- `proposition_scope_crosswalk_v1.jsonl`: 16 adjudicated proposition records with provisional focal versus ancillary/contextual classifications. These classifications are not new gold labels.
- `candidate_review_queue_v1.jsonl`: twenty exact-text candidates; all HTTP-006, HTTP-007 and HTTP-010 candidates are researcher-ratified and linked to cumulative proposition references.
- `negative_control_reference_v1.json`: source-verified HTTP-010 assertion that normative grammar/BCP 14 rules remain unchanged while an informative warning is added.

The audit is linked to `docs/cross_case_proposition_reference_audit_v1.md`. The cumulative [46-record adjudicated reference set v4](../../annotations/adjudicated_propositions_v3.jsonl) includes 13 researcher-ratified HTTP-006 propositions; see the [source-provenance sidecar](../../annotations/http006_adjudicated_source_provenance_v1.jsonl), [decision ledger](../../annotations/http006_researcher_decisions_v1.jsonl), and [version-relation edges](../../annotations/http006_proposition_relations_v1.jsonl). The HTTP-006 calibration analysis is in `http006_proposition_adjudication_analysis_v1.md`, with its structured [proposition graph draft](http006_proposition_graph_draft_v1.json). The cumulative v4 set contains 46 records across all five selected episodes, including 12 HTTP-010 unchanged-rule propositions across three families and four versions; it is still not a complete five-case benchmark because full claim-to-proposition-to-source crosswalks remain outstanding. The five researcher-ratified HTTP-007 candidates and their force/list logic (including the RFC 7234 predecessor checkpoint) are documented in [the contextual-force package](http007_contextual_force_reference_v1.jsonl), [RFC 7234 predecessor context](../episodes/HTTP-007/published_standard_contexts_v1.jsonl), [schema](../../../schemas/http007_contextual_force_reference_candidate.schema.json), [method note](../../../docs/http007_contextual_force_reference_note_v1.md), and [integrity tests](../../../tests/test_http007_contextual_force_reference_v1.py). The earlier rule-baseline diagnostic remains tied to the frozen v1 16-record set. Do not mix it with v2 or v3 records. The seven machine-candidate seed records are not human gold. The v3 manifest, HTTP-007 provenance, relation edges and decision ledger document the current partial reference set.


The [v3 manifest](../../annotations/adjudicated_proposition_reference_set_v3_manifest.json), [HTTP-007 provenance](../../annotations/http007_adjudicated_source_provenance_v1.jsonl), [HTTP-007 relation edges](../../annotations/http007_proposition_relations_v1.jsonl), and [HTTP-007 researcher decisions](../../annotations/http007_researcher_decisions_v1.jsonl) record the five newly ratified contextual-force propositions.


The [HTTP-010 proposition-reference review brief](../../docs/http010_proposition_reference_review_v1.md) records the twelve researcher-ratified unchanged-rule propositions across three requirement families and four versions. The [four-version grammar/BCP 14 comparison](http010_document_comparison_v1.jsonl) is separate from the [informative documentary-change sequence](http010_documentary_change_v1.jsonl). The four exact source context rows are in `corpus/episodes/HTTP-010/http010_versioned_requirement_contexts_v1.jsonl`. The twelve HTTP-010 records are included in cumulative v4; the grammar and informative warning remain separate non-proposition reference layers.


HTTP-010 adjudication outputs: [12 proposition records](../../annotations/adjudicated_propositions_v4.jsonl), [source provenance](../../annotations/http010_adjudicated_source_provenance_v1.jsonl), [nine temporal edges](../../annotations/http010_proposition_relations_v1.jsonl), [five researcher decisions](../../annotations/http010_researcher_decisions_v1.jsonl), and the [v4 manifest](../../annotations/adjudicated_proposition_reference_set_v4_manifest.json).


## Original HTTP-003 / HTTP-004 scope review and ratification

A source-anchored [v2 proposition scope crosswalk proposal](proposition_scope_crosswalk_v2_proposed.jsonl) now separates seven proposed focal propositions from nine contextual/control propositions. The main refinement is in HTTP-003: four stored-response/retry sentence versions are focal; their four unchanged 5xx-handling antecedent sentences are necessary context; the separate cacheability permission is unrelated same-document context. HTTP-004 retains three focal URI-length lineage propositions and four unrelated context/control propositions.

The five decisions have been researcher-ratified. The accepted [16-row scope crosswalk](proposition_scope_crosswalk_v2_adjudicated.jsonl) and [ratified decision ledger](proposition_scope_review_decisions_v2_ratified.jsonl) preserve the 7-focal/9-context split. The original proposal and pending-state decision ledger remain unchanged as review history. The [scope audit note](../../docs/original_16_proposition_scope_audit_v1.md) explains the claim/evidence mapping, immutable source anchors, the five unsupported episode-level evidence/source-record links, and the distinction between curated excerpt coverage and full-document source provenance. The cumulative v4 proposition gold (46 records) and original v1 crosswalk are unchanged; scope labels are maintained in a separate adjudicated layer. The new [integrity tests](../../tests/test_proposition_scope_crosswalk_v2_proposed.py) are authored but not executed.


The scope ratification and its integrity tests are documented in [the ratification note](../../docs/original_16_proposition_scope_ratification_v1.md). Tests are authored but not executed.


## HTTP-004 discussion-to-claim crosswalk

The 20-row candidate proposal (`HTTP-004_discussion_claim_crosswalk_v1_proposed.jsonl`) and separate adjudicated crosswalk (`HTTP-004_discussion_claim_crosswalk_v1_adjudicated.jsonl`) preserve proposal history and researcher-ratified decisions respectively. All 20 discussion contributions have now been reviewed and ratified in four batches. The accepted crosswalk contains 22 claim links; DM-002 was revised to C08 only. The decision ledger contains 20 researcher-ratified decision records.

The evidence trace remains conservative: DM-001 matches issue-opening evidence E01; fifteen contributions are listed as members of aggregate discussion evidence E09 (membership only, not unit-level direct support); DM-002, DM-003, DM-006 and DM-014 have no exact episode evidence-catalog link. No missing evidence IDs are manufactured. Discussion-to-claim alignment is not treated as direct evidential support, and C08 deliberation links do not create proposition lineage. Existing proposition gold remains seven HTTP-004 records and 46 cumulative records across the five cases.

See the complete [review and adjudication note](../../docs/http004_discussion_claim_crosswalk_review_v1.md). Integrity tests for the adjudicated crosswalk are authored but not executed.


## HTTP-004 proposition lineage proposal

A source-grounded HTTP-004 proposition-lineage proposal is now available in [the review note](../../docs/http004_proposition_lineage_review_v1.md). It adds six pending snapshots (the RFC 7230 predecessor, four later commit checkpoints and the RFC 9110 published outcome) and proposes nine temporal relations while reusing the three existing focal v4 proposition records. The RFC 7230 predecessor already uses uppercase RECOMMENDED; the principal change is the shift from request-line lengths to scheme-specific URI recommendations and then to a scheme-independent URI recommendation for protocol elements. The PR base commit is retained as a comparison state, not misrepresented as the earliest chronological state. The proposal is preserved as review history; subsequent ratification and the draft-19 amendment are documented below. No proposition gold or episode evidence has been changed.

### HTTP-004 proposition-lineage batch 1 ratification

The first five lineage edges are now researcher-ratified in a distinct adjudicated layer: [five accepted temporal relations](http004_proposition_lineage_relations_v1_adjudicated.jsonl), [five-decision ledger](http004_proposition_lineage_decisions_v1.jsonl), and [ratification note](../../docs/http004_proposition_lineage_ratification_v1.md). The [original nine-edge proposal](http004_proposition_lineage_relations_v1_proposed.jsonl) remains unchanged as review history. LREL-006–008 were later ratified; LREL-009 was superseded by the draft-19 checkpoint chain. This adjudication does not modify the 46-record v4 proposition set or proposition spans. Integrity tests are authored but not executed.

### HTTP-004 proposition-lineage batch 2 and draft-19 amendment

Three further relations (LREL-006–008) have been researcher-ratified. The direct LREL-009 edge from the PR merge to RFC 9110 is superseded, not accepted, because an official intermediate checkpoint was verified: [draft-ietf-httpbis-semantics-19, §4.1](https://datatracker.ietf.org/doc/draft-ietf-httpbis-semantics/19/#section-4.1), dated 10 September 2021. Its recommendation text matches RFC 9110 §2.3. The active [seven-node candidate sequence](http004_proposition_lineage_candidates_v2_proposed.jsonl) now adds that draft between the PR merge and published RFC. The two replacement relations (LREL-010 and LREL-011) were subsequently researcher-ratified; the amendment proposal is preserved as review history and the adjudicated edges and amendment decisions are separately recorded. See the [batch 2 ratification and amendment note](../../docs/http004_proposition_lineage_batch2_ratification_v1.md). The original v1 candidate and relation proposals are preserved as review history. The v4 proposition gold remains at 46 records. Integrity tests are authored but not executed.

### HTTP-004 proposition-lineage amendment: final ratification

Both replacement edges via draft-19 have now been researcher-ratified: LREL-010 (PR merge → draft-19 §4.1) and LREL-011 (draft-19 §4.1 → RFC 9110 §2.3). The adjudicated edge set now contains ten accepted relations (LREL-001–008 and LREL-010–011); LREL-009 remains superseded, and no active lineage relation is pending. See the [amendment decision ledger](http004_proposition_lineage_amendment1_decisions_v1.jsonl), [adjudicated lineage relations](http004_proposition_lineage_relations_v1_adjudicated.jsonl), and [final amendment ratification note](../../docs/http004_proposition_lineage_batch2_ratification_v1.md). The [amendment proposal](http004_proposition_lineage_relations_v2_amendment_proposed.jsonl) is preserved unchanged as review history. This does not change the 46-row v4 proposition reference set. The integrity test was updated but not executed.

