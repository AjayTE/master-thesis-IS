# Adjudicated normative proposition references

## Versioned reference files

- `adjudicated_propositions_v1.jsonl`: frozen original 16-record pilot reference layer (HTTP-003 and HTTP-004).
- `adjudicated_propositions_v2.jsonl`: cumulative reference set, containing the unchanged 16 v1 records plus 13 researcher-ratified HTTP-006 version-specific propositions (29 records total).
- `adjudicated_proposition_span_provenance_v1.jsonl`: exact span/provenance sidecar for the original 16 v1 propositions.
- `http006_adjudicated_source_provenance_v1.jsonl`: new source provenance for the 13 HTTP-006 propositions, including exact raw-RFCXML code-point offsets, line ranges, Git blob SHA-1, full-source SHA-256, exact version-context offsets, and the published RFC Editor reference.
- `adjudicated_proposition_reference_set_v2_manifest.json`: counts, lineage, hashes and source-file manifest.
- `http006_proposition_relations_v1.jsonl`: explicit version- and family-level alignment edges.
- `http006_researcher_decisions_v1.jsonl`: six recorded researcher decisions.
- `http006_discourse_proposal_nodes_v1.jsonl`: discussion proposals kept separate from normative document propositions.
- `http006_source_anomalies_v1.jsonl`: the intermediate If-Modified-Since field-name mismatch, preserved as source anomaly and excluded from focal If-Unmodified-Since gold.
- `../experiments/proposition_reference_audit_v1/http006_proposition_graph_draft_v1.json`: integrated analytical graph.

## HTTP-006 reference composition

The 13 new HTTP-006 records comprise five families:
- three version-specific MUST-evaluate propositions: baseline, temporary unsafe-method-only variant, final PR merge;
- three focal MUST-NOT-perform propositions at those same version checkpoints;
- three MUST-respond-with-412-or-qualifying-2xx propositions;
- three nested MUST-NOT-send-validator propositions;
- one published RFC 9110 MUST-ignore proposition for the no-modification-date case.

The three originally queued focal candidates have been researcher-ratified and are linked to proposition IDs in the review queue. The three companion requirement families are separately represented and are context-linked to the focal prohibition. All 13 are researcher-led, AI-assisted source adjudications; this is not independent span annotation and no inter-annotator agreement is claimed for these propositions.

The PR-merge and published RFC propositions are separate version-specific records. Their edge is `substantively_aligned_non_verbatim_explicit_outcome`. The baseline-to-merge focal edge is researcher-approved as `condition_explicitation_and_applicability_specification`, not unqualified scope narrowing.

## Integrity and evaluation cautions

The original v1 files remain unchanged. The earlier 16-proposition rule-baseline diagnostic still refers only to the frozen v1 set and is not recalculated against v2. HTTP-007 and HTTP-010 do not yet have researcher-ratified proposition references; therefore the 29-row cumulative set is not a complete five-case benchmark. The seven machine-candidate extraction seeds remain separate and are not gold.

The published-standard sentence is verified against the RFC Editor HTML rendering (RFC 9110 §13.1.4). It has a stable section URL and exact surface hash, but it does not have commit-pinned source offsets or a local raw-HTML SHA-256. Do not describe it as commit-pinned RFCXML.


## Latest cumulative reference snapshot — v6

- `adjudicated_propositions_v6.jsonl`: 82 researcher-ratified proposition references across HTTP-003, HTTP-004, HTTP-006, HTTP-007 and HTTP-010. It preserves v5 as an immutable predecessor and adds the 16 newly ratified HTTP-006 intermediate spans.
- `adjudicated_proposition_reference_set_v6_manifest.json`: cumulative case counts and provenance inventory.
- `http006_intermediate_span_provenance_v2_adjudicated.jsonl`: 36 exact source-provenance rows for all ratified intermediate spans across VERSION-003–VERSION-010. All eight pinned sources have matching Git blob SHA-1 checks and exact source, paragraph and section alignments.

All nine HTTP-006 intermediate-span decisions are researcher-ratified. The four literal If-Modified-Since anomaly occurrences remain outside the five established requirement families; span acceptance does not create temporal lineage or causal adoption. The v1 proposal files and v5 cumulative snapshot remain unchanged. The reference set is still a partial purposive reference set, not a complete five-case benchmark.
