# NormTrace implementation log

This log records engineering and corpus-preparation milestones separately from empirical experiment runs. Experimental results belong in the experiment run log and must never be inferred from software commits.

## 2026-12-30 — HTTP-001 ingestion and provenance vertical slice

**Development branch:** research/end-to-end-pipeline  
**Repository:** AjayTE/master-thesis-IS  
**Scope:** source normalization and evidence-locator provenance for the existing HTTP-001 snapshot.

### Implemented

- Corrected the BCP 14 surface-form baseline to include all eleven RFC 8174 keyword forms, including REQUIRED, SHALL, and SHALL NOT; added case-sensitive and lowercase-candidate regression tests.
- Added a GitHub source-record adapter and CLI for the flattened collector JSONL. It preserves the raw record, records a content hash, assigns deterministic IDs, keeps record authorship separate from a timeline-event actor, and keeps title/subject/body/event fields distinct.
- Added fallback capture of nested timeline-event URLs and actors where the flattened top-level event does not expose them.
- Added a conservative evidence-to-source locator linker. It accepts exact canonical URL matches and unique abbreviated commit-SHA matches; ambiguous and unmatched locators remain explicit. It does not infer that a source semantically supports a claim, nor does it upgrade evidence verification status.
- Added a CLI for producing a separate evidence-source link table and summary.
- Added a snapshot integration test using the real HTTP-001 collection and evidence bundle. It expects 127 raw records, 14 curated evidence records, 9 uniquely matched source locators, 0 ambiguous matches, and 5 unmatched locators.
- Extended GitHub Actions to run the test suites and an HTTP-001 ingestion, provenance-linkage, and structural-audit smoke test.
- Prepared an independent annotation package for 44 fresh HTTP-001 discussion records under normative_change_lab/annotation/batches/HTTP-001-independent-batch-01/. It includes the source dossier, CSV template, annotator instructions, frozen v2.2 codebook, adjudication log template, and sampling manifest.

### Snapshot findings

The raw HTTP-001 GitHub collection contains 127 records across eight types: 2 issues, 26 issue comments, 58 timeline events, 11 PR comments, 13 PR commits, 11 PR reviews, 4 PR review comments, and 2 pull requests.

The frozen v2.2 template contains 56 text-bearing discussion records. Excluding the 12-record calibration sample leaves 44 fresh records for independent annotation. Timeline events are retained in the normalized source layer but are not automatically treated as argumentative annotation units.

The 14 current curated evidence items produce 9 unique GitHub source-locator matches in this snapshot. Five remain unmatched: the IETF 104 minutes source, two PR-merge commit locators not present as individual PR commit records in the flattened discussion collection, and the two final RFC section references. These are not treated as false matches or silently linked to nearby records.

### Verification status

- Code and regression tests are committed to the development branch.
- The HTTP-001 integration test is committed.
- GitHub Actions runs were visible as queued at the time of this log entry. No passing CI result is claimed here.
- No model inference, LLM experiment, or empirical model score has been run.
- No existing raw source records, structured claims, evidence records, changes, or main branch content has been overwritten.

### Outstanding before this slice is called complete

1. Confirm CI passes; address any test or workflow failures.
2. Execute the real-corpus CLI smoke test and preserve the generated manifest/linkage report as a reproducible research artefact.
3. Review the five unmatched evidence locators and verify inherited evidence against primary sources.
4. Reconcile the episode-bundle and legacy Pydantic traceability schemas before adding another data model.
5. Extend ingestion/provenance checks to the other HTTP-001 patch and document-history materials, then assess all nine existing episode bundles.

### Research boundary

This milestone establishes a technical provenance path, not a validated historical reconstruction system. It does not establish semantic entailment, annotation reliability, consensus detection, normative-change accuracy, or generalisation beyond HTTP-001.

## 2026-12-30 — discussion + document-history baseline and corpus readiness profile

**Scope:** extend the HTTP-001 baseline from discussion-source ingestion to selected versioned specification patches, and make the nine-episode corpus's verification state inspectable in one report.

### Implemented

- Added an RFCXML-aware BCP 14 detector for all eleven normative keyword entities (for example, &SHOULD-NOT;, &MUST;, and &NOT-RECOMMENDED;). XML entities are matched as complete terms before plain-text matching so a negative multi-word entity is not misread as its positive component.
- Added unit tests for the full RFCXML entity inventory and for the &SHOULD-NOT; non-degradation case.
- Added a Git history adapter that reads the selected commit inventory, loads the corresponding exact patch files, validates commit SHAs and patch paths, checks declared patch byte counts, hashes patch bytes, records parent SHAs, and extracts added/deleted lines with BCP 14/RFCXML candidate spans.
- Kept Git commit classes (content change, documentation change, upstream sync merge, PR integration merge and draft snapshot) as historical roles. They are explicitly not normative-change labels.
- Integrated document-history records into the deterministic HTTP-001 pipeline. The provenance graph now includes commit nodes, selected parent-child edges and links between matching commit-patch and GitHub PR-commit source records.
- Added git_document_changes.jsonl to run outputs. The run manifest hashes the commit inventory and each patch file as individual inputs.
- Extended the CLI and CI workflow to include the 16 selected HTTP-001 commit patches.
- Added an episode-level corpus-readiness profiler and report renderer. It inventories claim/evidence/change counts, provenance statuses, missing reference links, inherited records, and explicit lineage/boundary flags without turning them into a single quality score.
- Added integration tests for the 16-patch HTTP-001 history and a nine-episode readiness profile.
- Added non-overwrite protection for run directories: existing run artefacts are never silently replaced.
- Updated the architecture, project map and README to describe the actual unified package and the new data flow.

### Direct source-inventory checks

- The git_dossier/commit_inventory.json contains 16 selected commits and points to 16 patch files.
- All 16 files were present and their byte sizes matched the corresponding inventory values in the source snapshot.
- A direct scan of the selected patches found 28 added and 12 removed RFCXML normative-entity occurrences. These are raw patch-level lexical counts, include merge/synchronization patches, and are **not** counts of semantically validated requirement changes.
- The nine-episode structured corpus contains 9 episode bundles, 45 claims, 44 evidence records and 12 change records.
- Provenance status inventory: 28 primary_source_viewed, 5 final_standard_viewed, 1 participant_report_primary_source_viewed, and 10 inherited_prior_session evidence records.
- The current bundles contain no claims without evidence IDs, no evidence records without claim links, and no structural referential-integrity errors in the existing corpus audit. This does not establish semantic entailment or historical completeness.
- The 44-record independent annotation batch remains separate from the 12-record calibration set.

### Verification status

