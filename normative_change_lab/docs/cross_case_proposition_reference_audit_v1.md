# Cross-case proposition and evidence-link reference audit v1

**Analysis ID:** `CROSS-CASE-PROPOSITION-REFERENCE-AUDIT-V1`  
**Status:** 66-record cumulative v5 adjudicated proposition reference set; HTTP-006 intermediate-span batch 1 ratified, batch 2 pending.
**Portfolio:** five HTTP Core cases, 37 claims, 49 evidence records, 39 exact version contexts.

## 1. Why this audit comes before the next experiment

The flagship question asks whether a computational framework can reconstruct how normative requirements evolve across distributed discussion and document histories. The discourse annotation work is now complete, but those 114 discourse labels are not a substitute for versioned normative-proposition references or evidence-chain references.

This audit therefore separates four things that were previously easy to conflate:

1. **Source-verified version contexts:** exact commit-pinned document excerpts and locators.
2. **Case-level claims and evidence:** claims about proposals, discussions, document deltas and final standards, each linked to evidence records.
3. **Adjudicated proposition spans:** exact proposition records with provenance and researcher ratification.
4. **Machine-candidate extraction seeds:** useful development fixtures that are explicitly not human gold.

## 2. Five-case coverage inventory

| Episode | Claims | Evidence | Exact version contexts | Proposition gold now | Main reference role |
|---|---:|---:|---:|---:|---|
| HTTP-003 | 7 | 12 | 9 | 9 records (8 provisionally focal) | Non-monotonic `MAY → can → MAY → can` trajectory; semantic force of lowercase `can` unresolved |
| HTTP-004 | 8 | 9 | 8 | 7 records (3 provisionally focal) | `RECOMMENDED` retained while URI recommendation scope generalises |
| HTTP-006 | 9 | 13 | 11 | 13 (4 focal states + 9 companion states) | Applicability condition and explicit no-modification-date outcome |
| HTTP-007 | 8 | 8 | 3 | 0 | Status-code-understanding requirement narrowed by a conditional list item |
| HTTP-010 | 5 | 7 | 3 | 0 | Negative control: informative warning added, focal grammar and BCP 14 rules unchanged |
| **Total** | **37** | **49** | **34** | **29** | Five contrasting case roles |

There are four explicit change records (HTTP-003/004/006/007). HTTP-010 has no `changes.json` record because its role is a negative control; its claims explicitly record a zero focal normative-rule delta and a positive informative-documentary delta. The negative-control reference is now made explicit in `negative_control_reference_v1.json`.

## 3. What the existing 16 proposition references actually cover

The frozen v1 adjudicated file contains 16 versioned proposition records from HTTP-003 and HTTP-004. The cumulative v2 file preserves those 16 records unchanged and adds 13 researcher-ratified HTTP-006 propositions (29 total). All 16 have span-provenance sidecars and exact-match alignment to pinned raw RFCXML. A provisional case-focus audit separates them into:

- **11 focal propositions:** eight from the HTTP-003 cache-validation passage across four version checkpoints, and three from the HTTP-004 URI-length recommendation (HTTP, HTTPS, and the general URI-in-protocol-elements formulation).
- **Five adjacent/control propositions:** one general cache-storage permission in HTTP-003, one IANA registry instruction in HTTP-004, and three security-considerations recommendations reconstructed from surrounding context in HTTP-004.

This focality split is an audit classification, not a new gold label. It is stored as a provisional crosswalk in `proposition_scope_crosswalk_v1.jsonl` for researcher confirmation.

The 16 records have different provenance routes: some were selected independently by both span annotators, some had one annotator's span combined with an adjudicated passage-positive label, one was reconstructed by the researcher from inherited context, and one involved coordinated span recombination. These routes must remain visible. In particular, three context-inherited propositions have no direct annotator-span evidence.

**Evidence-link completeness is uneven.** The 11 provisionally focal proposition records have both episode evidence IDs and canonical source-record IDs. The five adjacent/contextual records have empty `evidence_ids` and `source_record_ids`, despite their exact span provenance. They can support extraction/control analyses, but they are not yet evidence-chain-complete references.

## 4. How to interpret the existing baseline

The current proposition-level rule baseline has 16 adjudicated propositions, 12 system candidates, 11 exact matches, one false positive and five false negatives (precision 91.7%, recall 68.8%, F1 78.6%). Normative-force accuracy on matched spans is only 36.4%.

These figures are a small purposive development diagnostic across HTTP-003 and HTTP-004, not a result for the five-case portfolio. The gold mix includes adjacent/contextual propositions; the HTTP-003 examples also include successive versions of the same evolving text. The next comparison must therefore report focal versus ancillary/context-inherited performance and episode-level results separately.

