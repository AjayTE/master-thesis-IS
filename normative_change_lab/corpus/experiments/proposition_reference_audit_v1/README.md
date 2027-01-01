# Cross-case proposition reference audit v1

This folder inventories the current proposition/evidence reference coverage for HTTP-003, HTTP-004, HTTP-006, HTTP-007 and HTTP-010.

Files:
- `coverage.json`: case counts, proposition-gold coverage, diagnostic baseline, limitations and input provenance.
- `proposition_scope_crosswalk_v1.jsonl`: 16 adjudicated proposition records with provisional focal versus ancillary/contextual classifications. These classifications are not new gold labels.
- `candidate_review_queue_v1.jsonl`: seven exact-text candidates; three HTTP-006 candidates are researcher-ratified and linked to v2 proposition IDs, while four HTTP-007 contextual-force candidates remain pending.
- `negative_control_reference_v1.json`: source-verified HTTP-010 assertion that normative grammar/BCP 14 rules remain unchanged while an informative warning is added.

The audit is linked to `docs/cross_case_proposition_reference_audit_v1.md`. The cumulative [29-record adjudicated reference set v2](../../annotations/adjudicated_propositions_v2.jsonl) includes 13 researcher-ratified HTTP-006 propositions; see the [source-provenance sidecar](../../annotations/http006_adjudicated_source_provenance_v1.jsonl), [decision ledger](../../annotations/http006_researcher_decisions_v1.jsonl), and [version-relation edges](../../annotations/http006_proposition_relations_v1.jsonl). The HTTP-006 calibration analysis is in `http006_proposition_adjudication_analysis_v1.md`, with its structured [proposition graph draft](http006_proposition_graph_draft_v1.json). The cumulative v2 set contains 29 records across HTTP-003, HTTP-004 and HTTP-006; it is still not a complete five-case benchmark. The four HTTP-007 candidates and their force/list logic are documented in [the contextual-force package](http007_contextual_force_reference_v1.jsonl), [schema](../../schemas/http007_contextual_force_reference_candidate.schema.json), and [method note](../../docs/http007_contextual_force_reference_note_v1.md). The earlier rule-baseline diagnostic remains tied to the frozen v1 16-record set. Do not mix it with the v2 records. The seven machine-candidate seed records are not human gold.
