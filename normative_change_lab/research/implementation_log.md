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