- GitHub Actions now includes the full test suite, the discussion+patch-history HTTP-001 baseline, the structural corpus audit, and the nine-episode readiness report.
- Several earlier workflow runs were cancelled by the branch concurrency rule as subsequent commits superseded them. The latest run has not yet been confirmed green; no passing test claim is made here.
- The repository connector does not execute the Python package directly. The integration checks above describe committed tests and source-inventory inspections, not an independently observed local pytest run.
- No LLM inference, model comparison, held-out evaluation or empirical model score has been run.

### Research boundary

The current vertical slice provides traceable access to discussion sources and selected document patches. It does not yet align versioned requirement propositions, infer semantic change, segment arguments, identify stance/attribution, establish consensus, or evaluate LLM reliability. Those remain core research tasks, not optional polish.

## 2026-12-30 — second episode source collection (HTTP-002)

### Acquisition

Added a normalized source snapshot for HTTP-002, “Transfer-Encoding, HTTP/1.0 and request-smuggling ambiguity”, associated with http-core issue #879 and PR #905.

- 92 normalized source records: 1 issue, 28 issue comments, 55 timeline events, 1 pull request, 1 PR conversation comment, 3 PR reviews and 3 PR commit records.
- Three target-file patch records are embedded in the commit inventory: the substantive content change, the change-note update, and the PR integration merge.
- The upstream-sync merge commit is retained in the PR commit discussion records but is excluded from the target-file patch inventory because its diff does not modify the episode target XML file.
- The collection manifest explicitly records that this is a normalized public-source snapshot obtained through the GitHub connector, not a byte-for-byte raw API response archive.
- Patch text is stored in the commit inventory as embedded patch text; the Git history adapter now supports both embedded and external patch storage.

### Why this case matters

The episode's existing working dossier describes a change that is not reducible to a simple modal-word upgrade. The final RFC includes differentiated rules about connection closure, framing faults and HTTP/1.0 scope. It is therefore a useful contrast with HTTP-001 for testing actor/action/scope/condition and sequence-sensitive change reconstruction. The current dossier also explicitly labels its intermediate PR lineage as pending verification; the new source snapshot helps address that gap but does not itself validate the dossier's semantic claims.

### Verification status

- A second real-corpus pipeline integration test is committed. It checks 92 source records, 8 claims, 8 evidence records, 2 change records and 3 selected target-file patch records.
- The test also checks that embedded patches are handled without an external patch directory, that the evidence-source linker finds at least one source, and that the episode graph includes document-change commit nodes.
- The CI workflow has not yet produced a confirmed green run. No passing test or semantic-validation claim is made here.

## 2026-12-30 — experimental foundation audit and LLM runner hardening

### Repository state inspected

- Development branch: `research/end-to-end-pipeline`.
- Starting branch head: `5bed3dca8e32078acff52175a770a7a09d08b863`.
- The LLM extraction adapter is implemented, but no real provider inference or empirical model evaluation has been run.
- Existing LLM tests use an offline fake provider. The current Actions queue is not a reliable test runner, so this change is recorded for later CI verification; no passing-test claim is made.

### Findings and changes

- Replaced raw source insertion inside a `<source_text>` delimiter with a single JSON-serialized input object. Prompt instructions define offsets against the decoded source string and explicitly treat source values as untrusted data.
- Added configuration-time endpoint validation before run metadata is constructed. URL query strings, fragments and embedded credentials are rejected; non-local endpoints must use HTTPS, with loopback HTTP retained for local development.
- Suppressed provider HTTP response bodies and transport-error details in exception messages.
- Added recursive configured-key redaction for persisted raw response artefacts, request messages and execution errors.
- Added offline regression tests for prompt-boundary handling, endpoint validation, suppressed provider errors and persisted-artifact redaction.

### Separate provenance findings

The seven current HTTP-003/004 proposition seeds are machine candidates, not gold labels. Their source traceability still needs repair: evidence ID lists are empty, source-record references include empty or synthetic identifiers, and the stored document URIs contain an `undefined` suffix. These are carried forward as a separate provenance-repair task; no seed is promoted to an adjudicated proposition by this audit.

### Verification boundary

The modified source and tests have been inspected and regression cases added. Tests have **not** been executed in this session because the repository cannot currently be cloned into the execution environment and the Actions queue is stuck. The commit is intentionally marked to skip CI so it does not add another run to the existing queue. A full test run remains an explicit outstanding verification task.

## 2026-12-30 — provenance repair of seven HTTP-003/004 proposition seeds

### Source-level verification

- Retrieved each of the six distinct upstream RFCXML version files at the exact commit SHA named by the proposition records.
- Replaced all four HTTP-003 seed surfaces with their exact XML list-item substrings. The prior versions had normalized away line breaks around the `xref` and therefore were not literal source spans.
- Confirmed the three HTTP-004 recommendation spans were already exact substrings of the corresponding versioned XML.
- Recomputed all seven SHA-256 surface digests from the exact stored text.
- Replaced the seven malformed `/undefined` document URLs with exact GitHub blob URLs, set section anchors and one-based inclusive line ranges, and recorded the parent commit date for HTTP-003-PROP-001.

### Canonical source-record resolution

- All seven propositions now carry a source-record ID generated by the same rule as `normtrace.git_history.load_git_history`.
- Six propositions resolve to the commit whose resulting document tree supplies the text.
- HTTP-003-PROP-001 resolves to the parent side of the first PR commit patch: the parent SHA is the proposition version, and the deleted hunk contains the exact pre-change `&MAY;` passage. This distinction is explicitly recorded in the proposition note and provenance document.

### Episode evidence integration

Added five commit-patch evidence records (HTTP-003-E04–E06 and HTTP-004-E04–E05), each with an exact GitHub commit URL and canonical source-record ID. The records are linked to relevant claims. The seven propositions now carry evidence IDs resolving in their respective episode bundles.

### Current seed status

- 7/7 exact source spans resolve to the raw versioned XML.
- 7/7 have non-null SHA-256 digests, correct blob URLs, section/line locators, canonical patch source IDs and episode evidence IDs.
- 0/7 are human-reviewed or adjudicated; all remain `machine_candidate` with null cross-version family IDs and null confidence.

### Verification boundary

The regression test suite has been extended to check the source-ID-to-inventory relationship, parent-side handling, evidence-ID resolution and exact blob URL construction. The source checks were done against upstream raw files through the repository connector. Python tests were not executed in this session, and no CI run was triggered because the Actions queue remains unavailable. No passing-test claim is made.

## 2026-12-30 — common versioned extraction inputs and deterministic rule baseline

### Common input dataset

- Added `corpus/propositions/versioned_extraction_inputs_v1.jsonl` with seven exact source passages: four HTTP-003 version checkpoints and three HTTP-004 passages.
- Added a schema and deterministic builder/checker. It resolves every source-record ID against the episode's selected commit inventory, verifies the version lies on the commit tree or a direct parent, checks the exact source-text digest, and emits a separate lineage map in the manifest.
- The model-facing input rows omit seed proposition IDs and seed semantic labels. Source IDs/evidence IDs remain attached for audit; the existing LLM prompt serializer sends only its whitelisted document metadata and `source_text`.
- Explicitly records six commit-tree inputs and one parent-side-of-patch input. The latter is the pre-change HTTP-003 baseline from the deleted hunk of the first PR patch.