The seven-row `normative_propositions.jsonl` file is a separate machine-candidate seed fixture (four HTTP-003 and three HTTP-004 records). It is not gold, has no negative controls, and must not be counted as seven more adjudicated references.

## 5. New exact-text review queue

The review queue contains five source-grounded candidates:

| Candidate | Episode | Comparison role | Why it matters |
|---|---|---|---|
| HTTP-006-REF-CAND-001 | HTTP-006 | Pre-change prohibition | **Ratified:** `HTTP-006-PROP-PROHIBITION-V000` |
| HTTP-006-REF-CAND-002 | HTTP-006 | PR merge prohibition | **Ratified:** `HTTP-006-PROP-PROHIBITION-V010` |
| HTTP-006-REF-CAND-003 | HTTP-006 | Published-standard outcome | **Ratified:** `HTTP-006-PROP-NODATE-RFC9110` |
| HTTP-007-REF-CAND-001 | HTTP-007 | PR base | General status-understanding condition under inherited MUST-NOT |
| HTTP-007-REF-CAND-002 | HTTP-007 | PR head | Conditional must-understand / 206 / 304 condition |
| HTTP-007-REF-CAND-003 | HTTP-007 | Merge result | Separate version checkpoint; same focal section blob as PR head |
| HTTP-007-REF-CAND-004 | HTTP-007 | RFC 9111 §3 | Published focal condition; disjunct order reversed, other list terms refined |

Each queue record preserves the exact source span, commit/version locator, blob SHA where available, evidence IDs, proposed semantic structure, and specific adjudication questions. The five HTTP-007 items retain the exact list-item span separately from the enclosing `MUST-NOT` paragraph and the complete seven-item list. The local bullet has no standalone modal token: it inherits prohibition force from the list-opening paragraph. The top-level `unless` conditions are modelled as a conjunction, while the final freshness/cacheability item contains a nested disjunction.

The three HTTP-006 candidates have now been researcher-ratified and incorporated into the cumulative v2 proposition file. All five HTTP-007 candidates remain `pending_researcher_review_not_gold`; they cover the PR base, PR head, merge result and published RFC 9111 §3, and deliberately remain outside adjudicated gold.

## 6. HTTP-006 proposition adjudication and lineage

The researcher ratified all five HTTP-006 methodological decisions. The new cumulative v2 reference file adds **13 source-specific proposition records** across five families:

| Family | Records | What is retained |
|---|---:|---|
| MUST evaluate the condition | 3 | Baseline, temporary unsafe-method-only variant, final PR merge |
| MUST NOT perform the method | 3 | Baseline, initial PR patch, final PR merge |
| MUST respond with 412 or qualifying 2xx | 3 | Same three source checkpoints |
| MUST NOT send validator | 3 | Same three source checkpoints |
| Published no-date MUST-ignore | 1 | Separate RFC 9110 §13.1.4 formulation |

The nine companion propositions are represented separately and linked to the focal requirement; they are not counted as nine additional independent focal changes. Nine version/family relation edges capture the temporary unsafe-method restriction and retraction, the focal condition explicitisation, companion-clause continuity and the PR-to-RFC non-verbatim relationship.

The intermediate sentence that literally says **If-Modified-Since** inside the If-Unmodified-Since section is preserved as the single source anomaly in `http006_source_anomalies_v1.jsonl`, with exact commit-pinned source text and offsets. It is not treated as a valid If-Unmodified-Since proposition. The later deletion of that paragraph is recorded separately as a source-verified document-revision event, not as another anomaly. The four discussion positions are retained separately in `http006_discourse_proposal_nodes_v1.jsonl`; the issue author's 412 proposal and the March 20 “can ignore” proposal are not counted as normative document propositions.

The baseline-to-merge focal relationship is researcher-approved as `condition_explicitation_and_applicability_specification`, not unqualified scope narrowing. The PR merge and RFC sentence are separate proposition records linked as `substantively_aligned_non_verbatim_explicit_outcome`.

The new provenance sidecar records exact proposition and paragraph spans, Unicode code-point offsets, line ranges, immutable Git blob SHA-1 and full-source SHA-256 for the draft versions. The published RFC sentence is linked to the RFC Editor's published HTML section; it is not misrepresented as commit-pinned RFCXML. These proposition references were adjudicated by researcher-led, AI-assisted source review; no independent second span annotation or inter-annotator agreement is claimed.
## 7. HTTP-007 inherited-force logical representation (candidate, not gold)

