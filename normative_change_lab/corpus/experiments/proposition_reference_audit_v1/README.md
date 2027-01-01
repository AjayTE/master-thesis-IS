# Cross-case proposition reference audit v1

This folder inventories the current proposition/evidence reference coverage for HTTP-003, HTTP-004, HTTP-006, HTTP-007 and HTTP-010.

Files:
- `coverage.json`: case counts, proposition-gold coverage, diagnostic baseline, limitations and input provenance.
- `proposition_scope_crosswalk_v1.jsonl`: 16 adjudicated proposition records with provisional focal versus ancillary/contextual classifications. These classifications are not new gold labels.
- `candidate_review_queue_v1.jsonl`: five exact-text HTTP-006/HTTP-007 proposition candidates awaiting researcher ratification. All are explicitly not gold.
- `negative_control_reference_v1.json`: source-verified HTTP-010 assertion that normative grammar/BCP 14 rules remain unchanged while an informative warning is added.

The audit is linked to `docs/cross_case_proposition_reference_audit_v1.md`. The HTTP-006 calibration analysis is in `http006_proposition_adjudication_analysis_v1.md`, with its structured [proposition graph draft](http006_proposition_graph_draft_v1.json). Do not calculate a five-case end-to-end score from the 16 existing proposition records: they cover only HTTP-003 and HTTP-004, and include adjacent/context-inherited records. The seven machine-candidate seed records are not human gold.