### Matched deterministic baseline

- Added a rule-based extractor that consumes the same JSONL input rows as the existing LLM runner and writes proposition records with the same schema.
- The baseline uses the existing RFCXML/BCP 14 detector plus a separate auxiliary-`can` cue. It preserves lowercase/prose `can` as `force=unclear`, rather than treating it as BCP 14 MAY or a confirmed permission.
- It returns sentence-level exact spans, records the cue offsets, leaves actor/action/object/scope/condition/polarity/exception unfilled, and marks outputs as `machine_candidate` / `heuristic`.
- Added an uppercase-BCP14-only switch as a simple ablation and a run manifest with input/output hashes. The output proposition schema is directly comparable to the LLM runner's output schema.

### Research boundary

The fixture is derived from the previous machine-candidate seed set and is intentionally positive-enriched. It has seven inputs, two episodes, six distinct document versions, and zero negative-control passages. It is not a representative sample, not human gold data, and not suitable for reporting precision/recall or generalisation. The shared input layer and rule implementation are preparation for later independent sampling, annotation, and controlled comparison.

### Verification status

- Source records, inventory relationships, source-text hashes and the generated JSONL/manifest structure were checked through the repository data.
- Regression tests were added for deterministic fixture regeneration, label omission, parent-side lineage, exact offsets, candidate force handling, output schema and non-overwrite behaviour.
- Python tests and the rule runner were not executed in this session. No LLM inference or paid API usage occurred. No empirical extraction score is claimed.


### Post-commit integration inspection

- Inspected the committed JSONL renderer and corrected an over-escaped line separator so regenerated fixture rows use real newline delimiters.
- Added explicit assertions that the rendered JSONL ends with one line separator per row and remains byte-identical to the committed fixture.
- Rechecked the source fixture with an independent offset-preserving JavaScript mirror of the rule-cue/sentence-boundary logic: 7 inputs yield 11 candidate sentences (6 `can`, 2 `&MAY;`, 3 `&RECOMMENDED;`). This is a source-level prediction only; the Python runner and tests have not been executed.


## 2026-12-30 — independent passage-level extraction control pilot

### Sampling design and source verification

- Added a separate passage-selection process that starts from pinned RFCXML source documents rather than the seven already known proposition candidates.
- Pinned HTTP-003 HTTP Caching at commit 5c377a6f720fef7e485ae59282399e0770d119ea and HTTP-004 HTTP Semantics at commit efb66fc82a3fc8402eed7521d6cf0b198d989448. Recorded complete-source SHA-256 digests and version dates.
- Candidate units are complete anchored RFCXML t paragraphs, 15–50 words, sentence-shaped, and free of BCP 14 XML entities. Known positive-seed sections and the introductory BCP 14-definition section are excluded.
- Implemented deterministic SHA-256 ranking within three lexical strata and selected five passages per source document: two descriptive, two ambiguous-modal and one implicit-boundary passage.
- The resulting ten inputs contain four descriptive, four ambiguous-modal and two implicit-boundary sampling cases. Candidate pools after filtering: HTTP-003 39/30/3 and HTTP-004 157/105/9 in those respective strata.
- The model-facing JSONL omits sampling stratum, rank and any positive/negative label. The separate manifest contains the sampling trace, source hashes and line locators.

### Provenance and interpretation

- Every input retains the exact RFCXML paragraph fragment, including inline tags and whitespace, a SHA-256 digest, source commit, version date, canonical blob URI, section anchor and source line range.
- Discussion-evidence and patch-record IDs are empty because these are standalone document passages, not linked discussion events. Document-level provenance is explicit and checked against the pinned full-file digest by the builder.
- The three strata are lexical sampling aids only. Boundary and ambiguous-modal passages may contain real normative statements. This pilot has zero human gold labels, zero gold-labelled negatives and zero gold-labelled positives; it is not a benchmark and supports no precision/recall/F1 claim.
- Added a dedicated schema that permits empty discussion-evidence arrays while keeping the inputs compatible with the shared extraction runner contract.

### Reproducibility and verification boundary

- Added the RFCXML paragraph parser, exact passage filters, SHA-256 rank function, source-hash validation, dataset builder/checker, manifest and unit tests for provenance, filtering, lexical strata, deterministic ranking and extractor compatibility.
- The ten selected source fragments and their individual SHA-256 digests were checked against the fetched source documents. Source-document SHA-256 digests and per-document candidate-pool counts were recorded.
- Python tests and the rebuild CLI have not been executed in this session. GitHub Actions was not triggered because the repository's Actions queue remains unreliable. No passing-test or model-performance claim is made.


## Milestone 1B — combined rule-baseline replay and blind annotation package

- Merged the seven versioned development inputs with the ten independent control passages into a single 17-row extraction dataset. Revalidated each exact source-text SHA-256 and source metadata.
- Replayed the committed rule cue and sentence-boundary logic against the combined input. The output contains 12 candidate sentences across eight inputs: seven plain-text `can` candidates, two `&MAY;` entities and three `&RECOMMENDED;` entities. Nine inputs yield no candidate. The explicit-BCP-14-only ablation retains five candidates across five inputs.
- Added proposition/task-result fixtures and an execution replay manifest. The replay used an isolated Python analysis script matching the committed source logic; the repository CLI and pytest suite were not invoked. A regression test now specifies the expected output for the next true package run.
- Added an error-analysis report distinguishing lexical triggers and likely misses from gold labels. Diagnostic examples include the definitional Max-Forwards use of `can`, the unrecognised “not prohibited” construction, and the imperative “Please update” instruction. These are review hypotheses for annotators, not adjudicated labels.
- Added two independently shuffled, opaque-ID annotation batches, a JSON Schema and an annotation protocol. The researcher key retains source identifiers, version links and sampling strata; the initial annotator files omit them.
- No model inference, provider API call, paid service, or GitHub Actions run was used. No precision/recall/F1 or generalisation result is claimed.


## 2026-12-31 — human annotation pilot analysis and CI syntax repair

### Human annotation analysis

