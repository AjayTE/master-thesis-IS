# Experimental foundation audit — 30 December 2026

**Scope:** read-only inspection of the current NormTrace development branch and targeted hardening of the LLM proposition-extraction boundary.

**Repository:** `AjayTE/master-thesis-IS`  
**Branch:** `research/end-to-end-pipeline`  
**Starting commit:** `5bed3dca8e32078acff52175a770a7a09d08b863`

## Current implementation status

| Component | Observed state | Research consequence |
|---|---|---|
| Versioned proposition schema | Implemented with validation | Useful representation; semantic labels remain unadjudicated |
| Adjacent-version alignment | Lexical candidate generator | Not a semantic equivalence or change classifier |
| LLM proposition runner | Provider-neutral adapter and offline fake-provider tests exist | No real inference or model-performance result yet |
| Evidence and source provenance | Source-link fields are carried through | Seed provenance needs repair before benchmark use |
| Automated testing | Repository workflow exists, but its queue is currently stuck | Do not report tests as passing until a real run completes |

## Changes made in this milestone

1. **Prompt boundary:** source text is now placed in a JSON-serialized input object. Offsets refer to the decoded `source_text` value, not to the JSON representation. The system and task instructions explicitly treat all source values as untrusted data.
2. **Endpoint preflight:** reject URL credentials, query strings and fragments before constructing run metadata. Require HTTPS for remote endpoints; permit HTTP only for loopback development services.
3. **Credential-safe errors:** provider HTTP bodies and transport details are suppressed from exception messages.
4. **Artifact redaction:** recursively redact the configured API key from saved request/response values and execution errors.
5. **Regression tests:** add offline tests for JSON data-boundary preservation, URL validation, HTTP error-body suppression and secret redaction.

## Outstanding research-integrity issue: proposition seed provenance

The seven seed propositions (four HTTP-003 and three HTTP-004) remain machine candidates. At inspection:

- all seven have empty `evidence_ids`;
- the first HTTP-003 baseline has no source-record IDs, while the other records use synthetic `HTTP-00X-GIT-...` identifiers;
- the stored document URIs end in `/undefined`;
- the records have not been independently annotated or adjudicated.

They may support schema/pipeline development, but they must not be described as a gold benchmark or fully evidence-linked propositions. Next provenance work should map each document version to its exact repository/blob URL and each commit to a canonical source-record identifier, then validate the exact surface text and hashes against retrieved source snapshots.

## Verification status

The changes and tests are committed for later verification. No test result is claimed: local execution is unavailable in the current environment and the Actions queue has not recovered. The commit message uses GitHub's skip-CI marker to avoid adding a new run to the stuck queue. Run the full suite when CI is available, then address any failures before using the LLM runner for empirical experiments.


## Follow-up — proposition seed provenance repair (30 December 2026)

The seven HTTP-003/004 proposition seeds have since been repaired against their exact upstream RFCXML versions.

- All seven source strings now match the corresponding versioned XML. The four HTTP-003 spans were corrected because the previous stored excerpts had lost source line wrapping; the three HTTP-004 spans were confirmed exact.
- All seven now carry complete GitHub blob URLs, section anchors, one-based inclusive line ranges, recomputed SHA-256 surface hashes, canonical Git patch source-record IDs and episode evidence IDs.
- Five commit-patch evidence records were added to the episode bundles and linked through claim and change records.
- The HTTP-003 baseline source is the parent side of its first PR commit patch; the record and provenance note make that relationship explicit.
- All seven remain machine candidates. This is provenance verification, not human annotation or semantic adjudication.

See `docs/proposition_seed_provenance_v1.md` for the proposition-by-proposition mapping. The corpus now contains 49 curated evidence records. The count snapshot has been updated, but the complete referential-integrity audit still needs to be rerun.