HTTP-007 tests a different inference problem from HTTP-006. The target status-understanding bullet has no local `MUST`/`MUST NOT` token. Its deontic force is inherited from the preceding paragraph, which says that a cache `MUST-NOT` store a response unless the listed conditions are satisfied.

The reference representation therefore separates three spans: (1) the exact focal list item; (2) the enclosing paragraph that supplies prohibition force; and (3) the complete seven-item list needed to interpret the rule. The draft candidate records retain all three, along with exact raw-RFCXML offsets, line ranges, Git blob SHA-1 and full-source SHA-256 for the three commit-pinned versions.

The list logic is represented as:

`MUST-NOT store(response) UNLESS C1 AND C2 AND C3 AND C4 AND C5 AND C6 AND C7`

Here, C1–C6 are the other storage conditions plus the focal C3, and C7 is itself an OR over alternative freshness/cacheability grounds. The focal C3 trajectory is:

| Version | C3 status-understanding condition |
|---|---|
| PR base | Cache understands the response status code (general precondition) |
| PR head | `(must-understand present OR status = 206 OR status = 304) IMPLIES understands` |
| Merge result | Same focal expression as PR head; separate version checkpoint |
| RFC 9111 §3 | `(status = 206 OR status = 304 OR must-understand present) IMPLIES understands` |

The published RFC reverses the order of the disjuncts but preserves the focal trigger logic. Other terms in the complete storage list are refined between the PR draft and RFC 9111 (including the shared-cache private-directive condition and the freshness alternatives), so we do **not** claim the entire storage rule is verbatim identical. RFC 9111 also notes that a cache extension can override any listed requirement; this is stored as a separate contextual qualifier.

All five HTTP-007 records have been ratified; see the adjudicated proposition records, source-provenance sidecar, decision ledger and relation edges. The source-grounded candidate package is [`http007_contextual_force_reference_v1.jsonl`](../corpus/experiments/proposition_reference_audit_v1/http007_contextual_force_reference_v1.jsonl), with its [schema](../schemas/http007_contextual_force_reference_candidate.schema.json), [integrity tests](../tests/test_http007_contextual_force_reference_v1.py) and [method note](http007_contextual_force_reference_note_v1.md).
## 8. Negative-control reference: HTTP-010

HTTP-010 now has an explicit machine-readable reference specification:

- The `WWW-Authenticate = #challenge` grammar is unchanged in PR base, head and merge.
- The server `MUST`, server `MAY`, and proxy `MUST NOT` requirements are unchanged.
- The informative interoperability warning is added in the head and retained in the merge and RFC 9110.
- Expected output: **no focal normative-rule delta; an informative/documentary delta is present.**

This is a necessary false-positive test. A framework must not classify every new sentence or Changes-section entry as a new normative requirement.

## 9. Repository consistency repair

The HTTP-006 `episode.json` still described its 16-unit annotation batch as pending even though the A/B submissions, first-pass agreement report and researcher-adjudicated exports had been completed. That stale status is corrected in this audit commit. The change record itself remains labelled as a candidate lineage because the mapping from the issue author's 412 proposal to the final published wording should not be overclaimed.

## 10. What is required before end-to-end scoring

1. Researcher-review the five HTTP-007 contextual-force candidates (published predecessor RFC 7234, PR base, PR head, merge result and RFC 9111), preserving inherited MUST-NOT force, the seven-condition conjunction and nested freshness disjunction.
2. Build the HTTP-010 unchanged normative-rule comparison set (base/head/merge) and retain the informative warning as a separate documentary delta.
3. Confirm the provisional focality classification and evidence-link gaps for the original 16 HTTP-003/HTTP-004 references.
4. Create claim-to-proposition-to-version-to-source crosswalks for all five cases, representing unsupported and unresolved links rather than guessing.

Only then should we calculate a full end-to-end evidence-chain score. This audit is the reference-set map and queue, not yet that score.

## 11. HTTP-006 calibration and machine-readable references

The analysis is preserved in [the HTTP-006 proposition memo](../corpus/experiments/proposition_reference_audit_v1/http006_proposition_adjudication_analysis_v1.md) and [machine-readable graph](../corpus/experiments/proposition_reference_audit_v1/http006_proposition_graph_draft_v1.json). The cumulative [v2 proposition references](../corpus/annotations/adjudicated_propositions_v2.jsonl), [source provenance](../corpus/annotations/http006_adjudicated_source_provenance_v1.jsonl), [relation edges](../corpus/annotations/http006_proposition_relations_v1.jsonl), and [decision ledger](../corpus/annotations/http006_researcher_decisions_v1.jsonl) now contain the ratified record. The original 16-row v1 baseline diagnostic remains tied to v1 only.

## 12. Reproducibility files