- Ingested the two ID-labelled passage-decision submissions for all 17 pilot passages; preserved first-pass labels, confidence and decision disagreements in `corpus/annotations/pilot_v1_passage_decisions.jsonl`.
- Computed the three-category confusion matrix: A=yes/B=yes 7; A=yes/B=no 1; A=yes/B=uncertain 1; A=no/B=no 7; A=no/B=uncertain 1. Raw agreement is 14/17 (82.4%); three-category nominal Cohen's kappa is 0.685. Conditional agreement on 15 determinate B labels is 14/15 (93.3%), reported only as a supplementary descriptive figure.
- Documented the three passage-level adjudication cases, source-context checks, coordinated-action span split, implicit-permission polarity difference, URI recommendation slot-normalization differences, and span-offset validation requirement in `docs/pilot_v1_annotation_analysis_and_adjudication.md`.
- Proposed, but did not silently promote, adjudicated labels for the three disagreements. The proposals retain original annotator labels and rationale separately. The cross-reference case NTA-967841BB86 requires inherited-context provenance; NTA-864842CBFD is an ordinary-language option, not a formal BCP 14 MAY; NTA-F3A4A81621 is an explicit procedural imperative under the current codebook.
- The pilot remains small, mixed between positive-enriched development items and independent controls, and includes related successive text versions. Kappa is descriptive only; no benchmark or extraction-performance claim is made.
- The supplied proposition spans contain copied surface strings but no character offsets. Offsets have not been fabricated; source alignment and exact-span validation remain pending.

### CI failure diagnosis and correction

- Inspected Actions run 52812432948 (commit a463a802e6c8287ec0b6e3df799aee6aff7d08ab). The runner successfully provisioned, checked out the branch and installed dependencies; pytest collection failed before test execution.
- Root cause: Python SyntaxError at `scripts/build_http_core_candidate_dossiers.py:516`, caused by a backslash in an f-string expression. The Node.js 20 deprecation annotation was a separate warning, not the cause.
- Fixed by computing the pipe-escaped error string before formatting it in the f-string. Committed as `bdbe8083687f85cd8a44c01600759f163aac0c8f` with `[skip ci]`; branch read-back confirmed the correction. CI was intentionally not re-triggered, so no passing-test claim is made.


### Proposition-span source alignment

- Confirmed that both committed blind batches contain exactly the same 17 passage strings as the pinned extraction inputs (17/17 each).
- Transcribed 24 returned proposition spans (A: 13; B: 11) and aligned them against the exact pinned source strings using reversible transport/CSV unescaping and whitespace-normalized matching.
- 23 spans have unique source matches with 0-based, end-exclusive Python code-point offsets. One span does not match exactly: Annotator A's IANA registry instruction quote uses `https://iana.org`; the assigned pinned source uses `https://www.iana.org/assignments/media-types`. No offset was invented. The passage-level label remains usable; the quoted span is flagged.
- For NTA-2CD2421269, B splits the coordinated second sentence into the MAY-send fragment and a separate “or retry” fragment, while A marks the full coordinated alternative as one span. The two B fragments can be recombined across the intervening comma and space.
- No span boundary or semantic field has been promoted to adjudicated gold merely because its quote aligned to source.


### Span-level reconciliation and candidate reference set

- Compared source-aligned proposition boundaries and semantic slots for all jointly-positive passages. Nine corresponding boundaries are identical across annotators; NTA-2CD2421269's second sentence is one coordinated proposition split into two B fragments versus one A span.
- Recorded field normalization proposals: 8000-octet threshold as condition; coordinated modal alternatives as one proposition; semantic positive polarity for “not prohibited”; permission_or_option where one modal governs multiple alternatives.
- Added a 17-row passage-level adjudication candidate file preserving both original labels and confidence values. Three disagreements are explicitly marked as researcher proposals pending ratification.
- Added 14 proposed canonical proposition/context records with exact pinned source offsets. NTA-F3A4A81621 uses the source-corrected URL in the proposed source surface and remains flagged because A's submitted quote used a different URL; NTA-967841BB86 is marked as a contextual inheritance proposal with no annotator-supplied span.
- These files are adjudication aids, not final gold labels. No extraction metric is computed from them.


### First rule-baseline versus human-label diagnostic

- Joined 17 passage-level proposed adjudication labels to the committed rule replay task results.
- Full cue baseline: TP=7, FP=1, FN=3, TN=6; precision 87.5%, recall 70.0%, F1 77.8%, accuracy 76.5%.
- Explicit RFCXML BCP 14 entity-only ablation: TP=5, FP=0, FN=5, TN=7; precision 100%, recall 50%, F1 66.7%, accuracy 70.6%.
- The false positive is the definitional Max-Forwards “can be forwarded” passage. False negatives are implicit permission (“not prohibited”), a procedural imperative (“Please update”), and a context-inherited recommendation (“Similar considerations apply”).
- Adding prose `can` improves recall on two versioned HTTP-003 passages but adds one descriptive false positive. This is evidence for semantic disambiguation rather than a keyword-only detector.
- Results are explicitly provisional: proposed labels, 17 purposively selected passages, seven positive-enriched development examples, four related HTTP-003 versions, and an offline source-logic replay rather than a fresh CLI execution. No generalisation or benchmark claim is made.


### Explicit-keyword ablation evaluation correction

- Corrected the explicit BCP 14-only prediction join: proposition records do not contain `input_id`; candidate proposition IDs must be joined back through `task_results.jsonl`.
- After correction, the explicit BCP 14-only ablation predicts five positive development passages (TP=5, FP=0, FN=5, TN=7), giving recall 50.0%, F1 66.7%, accuracy 70.6%. The full-baseline confusion matrix is unchanged.
- Updated the evaluation module, CLI, focused test, JSON metrics and report. The initial malformed ablation calculation is superseded; only the corrected figures are retained in the current report.


## 2026-12-31 — ratification of disputed human passage labels

- Researcher explicitly accepted all three proposed passage-level adjudications: NTA-864842CBFD = yes (ordinary-language permission/options after MAY-to-prose edit); NTA-F3A4A81621 = yes (procedural registry instruction); NTA-967841BB86 = yes (contextual inheritance of three adjacent ought-to recommendations).
- Promoted all 17 passage decisions into `corpus/annotations/adjudicated_passage_decisions_v1.jsonl`. Fourteen records are finalized on independent annotator agreement; three records are finalized by researcher adjudication. Every record preserves both original annotator labels and confidence values, source identity/hash, rationale and date.
- Added a strict JSON Schema. The contextual-inheritance record preserves its preceding normative context as evidence. The registry instruction carries a scope note separating registry maintenance from protocol implementation. The plain-text can case links the issue and commit history.
- Updated the passage-level evaluation artifact's label source to the finalized adjudicated dataset. Metric values remain unchanged because all three ratified labels were already proposed as yes.
- Span-level candidates remain provisional. A's IANA quotation mismatch remains flagged, and the contextual inherited recommendation does not become an ordinary standalone sentence-level span.
- No Actions workflow was triggered; changes use `[skip ci]`. Unit tests were added in follow-up code changes but are not claimed as executed here.


### Documentation synchronization after researcher ratification

- Updated the rule-baseline evaluation report and metric metadata to state that the three disputed passage labels were ratified by researcher adjudication on 2026-12-31. The label source is now the finalized passage-decision dataset; metric values are unchanged.
- The evaluation code and CLI now consume finalized labels only and reject pending candidate records. Test cases cover this guard, duplicate labels, and the explicit BCP 14 cue-ID join. Tests have been committed but not executed.


## 2026-12-31 — proposition-level adjudication proposal v1

- Created 13 direct proposition-span candidates from the supplied annotator spans, with exact source strings and 0-based, end-exclusive offsets into the pinned passage inputs.
- Added three distinct context-inherited proposition candidates for NTA-967841BB86. Each preserves one of the preceding paragraph's three ought-to recommendations and links it to the target sentence “Similar considerations apply...”. The inherited source excerpt is pinned to the same RFCXML revision; complete-file character offsets were not fabricated.
- Preserved original annotator span fields and alignment statuses as evidence. NTA-F3A4A81621 uses the source-exact IANA URI in the candidate surface while retaining A's original shortened-URL mismatch in the annotator evidence.
- Normalized the 8000-octet recommendation fields, semantic polarity of double negation, one-modal/multiple-alternative proposition segmentation, modal surface versus normative force, and inferred actor metadata.
- All 16 records remain `pending_span_level_ratification`; this proposal does not promote proposition boundaries or semantic slots to final gold.
- Added a JSON Schema and regression tests to verify candidate count, exact offsets for direct spans, and the separate context-application offsets.


## 2026-12-31 — proposition-level gold reference set ratified

- The lead researcher ratified all 16 proposition-level candidates and the normalization rules in the working session.
- Published 16 adjudicated normative-proposition v1 records: 13 direct spans and 3 context-inherited recommendations.
- Created a separate span-provenance sidecar with exact proposition surface text, 0-based/end-exclusive Python Unicode-code-point offsets into the pinned full RFCXML source, line locators, source-document SHA-256, proposition-surface SHA-256, and provenance back to candidate and annotator records.
- Retrieved the six raw RFCXML document versions from their immutable Git commit SHAs and verified every proposition surface as a unique exact source match. The three contextual antecedent spans now have exact offsets at lines 9722–9727; the target application sentence is separately linked and offset.
- Corrected version-order assignment to use the dedicated `versioned_extraction_inputs_v1.jsonl` chronology rather than the local ordering values of sampled control passages. Represented version orders are HTTP-003: 0, 1, 5, 6; HTTP-004: 1, 2.
- Preserved the IANA URL mismatch from annotator A as an original annotation issue while retaining the source-exact quotation in the adjudicated record. Preserved B's split annotation of NTA-2CD2421269 as evidence and adjudicated the complete modal-coordinated sentence as one proposition.
- Kept `requirement_family_id` null for all 16 records: cross-version proposition identity and semantic-change direction remain unadjudicated.
- Added a span-provenance schema and four regression tests. No test execution or CI pass is claimed; the branch workflow backlog remains bypassed with `[skip ci]`.


## 2026-12-31 — shared proposition-method evaluation contract v1.1

- Generalised proposition evaluation so the same scorer accepts any method that writes the shared proposition JSONL and per-input task-results format. The evaluator now enforces unique IDs, complete gold-to-input provenance, complete task results, known candidate references, immutable version matching, and one-to-one exact span assignment.
- Added separate modal-surface and modal-encoding accuracy, normative-force confusion counts, and conditional semantic-field scores for actor, action, object, scope, condition, polarity and exception. Unknown labels (including "unclear") are not counted as informative values.
- Added episode-level diagnostic results and explicit contextual-gold counts. Context-inherited propositions remain in the end-to-end denominator; single-passage systems are not assumed to have access to their antecedent paragraph.
- Updated the proposition baseline report and metrics to distinguish perfect modal-cue recovery from weak normative-force classification (4/11) and absent informative semantic-field extraction.
- Added a shared method-comparison protocol covering the rule, conventional-NLP and LLM tracks, leakage controls, evaluation dimensions, episode-held-out future validation, and the explicit requirement for real model outputs before reporting LLM scores.
- Current pilot is explicitly treated as a development diagnostic: 17 passages, 16 adjudicated propositions, two episodes, repeated HTTP-003 version checkpoints. It is not a suitable random train/test split or supervised-training set.
- No live LLM inference or paid API usage was performed. The LLM runner remains implemented but unevaluated; conventional NLP comparison remains to be implemented. Five focused regression tests are committed but have not been executed. No CI pass is claimed.


## 2026-12-31 — HTTP-007 source-verified change and discourse annotation package

- Re-inspected the complete normalized source snapshot for HTTP-007: all 41 non-empty text-bearing records from issue #120 and PR #241 are included in a discourse annotation census (1 issue opening, 16 issue comments, 1 PR description, 11 PR comments, 10 inline review comments and 2 review-body records). Blank review-state records and timeline duplicates are excluded.
- Created two shuffled blind CSV packets with identical 41 opaque annotation IDs, stable pseudonymous speaker codes, timestamps and compact thread context. No source record IDs, original usernames, system predictions or gold labels are present in the annotator packets. A separate source map retains full provenance; the repository is public, so speaker codes are pseudonyms rather than confidentiality guarantees.
- Added a discourse-move protocol and JSON Schema covering problem statement, proposal, rationale, objection, question, clarification, response, editorial suggestion, acceptance/rejection, procedural update and meta-discussion; also captures normative stance, relation to change, decision signal, reply relation and exact target quote.
- Retrieved the exact RFCXML file at PR #241 base SHA ddc769a, PR head SHA 93f0cac, and merge SHA cd4b9f5. Verified the response.cacheability section line 339 at base contains a general status-code-understanding condition; the PR head and merged result line 341 contain the conditional must-understand / 206 / 304 formulation.
- Updated HTTP-007's case study and evidence graph to record the direct PR base/head/merge textual lineage and the discussion's explicit treatment of the proposal as a new normative requirement. The change is now a source-verified positive scope-narrowing candidate, while formal consensus and human gold labels remain unadjudicated.
- Added three immutable versioned requirement-context excerpts (PR base, PR head, merge result), plus focused regression tests for dataset completeness, blind packet symmetry and version-pair structure.
- No new model inference, paid API use, or CI run was performed. Tests are committed but not executed.


## 2026-12-31 — HTTP-007 discourse annotation pair analysis and v1.1 clarification