- [Machine-readable coverage audit](../corpus/experiments/proposition_reference_audit_v1/coverage.json)
- [Provisional proposition focality crosswalk](../corpus/experiments/proposition_reference_audit_v1/proposition_scope_crosswalk_v1.jsonl)
- [Eight-record candidate review queue](../corpus/experiments/proposition_reference_audit_v1/candidate_review_queue_v1.jsonl)
- [HTTP-007 contextual-force candidate package](../corpus/experiments/proposition_reference_audit_v1/http007_contextual_force_reference_v1.jsonl)
- [HTTP-007 inherited-force method note](http007_contextual_force_reference_note_v1.md)
- [HTTP-010 negative-control reference](../corpus/experiments/proposition_reference_audit_v1/negative_control_reference_v1.json)
- [Experiment README](../corpus/experiments/proposition_reference_audit_v1/README.md)

Input blob SHAs and exact version-context references are recorded in `coverage.json`. The five HTTP-007 candidates and the provisional focality labels for the original v1 records remain pending researcher review.


### HTTP-007 predecessor-standard coverage update (2027-01-01)

The contextual-force reference package now includes RFC 7234 §3, the published predecessor of RFC 9111, in addition to the PR base, PR head, merge result and RFC 9111 outcome. The RFC 7234 list is not forced into the later structure: it has six top-level conjunctive conditions, with a two-part request-method condition and six disjunctive freshness/cacheability alternatives nested under the final condition. Its focal status-understanding condition is C2. The RFC Editor plain-text excerpt, exact focal/force spans and hashes are preserved in `corpus/episodes/HTTP-007/published_standard_contexts_v1.jsonl`. All five HTTP-007 candidate records were researcher-ratified on 2027-01-01. The adjudicated reference records and source-provenance sidecar are separate from the original candidate snapshots.


### HTTP-007 researcher adjudication and cumulative v3 (2027-01-01)

The researcher ratified all five HTTP-007 contextual-force candidates. The cumulative [34-record adjudicated proposition set v3](../corpus/annotations/adjudicated_propositions_v3.jsonl) now retains the original 29 v2 records unchanged and adds five version-specific propositions for one HTTP-007 requirement family: RFC 7234 predecessor, PR base, PR head, merge result and RFC 9111 published outcome.

The five new records all classify the local list item as a prohibition whose force is inherited from the enclosing MUST NOT store unless paragraph. Their complete version-specific list structures are retained in the contextual-force records: RFC 7234 has six top-level conjunctions, an internally conjunctive method condition and six freshness alternatives; later draft/RFC forms have seven top-level conjunctions, with six or seven freshness alternatives. The model records these as necessary preconditions, not as a positive grant of permission to store.

The researcher decision ledger contains five decisions, the relation file contains four ratified lineage edges, and the HTTP-007 source-provenance sidecar contains five source-specific span/context records. The PR-base/head/merge source spans are pinned to immutable RFCXML; the published RFC references are explicitly limited to RFC Editor text-extraction locators and retained excerpt hashes where available. These five proposition references are researcher-led, AI-assisted source adjudications, not independently dual-annotated spans.

The next proposition-reference task is now the HTTP-010 unchanged-rule negative control. The original 16-record HTTP-003/HTTP-004 focality classifications and provenance gaps also remain to be resolved before end-to-end scoring.


### HTTP-010 unchanged-rule reference candidates (2027-01-01)

A new source-grounded negative-control package has been assembled for HTTP-010. It contains twelve version-specific candidates across three requirement families and four versions (PR base, PR head, merge result and RFC 9110 §11.6.1). All twelve remain pending researcher review and are not gold. The package preserves exact RFCXML proposition spans, commit-pinned source blob/document hashes and locators for the three draft states; RFC 9110 references use RFC Editor text-extraction lines and do not claim a raw HTML digest or Git blob.

The grammar production `WWW-Authenticate = #challenge` is a separate syntax comparison, not a normative proposition. The informative interoperability warning is kept as a separate documentary change: absent in the PR base, added in the head, retained in the merge and retained in RFC 9110. The final RFC uses “recognize” where the draft uses “recognise”; its proxy clause adds “header” to “fields”, so that clause is logically aligned but not verbatim.

The candidate queue now contains 20 entries: eight previously ratified HTTP-006/HTTP-007 candidates and twelve HTTP-010 candidates still pending. The 34-record cumulative adjudicated proposition set v3 is unchanged; HTTP-010 proposition-level gold remains zero until the review decisions are approved. See [HTTP-010 review brief](http010_proposition_reference_review_v1.md), the [candidate set](../corpus/experiments/proposition_reference_audit_v1/http010_unchanged_rule_candidates_v1.jsonl), the [grammar and normative comparison](../corpus/experiments/proposition_reference_audit_v1/http010_document_comparison_v1.jsonl), and the [informative-documentary change records](../corpus/experiments/proposition_reference_audit_v1/http010_documentary_change_v1.jsonl).


### HTTP-010 researcher adjudication and cumulative v4 (2027-01-01)

The researcher ratified all twelve HTTP-010 unchanged-rule proposition candidates. The cumulative [46-record adjudicated proposition reference set v4](../corpus/annotations/adjudicated_propositions_v4.jsonl) preserves all 34 v3 records and adds twelve HTTP-010 records: three distinct requirement families (server MUST send a challenge in a 401 response; server MAY generate WWW-Authenticate in other responses; proxy MUST NOT modify WWW-Authenticate when forwarding) across PR base, PR head, merge result and RFC 9110 §11.6.1.

Nine researcher-ratified lineage edges record base→head, head→merge and merge→RFC continuity for each family. Five researcher decisions retain the grammar as a syntax comparator and the interoperability warning as a separate informative/documentary change. The proxy clause's published wording adds “header” before “fields”; its edge is therefore semantic continuity with a lexical refinement, not verbatim identity.

The HTTP-010 source-provenance sidecar preserves exact RFCXML codepoint offsets, document SHA-256 and Git blob SHA-1 for the three draft snapshots. Published RFC spans use RFC Editor text-extraction line locators only, with no raw HTML offsets or full-document digest claimed. These twelve propositions use researcher-led, AI-assisted source adjudication; they are not independently dual-annotated proposition spans.

The 20-record candidate review queue is now fully researcher-ratified. The proposition reference set nevertheless remains partial: complete claim-to-discussion-to-proposition-to-version-to-source crosswalks and resolution of the original 16 HTTP-003/HTTP-004 focality/provenance gaps are still required before end-to-end evaluation.


### Original HTTP-003 / HTTP-004 proposition-scope review proposal (2027-01-01)

A new [source-anchored scope audit proposal](original_16_proposition_scope_audit_v1.md) reviews the original 16 proposition records. It proposes seven focal and nine contextual/control records, rather than the earlier provisional 11/5 split. The substantive distinction is that HTTP-003's unchanged 5xx-handling sentence provides conditional context for the stored-response/retry proposition; it is not itself the edited requirement. HTTP-004's three URI-length recommendation versions remain focal, while the IANA registry instruction and three attack-injection 'ought to' passages are unrelated context controls.

The machine-readable [v2 scope crosswalk proposal](../corpus/experiments/proposition_reference_audit_v1/proposition_scope_crosswalk_v2_proposed.jsonl) preserves claim links, existing evidence/source-record references and full-document anchors. All sixteen propositions have exact commit-pinned source-span provenance and immutable Git blob anchors; eleven are also covered by the curated context excerpts. Five rows have no episode-level evidence/source-record ID. Those gaps are retained as gaps rather than filled with unrelated patch records. The five [scope decisions](../corpus/experiments/proposition_reference_audit_v1/proposition_scope_review_decisions_v1.jsonl) remain pending researcher ratification. The 46-record v4 gold set and the old v1 scope crosswalk are unchanged.


### Ratified scope labels for HTTP-003 / HTTP-004 (2027-01-01)

The original 16 proposition-scope decisions are now researcher-ratified. The accepted classification is recorded in [the adjudicated scope crosswalk](../corpus/experiments/proposition_reference_audit_v1/proposition_scope_crosswalk_v2_adjudicated.jsonl) and [ratified decision ledger](../corpus/experiments/proposition_reference_audit_v1/proposition_scope_review_decisions_v2_ratified.jsonl): seven focal requirement-lineage propositions and nine contextual/control propositions. The earlier proposal and pending decision ledger remain preserved as review history.

The ratification does not modify the 46 proposition-span records in v4 and does not fill the five proposition-level gaps in episode evidence/source-record IDs. Full discussion-contribution-to-claim-to-proposition-to-version-to-source crosswalks remain the next prerequisite for end-to-end evaluation. See the [ratification note](original_16_proposition_scope_ratification_v1.md).


### HTTP-004 discussion-to-claim crosswalk proposal (2027-01-01)

A 20-row HTTP-004 discussion-to-claim crosswalk proposal (HTTP-004_discussion_claim_crosswalk_v1_proposed.jsonl) now joins each contribution to its exact source-map row and adjudicated discourse labels, with candidate claim alignments marked pending ratification. The evidence audit identifies one issue-opening source match, fifteen contribution IDs listed inside aggregate discussion evidence E09 (membership only, not unit-level support), and four contributions without an exact episode evidence-catalog link. The review note (http004_discussion_claim_crosswalk_review_v1.md) begins review in five-unit batches. No existing evidence or proposition gold is modified.