- Received two completed first-pass annotation submissions for the 41-unit HTTP-007 discourse batch; joined records by annotation_id and confirmed identical 41-ID sets.
- Preserved raw A CSV and raw B Markdown submissions, along with parsed JSONL copies. No first-pass labels were overwritten.
- Recomputed field-level agreement separately: primary move 33/41 (80.5%, κ=.777); secondary move 27/41 (65.9%, κ=.514); normative stance 23/41 (56.1%, κ=.410); relation-to-change 27/41 (65.9%, κ=.565); decision signal 28/41 (68.3%, κ=.233); reply relation 24/41 (58.5%, κ=.400); confidence 36/41 (87.8%, linear-weighted ordinal κ=.221).
- Identified six invalid relation-to-change cells across five units because "clarifies" was used in a field where it is not an allowed value. On the 36 units with valid values from both annotators, diagnostic agreement is 26/36 (72.2%, κ=.633); full submitted-value agreement remains the primary result.
- Target-span inclusion was asymmetric: 25 both blank, 5 both supplied, 11 A-only, 0 B-only; two of the five shared spans match exactly. This points to uncertainty about inclusion criteria as well as boundaries.
- Added discourse annotation protocol v1.1 clarifying proposal versus editorial suggestion, technical stance versus editorial/process discussion, strict decision-signal thresholds, relation-to-change versus reply-relation, and exact target-span inclusion.
- Prepared separate provisional research-assistant adjudication candidates for all 41 records with both original annotations and rationale retained. They remain pending researcher approval and are not represented as a third independent annotation or gold labels.
- Added focused regression tests for pair integrity, enumeration validity, and non-gold status. The three focused tests passed locally in the working environment. This is not a full repository test run and no CI pass is claimed.
- No LLM inference, paid API use, or CI run was performed.


## 2026-12-31 — HTTP-007 discourse agreement reproduction script

- Added a dependency-free Python script to recalculate nominal Cohen's kappa for categorical fields and linear-weighted Cohen's kappa for ordinal confidence from the preserved A/B parsed JSONL submissions.
- The script also verifies paired annotation IDs, reports category distributions and invalid relation-to-change values, calculates the valid-schema diagnostic subset, and compares target-span selection after whitespace/entity normalization without modifying source submissions.
- Added known-value and corpus-regression tests. Five focused tests across the adjudication-pair and agreement-metric test modules passed locally. This is not a full repository test run; no CI run or full-suite result is claimed.


## 2026-12-31 — HTTP Core four-case discourse annotation and adjudication completion

- Completed the HTTP-004 20-unit first-pass A/B comparison and researcher-led, AI-assisted adjudication. Recomputed the agreement report from the two submitted coding CSVs before adjudication; preserved the original labels and invalid first-pass enum values rather than normalizing the source data.
- HTTP-004 first-pass agreement: primary move 90.0% (κ=.886), secondary move 70.0% (κ=.577), normative stance 80.0% (κ=.705), relation to change 70.0% (κ=.643), decision signal 90.0% (κ=.778), reply relation 50.0% (κ=.167), confidence 85.0% (linear-weighted κ=0). Exact agreement across all seven dimensions was 2/20 (10%). The 17-row schema-valid relation-to-change subset had 14/17 agreement (82.4%, κ=.783); three original cells using invalid `clarifies` remain untouched in the first-pass data.
- Adjudicated all 20 HTTP-004 units in conversation with explicit researcher approval. The final JSONL/CSV exports preserve source utterance and thread context, researcher-approved labels, rationales and action type; the audit verifies 20 unique IDs, all rationales, valid final enum values and exact target-span inclusion. Adjudication is researcher-led and AI-assisted, not a third independent annotator pass.
- Recomputed the HTTP-010 37-unit first-pass statistics from the archived A/B coding files and confirmed the preserved agreement report. Verified all 37 researcher adjudications and flat exports; corrected the stale episode and batch status documentation that still described the packets as blank.
- Updated both HTTP-004 and HTTP-010 case analyses, episode metadata, batch documentation, the five-case selection matrix, the multi-case evaluation design, the canonical lab README and the repository root README.
- The four discourse-rich cases now contain 114 units with independent A/B first-pass labels, episode-specific agreement reports and researcher-led, AI-assisted adjudication: HTTP-007 (41), HTTP-006 (16), HTTP-004 (20) and HTTP-010 (37). Four additional HTTP-003 text-bearing records remain excluded from discourse-reliability estimates. The five selected cases retain 34 exact version-context snapshots.
- No local full test suite, CI run, live LLM inference, or paid API usage was performed. Verification in this session consisted of GitHub read-back, ID/count checks, schema-enum validation and exact target-span checks; these are data-integrity checks, not a test-suite pass.


## 2027-01-01 — four-case cross-case discourse annotation analysis

- Retrieved the original A/B first-pass submissions and separate adjudicated reference files for HTTP-007 (41), HTTP-006 (16), HTTP-004 (20) and HTTP-010 (37). Confirmed exact, unique annotation-ID pairing in all four cases (114 paired contributions total).
- Recomputed nominal Cohen's κ for six categorical fields and linear-weighted Cohen's κ for confidence, retaining blank secondary-move values as an explicit category. Pooled first-pass results: primary move 94/114 (82.5%, κ=.804); secondary move 74/114 (64.9%, κ=.513); normative stance 81/114 (71.1%, κ=.635); relation to change 76/114 (66.7%, κ=.612); decision signal 96/114 (84.2%, κ=.621); reply relation 70/114 (61.4%, κ=.373); confidence 102/114 (89.5%, weighted κ=.202). Episode-specific metrics and the equal-weight mean episode kappas are retained in the summary.
- Identified the dominant reply-relation confusion as generic `responds_to` versus more specific rhetorical relations. Annotator A used `responds_to` on 59/114 units (51.8%), compared with 76/114 (66.7%) for annotator B. Decision-signal disagreements most often concerned `defer_or_open` versus `no_signal`.
- Preserved and quantified 22 invalid first-pass `clarifies` values in `relation_to_change` across 17 units; the schema-valid paired subset (n=97) is reported only as a sensitivity analysis, not as a replacement for raw-as-submitted results.
- Target-span selection was asymmetric across all four cases: both blank 79, both supplied 18 (11 exact and 7 different), annotator A only 17, annotator B only 0. The final researcher-approved reference layer contains 22 non-empty spans; this is not treated as a prevalence estimate.
- Added a dependency-free Python reproduction script, machine-readable summary, source-blob input manifest, experiment README, and 98-row disagreement inventory. The inventory stores A/B values and adjudicated reference values without duplicating source text.
- Added the full interpretation, per-case kappas, pooled and macro statistics, label prevalence, limitations and next-step implications to `docs/cross_case_annotation_analysis_v1.md`; linked the analysis and outputs from the canonical lab README and updated the multi-case evaluation design.
- The analysis was recomputed from exact GitHub-read source files in this session. The new Python runner was not executed in this connector-only environment; no local test-suite pass or CI run is claimed. No LLM inference or paid API usage was performed.


## 2027-01-01 — five-case proposition and evidence-link reference audit

- Audited the 16 existing adjudicated proposition records, their 16 exact-span provenance records, 17 passage decisions and 24 annotator-span alignment records. Confirmed proposition-level gold currently covers HTTP-003 (9) and HTTP-004 (7) only; HTTP-006, HTTP-007 and HTTP-010 have no ratified proposition-level gold yet.
- Created a provisional focality crosswalk: 11 of the existing 16 proposition records directly represent the selected HTTP-003/HTTP-004 focal requirement trajectories; five are adjacent/control or context-inherited propositions. This is a researcher review classification, not a retroactive change to gold labels. The five adjacent/contextual records currently lack evidence_ids and canonical source_record_ids, despite exact source-span provenance.
- Distinguished the seven-row versioned extraction seed fixture (machine_candidate, positive-enriched development inputs) from the 16 adjudicated reference records. The seed fixture remains non-gold and is not added to benchmark counts.
- Prepared five exact-text proposition candidates from immutable HTTP-006/HTTP-007 contexts: HTTP-006 baseline and PR-merge clauses, HTTP-006 published RFC no-date outcome, and HTTP-007 base/head list items with their enclosing MUST-NOT context preserved. All five are explicitly pending researcher review and not gold.
- Added an explicit HTTP-010 negative-control reference: unchanged WWW-Authenticate grammar and server MUST/MAY/proxy MUST-NOT statements across PR base/head/merge, with a separate informative interoperability addition. Expected output is no focal normative-rule delta and a positive informative/documentary delta.
- Added coverage inventory, provisional proposition crosswalk, five-candidate review queue, HTTP-010 negative-control reference, experiment README and narrative audit. Input blob SHAs are retained in the coverage file.
- Corrected stale HTTP-006 episode metadata: the 16-unit A/B annotation and researcher-led, AI-assisted adjudication are complete; added the frozen first-pass agreement metrics and accurate remaining limitations. The change record itself remains a candidate lineage because the final RFC's explicit MUST-ignore formulation is not verbatim identical to the PR merge clause.
- Linked the reference audit from the multi-case evaluation design and canonical lab README. The next step is researcher review of the five proposition candidates, then completion of the HTTP-010 unchanged-rule reference and claim-to-proposition-to-version-to-source crosswalk before any full end-to-end metric.
- The source inventory and exact candidate excerpts were checked by GitHub read-back. The reproduction code/test suite was not run locally; no test-suite pass or CI run is claimed. No LLM inference or paid API usage was performed.


## 2027-01-01 — HTTP-006 normative proposition graph calibration draft

- Re-read the 48-record HTTP-006 source snapshot and all 11 immutable RFCXML version contexts alongside the case analysis, claims, evidence and timeline.
- Distinguished the issue author's proposed 412 outcome, the March 20 proposal that the origin server can ignore the header, the temporary unsafe-method-only requirement, the reviewer's condition-false interpretation, the erroneous intermediate If-Modified-Since field reference, the PR merge's date-availability condition and the RFC 9110 explicit MUST-ignore sentence. These remain separate discourse/source events rather than being collapsed into one proposition trajectory.
- Drafted five related proposition families: evaluate condition (including the temporary unsafe-method variant and retraction); focal MUST-NOT action with condition explicitisation; conditional 412/qualifying-2xx response obligation; nested validator prohibition; and the published-standard no-date MUST-ignore outcome.
- Refined the proposed version relationship from unqualified "scope narrowing" to `condition_explicitation_and_applicability_specification`, because the baseline comparison presupposes a modification date and the no-date case was under-specified/contested. The source-text change is certain; the precise semantic relation remains subject to researcher adjudication.
- Preserved the intermediate paragraph's literal If-Modified-Since field-name mismatch as a source anomaly, not a valid focal If-Unmodified-Since proposition. The RFC's published MUST-ignore formulation is treated as substantively aligned but non-verbatim with the PR merge.
- Prepared an analytical Markdown memo and machine-readable graph draft. The three HTTP-006 candidate records remain pending researcher ratification; no candidates were promoted to gold.
- Read-back verification confirmed 12 source-version states (11 draft checkpoints plus published RFC), five family IDs, four discourse-proposal nodes, two source anomalies, candidate statuses and explicit formalisation caveats. No local test-suite execution or CI run is claimed.


## 2027-01-01 — Researcher approval of HTTP-006 version-relation classification

- Researcher explicitly approved `condition_explicitation_and_applicability_specification` as the relation between the baseline MUST-NOT proposition and the PR-merge conditional formulation, preferring it to unqualified `scope_narrowing`.
- Rationale recorded: the revised wording explicitly conditions the focal prohibition on modification-date availability, while the baseline presupposes the date comparison and the no-date case is under-specified/contested in the captured discussion.
- Scope is deliberately narrow: this approval ratifies the version-relation label only. Proposition decomposition, companion response and validator clauses, PR-to-RFC alignment, source anomaly treatment and candidate gold acceptance remain open.


## 2027-01-01 — HTTP-006 five-decision adjudication and cumulative proposition reference v2

- Researcher ratified the five proposed follow-on decisions: same requirement family for baseline/PR-merge focal MUST-NOT clauses; separate proposition records for MUST-evaluate, MUST-respond and nested validator MUST-NOT; PR-to-RFC relation as substantively aligned but non-verbatim; intermediate If-Modified-Since typo retained as anomaly and excluded from focal If-Unmodified-Since gold; issue/response proposals retained as discourse-only nodes.
- Added 13 source-specific HTTP-006 proposition records across five families: 3 evaluate, 3 focal prohibition, 3 response, 3 validator and 1 published RFC no-date MUST-ignore. The companion families retain baseline, temporary first-PR (unsafe methods only) and final-merge checkpoints. The cumulative v2 dataset preserves all 16 frozen v1 records and adds these 13 (29 total).
- Added nine alignment edges linking versioned family states, including the researcher-approved focal relation `condition_explicitation_and_applicability_specification` and the PR-to-RFC `substantively_aligned_non_verbatim_explicit_outcome`.
- Added six researcher decisions; four discourse-proposal nodes separated from normative propositions; one exact source-anomaly record for the literal If-Modified-Since field-name mismatch.
- Added HTTP-006 source-provenance sidecar and JSON Schema. The 12 draft-specific spans have raw-source SHA-256, Git blob SHA-1, line numbers and Unicode code-point offsets and are aligned to the stored version-context paragraphs. The RFC sentence is tied to RFC 9110 §13.1.4 at the RFC Editor HTML source; no commit-pinned RFCXML offsets or raw HTML checksum are claimed.
- Ratified the three HTTP-006 queue candidates and linked their IDs to v2 proposition IDs; the two HTTP-007 context-inherited candidates remain pending.
- Added cumulative reference manifest, annotation README updates and focused integrity tests. Updated coverage, cross-case audit and evaluation design to state that the 29-row set covers HTTP-003/004/006 only, with HTTP-007 and HTTP-010 proposition-level references still incomplete. Existing baseline metrics remain tied to the frozen v1 set.
- Read-back verification confirmed 29 unique proposition IDs, 13 HTTP-006 rows, 13 matching provenance rows, five family counts (3/3/3/3/1), nine relation edges with endpoints resolving, six decisions, four discourse-only proposal nodes and one exact typo anomaly. Tests were authored but not executed in this connector-only environment; no pytest or CI pass is claimed. No LLM inference or paid API usage was performed.