### HTTP-004 discussion-to-claim crosswalk: first batch ratified (2027-01-01)

The first five discussion-to-claim alignments are now researcher-ratified. DM-001 maps to C01; DM-002 maps to C08 only after a researcher-directed correction; DM-003 maps to C01 and C08; DM-004 and DM-005 map to C08. See the [adjudicated crosswalk](../corpus/experiments/proposition_reference_audit_v1/HTTP-004_discussion_claim_crosswalk_v1_adjudicated.jsonl), [decision ledger](../corpus/experiments/proposition_reference_audit_v1/HTTP-004_discussion_claim_decisions_v1.jsonl), and [review note](http004_discussion_claim_crosswalk_review_v1.md). DM-006–DM-010 are the next pending batch. The proposed and adjudicated link layers remain distinct; no aggregate bundle member is counted as direct unit-level evidence support.


### HTTP-004 discussion-to-claim crosswalk: second batch ratified (2027-01-01)

DM-006–DM-010 have been researcher-ratified as C08 deliberation links. DM-006 has no exact episode-level evidence-catalog link; DM-007–DM-010 are identified in aggregate E09 as bundle members only. Ten of twenty discussion-contribution alignments are now ratified, with DM-011–DM-015 queued for review. The separate adjudicated layer and decision ledger preserve the decisions without changing the original proposal snapshot or proposition-span gold set.


## HTTP-004 proposition lineage proposal

A separate [HTTP-004 proposition-lineage review](http004_proposition_lineage_review_v1.md) proposes six additional source-grounded version snapshots and nine temporal relations linking the RFC 7230 predecessor, the existing initial and generalized draft propositions, later unchanged PR checkpoints and RFC 9110 §2.3. All proposed relations remain pending researcher ratification. The note distinguishes the PR base comparison snapshot from chronological predecessor states and documents that the predecessor already uses uppercase RECOMMENDED. Existing v4 proposition gold remains unchanged.

## 10. HTTP-004 proposition lineage: first review batch ratified

The first five proposed temporal lineage edges (LREL-001 through LREL-005) have now been explicitly researcher-ratified. They capture the predecessor-to-scheme-specific reframing, the consolidation of the HTTP and HTTPS scheme recommendations into one general URI recommendation, and retention at the upstream merge checkpoint. The adjudicated edge layer and decision ledger are separate from the unchanged proposal file.

Four further links (LREL-006 through LREL-009), following the generalized recommendation through the change-note commit, final PR head, PR merge and RFC 9110 publication, remain pending researcher review. The underlying 46-record v4 proposition set, proposition spans, and HTTP-004 discussion-to-claim adjudication are unchanged. See the [batch 1 ratification record](http004_proposition_lineage_ratification_v1.md), [adjudicated relations](../corpus/experiments/proposition_reference_audit_v1/http004_proposition_lineage_relations_v1_adjudicated.jsonl), [decision ledger](../corpus/experiments/proposition_reference_audit_v1/http004_proposition_lineage_decisions_v1.jsonl), and [proposed relation set](../corpus/experiments/proposition_reference_audit_v1/http004_proposition_lineage_relations_v1_proposed.jsonl). Integrity tests are authored but not executed.

## 13. HTTP-004 lineage batch 2 and intermediate Internet-Draft checkpoint