## 2027-01-01 — HTTP-007 inherited-force proposition reference design

- Inspected the exact PR-base, PR-head and merge-result RFCXML for `response.cacheability`, and checked the published RFC 9111 §3 rendering. Added four source-grounded candidate references: base, head, merge and published RFC. All remain pending researcher review and are not gold.
- Preserved the focal list item, enclosing `MUST-NOT` paragraph and complete seven-item list as distinct spans. The local bullet has no standalone modal token; its force is inherited from the enclosing prohibition.
- Formalised the outer storage rule as `MUST-NOT store unless C1 AND ... AND C7`. The seven top-level list conditions are conjunctive; the nested C7 freshness/cacheability alternatives are disjunctive. The focal C3 changes from an unconditional status-understanding condition at PR base to `(must-understand present OR status 206 OR status 304) IMPLIES understands` at PR head/merge.
- Added exact RFCXML proposition/context offsets, line ranges, Git blob SHA-1 and full-source SHA-256 for the three commit-pinned versions. PR head and merge share the exact same section blob and content but remain separately represented version states.
- Verified RFC 9111 §3 preserves the same focal trigger logic with the disjuncts in the reverse order, while other full-list conditions are refined. Recorded the cache-extension override note as a separate contextual qualifier; the RFC Editor source is not misrepresented as commit-pinned XML.
- Added contextual-force candidate JSONL, schema, integrity tests, method note and links. Expanded the researcher queue to seven total entries: three HTTP-006 candidates already ratified, plus four pending HTTP-007 candidates. Updated coverage and the multi-case research design; no proposition-level HTTP-007 gold has been created.
- Read-back checks are still required after integration. Tests were authored but not executed; no pytest or CI pass is claimed. No LLM inference or paid API usage was performed.


## 2027-01-01 — HTTP-007 predecessor-standard baseline and version-specific list logic

- Re-inspected RFC 7234 §3 using the RFC Editor plain-text source. Added the prior published standard as a fifth version-specific checkpoint before the PR base, PR head, merge result and RFC 9111 outcome.
- The RFC 7234 focal condition is the second item in a six-condition top-level MUST-NOT-store-unless list. Preserved that its request-method condition is internally conjunctive (understood AND defined as cacheable), and that the final freshness/cacheability condition is a six-way disjunction.
- Added a one-row published-standard context excerpt with exact target/force spans, section excerpt SHA-256, context offsets and line locators. No full-document digest or Git blob SHA is claimed for the RFC plain-text source.
- Added candidate HTTP-007-REF-CAND-005, linked as the predecessor-standard version of the same focal status-understanding condition. It remains pending researcher review and is not gold.
- Generalised the contextual-force candidate schema to accept published plain text and version-specific list lengths of six or seven. Updated tests to check the RFC 7234 predecessor structure separately from the commit-pinned draft contexts and RFC 9111.
- Updated the candidate review queue (eight entries total: three HTTP-006 ratified, five HTTP-007 pending), coverage inventory, contextual-force note, cross-case audit and evaluation design. The existing 29 adjudicated propositions remain unchanged; HTTP-007 gold is still zero.
- Directly re-fetched all three immutable draft files and confirmed their Git blob SHAs match the stored candidate records; exact focal item and enclosing MUST-NOT paragraph substrings resolve for PR base, head and merge. PR head and merge have the same section blob and focal text but remain separate version states.
- Verified RFC 7234 §3 and RFC 9111 §3 against the RFC Editor's official text. No local pytest execution, CI run, model inference or paid API usage was performed.


## 2027-01-01 — HTTP-007 inherited-force proposition adjudication and cumulative v3

- Researcher explicitly ratified all five HTTP-007 contextual-force candidates: published predecessor RFC 7234 §3, PR #241 base, PR head, merge result and published RFC 9111 §3.
- Added five version-specific proposition records in the shared family `HTTP-007-FAM-CACHE-STATUS-UNDERSTANDING-GATE`. They preserve the local list item as the target surface, classify its prohibitive force as inherited from the enclosing MUST NOT store unless paragraph, and retain the complete list context separately.
- Preserved version-specific list logic: RFC 7234 has six top-level conjunctive conditions, with an internally conjunctive method condition and six nested freshness/cacheability alternatives; the PR-base/head/merge versions have seven top-level conditions with six alternatives in the nested freshness disjunction; RFC 9111 has seven and seven. The model treats the listed conditions as necessary preconditions only, not as a positive MAY to store.
- Added five source-provenance records: the three draft states are pinned to immutable RFCXML and their Git blob/source SHA values; the published RFC records use RFC Editor line locators and make no full-document or Git-blob hash claim. Added four ratified version-relation edges and five researcher decisions.
- Created cumulative adjudicated proposition reference set v3 (34 records), preserving the existing 29-record v2 set without modification and adding five HTTP-007 records. Updated candidate review statuses, coverage, audit/design docs, HTTP-007 case study and episode metadata.
- Verification to follow by GitHub read-back: exact ID counts, provenance/decision/relation endpoints, status consistency and v2-prefix preservation. Tests are authored but not executed; no CI run, live model inference or paid API usage was performed.


## 2027-01-01 — HTTP-010 unchanged-rule negative-control references prepared

- Re-fetched the immutable PR base, PR head and merge result for `draft-ietf-httpbis-semantics-latest.xml`. Confirmed the source blob SHAs (base `4081e84c...`; head and merge `757d9fd7...`), identical WWW-Authenticate grammar production, exact three BCP 14 proposition spans and ordered modal-token sequence `MUST, MAY, MUST-NOT`. The full document and selected-section SHA-256 values were computed for each commit-pinned source.
- Added four version-context rows (PR base, PR head, merge result, RFC 9110 §11.6.1). The three draft contexts contain exact RFCXML excerpts and code-point offsets; the RFC 9110 context uses RFC Editor HTML extraction lines and explicitly makes no raw HTML/full-document hash or Git blob claim.
- Added twelve pending proposition candidates: three distinct requirement families across four version states. Candidate status remains `pending_researcher_review_not_gold`; no HTTP-010 proposition has been added to adjudicated gold.
- Added four grammar / BCP 14 / informative-warning comparison records and four documentary-change records. The informative statement is absent from base, added in head, retained in merge and published RFC. The published RFC uses “recognize” rather than draft “recognise”; its proxy clause says “header fields” rather than the RFCXML draft’s “fields”, recorded as a wording refinement.
- Added a five-decision review brief, appended twelve entries to the cross-case candidate review queue (20 total), updated the case-level negative-control reference, and added five integrity tests. Tests are authored but not executed.
- The cumulative v3 adjudicated proposition set remains at 34 records, with HTTP-010 gold count zero pending researcher adjudication. No performance metrics, CI run or paid model inference were performed.