The researcher ratified LREL-006–008, covering retention through the change-note commit, final PR branch head and PR merge result. The proposed direct edge LREL-009 from PR merge to RFC 9110 was superseded rather than accepted. Source checking identified an intermediate official checkpoint: [draft-ietf-httpbis-semantics-19](https://datatracker.ietf.org/doc/draft-ietf-httpbis-semantics/19/), whose title page is dated 10 September 2021 and whose §4.1 contains the same 8,000-octet `RECOMMENDED` URI proposition as RFC 9110 §2.3. Datatracker identifies -19 as an older version ultimately published as RFC 9110.

The amended [seven-node candidate sequence](../corpus/experiments/proposition_reference_audit_v1/http004_proposition_lineage_candidates_v2_proposed.jsonl) places draft-19 between the 2019 PR merge and RFC 9110. Its official source locator and limitations (no claimed raw offsets, full-document digest, Git blob, or episode evidence ID) are recorded in the [draft-19 provenance sidecar](../corpus/experiments/proposition_reference_audit_v1/http004_proposition_lineage_draft19_source_provenance_v1.jsonl). The replacement edges, LREL-010 (PR merge → draft-19) and LREL-011 (draft-19 → RFC 9110), were subsequently researcher-ratified; the [amendment proposal](../corpus/experiments/proposition_reference_audit_v1/http004_proposition_lineage_relations_v2_amendment_proposed.jsonl) is retained unchanged as review history. LREL-009 is retained only as superseded review history. Ten active relations (LREL-001–008 and LREL-010–011) are now researcher-ratified; LREL-009 remains superseded.

The [batch 2 decision ledger](../corpus/experiments/proposition_reference_audit_v1/http004_proposition_lineage_batch2_decisions_v1.jsonl) and [ratification/amendment note](http004_proposition_lineage_batch2_ratification_v1.md) record the decisions. The original nine-edge v1 proposal remains unchanged. The cumulative 46-record proposition reference set and proposition spans remain unchanged. No active HTTP-004 lineage relation remains pending. The [amendment decision ledger](../corpus/experiments/proposition_reference_audit_v1/http004_proposition_lineage_amendment1_decisions_v1.jsonl) records the final two decisions; integrity tests are authored but not executed.

## 14. HTTP-004 draft-19 bridge: final researcher ratification

Both amended lineage relations have now been explicitly ratified. LREL-010 connects the 29 October 2019 PR merge result to the identical URI-length recommendation in draft-ietf-httpbis-semantics-19 §4.1; LREL-011 connects that draft checkpoint to RFC 9110 §2.3. The [amendment decision ledger](../corpus/experiments/proposition_reference_audit_v1/http004_proposition_lineage_amendment1_decisions_v1.jsonl) records both decisions, and the [adjudicated relation set](../corpus/experiments/proposition_reference_audit_v1/http004_proposition_lineage_relations_v1_adjudicated.jsonl) now contains ten accepted edges. LREL-009 is superseded and is not included in that adjudicated layer.

The original v1 and amendment proposal artifacts remain unchanged as review history. The updated [coverage index](../corpus/experiments/proposition_reference_audit_v1/coverage.json) records ten ratified active edges, zero pending active edges, and one superseded historical edge. The cumulative proposition gold remains 46 records; the draft-19 checkpoint is represented in the lineage layer and has not been added as a new proposition-span gold record. The broader five-case benchmark remains partial because full cross-case evidence-chain crosswalks are still required.

## 15. HTTP-006 evidence-chain crosswalk proposal

A proposed source-grounded crosswalk now covers all 16 adjudicated HTTP-006 discussion units, the nine episode claims and 13 researcher-ratified version-specific proposition references. The 16-row discussion-to-claim proposal contains 17 candidate claim links. DM-009 (editorial readability) and DM-010 (follow-up harmonisation under another issue) are intentionally unaligned to the episode's claims. Source trace remains conservative: DM-001 matches the issue source; DM-011–DM-013 are named members of aggregate review evidence E08 only; the other twelve units lack an exact individual episode evidence-catalog link. Aggregate membership is not counted as direct unit-level support.

A separate claim-to-proposition/source proposal contains 22 candidate links based on exact shared episode evidence IDs and three separately typed contextual links. It identifies an important span-coverage gap: the pinned source contexts HTTP-006-VERSION-003 through VERSION-010 are referenced in the version-history evidence but do not have corresponding adjudicated proposition-span rows in the current 13-record HTTP-006 set. This is a proposition-span coverage gap, not missing raw source history.

The discussion-to-claim layer is now fully adjudicated: all four batches (DM-001–DM-016) are researcher-ratified, with seventeen accepted links across sixteen contributions. DM-008 → C06 is retained only as a low-strength contextual alignment; DM-009 and DM-010 remain unlinked. DM-012 → C09 is accepted only as a semantic/interpretive alignment, not evidence of final-text adoption. DM-011–DM-013 are aggregate members of E08 only; DM-016 has no exact individual evidence-catalog link. The separate claim-to-proposition/source layer remains a proposal and is not ratified. No claims, episode evidence records, proposition spans, source-provenance records or proposition relations have been modified by the discussion crosswalk adjudication. Eight pinned intermediate version contexts still lack adjudicated proposition-span records in the current HTTP-006 proposition reference set. See the [HTTP-006 review brief](http006_evidence_chain_crosswalk_review_v1.md), [immutable discussion-to-claim proposal](../corpus/experiments/proposition_reference_audit_v1/http006_discussion_claim_crosswalk_v1_proposed.jsonl), [adjudicated discussion-to-claim crosswalk](../corpus/experiments/proposition_reference_audit_v1/http006_discussion_claim_crosswalk_v1_adjudicated.jsonl), [claim-to-proposition/source proposal](../corpus/experiments/proposition_reference_audit_v1/http006_claim_proposition_source_crosswalk_v1_proposed.jsonl), [decision ledger](../corpus/experiments/proposition_reference_audit_v1/http006_discussion_claim_decisions_v1.jsonl), and [updated coverage index](../corpus/experiments/proposition_reference_audit_v1/coverage.json). Integrity tests are authored but not executed.



## 16. HTTP-006 discussion-to-claim crosswalk complete; claim-to-proposition review begun

All 16 HTTP-006 discussion units and 17 discussion-to-claim links have now been researcher-ratified across four batches. The adjudicated 16-row crosswalk and decision ledger are separate from the unchanged candidate proposal. This does not complete the entire HTTP-006 evidence chain: the nine-claim-to-proposition/source mapping remains a separate proposal with 22 shared-evidence-pointer candidates and three contextual candidates. Shared-pointer links are trace relations, not independent evidence judgements. The first review batch covers C01–C05; C06–C09 remain queued. The decision ledger and review brief preserve the pending status until explicit ratification. The review also retains the eight intermediate source contexts with no adjudicated proposition-span records rather than manufacturing missing spans.


## 17. HTTP-006 claim-to-proposition/source batch 1 ratified

The first five HTTP-006 claim-to-proposition/source decisions (C01–C05) have been researcher-ratified. C01 and C02 have no proposition counterpart; C03 and C04 have contextual-only links to the published RFC 9110 no-date proposition; C05 has four shared-E04 source-pointer links to the V000 proposition records, with VALIDATOR-V000 explicitly caveated as a companion-clause trace rather than semantic entailment. Four remaining claims (C06–C09) are queued for review. The original proposal remains unchanged; proposition spans and source provenance are unchanged. See the [adjudicated claim-to-proposition crosswalk](../corpus/experiments/proposition_reference_audit_v1/http006_claim_proposition_source_crosswalk_v1_adjudicated.jsonl), [decision ledger](../corpus/experiments/proposition_reference_audit_v1/http006_claim_proposition_source_decisions_v1.jsonl), and [review note](http006_evidence_chain_crosswalk_review_v1.md).


## 18. HTTP-006 claim-to-proposition/source crosswalk complete

All nine HTTP-006 claim rows have now been researcher-ratified across two batches. The adjudicated crosswalk contains 22 direct shared-evidence-pointer relations and three contextual-only relations. The pointer links are provenance traces, not independent evidence votes or automatic semantic-entailment judgements. C05's VALIDATOR-V000 companion-clause caveat and C07's low-strength contextual RFC outcome link are retained. The source contexts VERSION-003 through VERSION-010 remain pinned but lack adjudicated proposition-span records in the current 13-row HTTP-006 proposition set; those gaps have not been fabricated away. The original nine-row proposal is unchanged. See the [adjudicated crosswalk](../corpus/experiments/proposition_reference_audit_v1/http006_claim_proposition_source_crosswalk_v1_adjudicated.jsonl), [decision ledger](../corpus/experiments/proposition_reference_audit_v1/http006_claim_proposition_source_decisions_v1.jsonl), and [review note](http006_evidence_chain_crosswalk_review_v1.md).


## Addendum — HTTP-006 intermediate span ratification (2027-01-01)

The frozen v4 cumulative reference set contains 46 proposition records. On 2027-01-01, the researcher ratified the first five HTTP-006 intermediate-span decisions, adding 20 source-specific proposition records. These comprise 16 core requirement-family spans across VERSION-003–006 and four literal If-Modified-Since field-name anomaly occurrences across VERSION-004–007. The anomaly rows have no requirement-family ID and remain separate from the five established requirement families; they are not silently corrected to If-Unmodified-Since or treated as exact textual ancestors of the later RFC 9110 rule. The new cumulative v5 set contains 66 records (HTTP-006: 33, comprising eight focal, 21 companion and four anomaly-only records). Sixteen core candidate spans across VERSION-007–010 remain pending. The original v1 proposal files remain frozen. Their SHA-256 values are superseded for adjudicated use by the corrected v2 audit manifest and adjudicated provenance; the corrected full-document digest routine was cross-checked against the accepted VERSION-002 source hash. The [v5 manifest](../corpus/annotations/adjudicated_proposition_reference_set_v5_manifest.json), [adjudicated spans](../corpus/experiments/proposition_reference_audit_v1/http006_intermediate_proposition_span_candidates_v1_adjudicated.jsonl), [decision ledger](../corpus/experiments/proposition_reference_audit_v1/http006_intermediate_span_decisions_v1_adjudicated.jsonl), and [source provenance](../corpus/annotations/http006_intermediate_span_provenance_v1_adjudicated.jsonl) preserve the exact accepted layer.
