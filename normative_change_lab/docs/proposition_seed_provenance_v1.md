# Provenance repair for the initial proposition seed set

**Repair date:** 30 December 2026  
**Repository:** `httpwg/http-core`  
**Scope:** the seven machine-candidate proposition records in `corpus/propositions/normative_propositions.jsonl`.

## Verification procedure

Each proposition's upstream RFCXML file was retrieved at the exact `version_id` commit from `raw.githubusercontent.com/httpwg/http-core`. The stored surface was checked against that file as an exact substring. The four HTTP-003 records were corrected because their earlier excerpts had normalized away line breaks around an `xref`; the three HTTP-004 excerpts were already exact. All seven SHA-256 digests were recomputed from the corrected UTF-8 surface strings.

The corrected `document_uri` points to the exact GitHub blob path, not an `undefined` placeholder. Section anchors and one-based inclusive line ranges were derived from the retrieved versioned XML. Every `source_record_id` resolves under the canonical ID rule implemented by `normtrace.git_history.load_git_history`: `{episode_id}-GIT-{first_12_hex_of_full_commit_sha}`.

The `evidence_ids` now resolve to the episode's `evidence.jsonl`. Five primary-source-viewed commit-patch evidence records were added. They document changes in the draft history; they do not establish working-group consensus.

## Proposition-to-source map

| Proposition | Version SHA prefix | Document section / lines | Canonical patch source record | Episode evidence IDs | Exact-span SHA-256 prefix |
|---|---|---|---|---|---|
| HTTP-003-PROP-001 | `1e1fd0f7` | `validation.response`, 1031–1038 | `HTTP-003-GIT-8bc0ea53faf2` (parent side) | E01, E04 | `8a6fb0dd2e98` |
| HTTP-003-PROP-002 | `8bc0ea53` | `validation.response`, 1031–1038 | `HTTP-003-GIT-8bc0ea53faf2` | E01, E04 | `e0ef4d5958a8` |
| HTTP-003-PROP-003 | `c3fbc4e2` | `validation.response`, 1035–1042 | `HTTP-003-GIT-c3fbc4e25bd8` | E05 | `0ae8861c3eae` |
| HTTP-003-PROP-004 | `5c377a6f` | `validation.response`, 1035–1042 | `HTTP-003-GIT-5c377a6f720f` | E03, E06 | `38fb36a3d764` |
| HTTP-004-PROP-001 | `b194a8d1` | `http.uri`, 784–789 | `HTTP-004-GIT-b194a8d1040f` | E01, E04 | `d07304edf1ff` |
| HTTP-004-PROP-002 | `b194a8d1` | `https.uri`, 830–835 | `HTTP-004-GIT-b194a8d1040f` | E01, E04 | `fe3e26d9e7cc` |
| HTTP-004-PROP-003 | `efb66fc8` | `uri`, 654–659 | `HTTP-004-GIT-efb66fc82a3f` | E03, E05 | `def50f003f89` |

Line ranges are one-based and inclusive. Full version SHAs, full digests and complete source links are in the JSONL records.

## Important HTTP-003 baseline nuance

HTTP-003-PROP-001 is from commit `1e1fd0f74bc56ff1d688ea3e1d5b72a4e70bf596`, the parent of the first selected PR commit `8bc0ea53faf2cafc076315bd56541781743781e2`. The inventory does not include a standalone commit-patch row for that parent. Its canonical source link therefore points to the first PR commit patch, whose removed hunk contains the baseline `&MAY;` text. The proposition note explicitly identifies this as parent-side provenance; it must not be interpreted as if the parent version were the child commit's resulting tree.

## New commit-patch evidence records

- HTTP-003-E04: first PR edit, including the deleted parent-side passage and added post-commit passage.
- HTTP-003-E05: two-parent merge version where the `&MAY;` entity reappears. The merge event is not treated as consensus.
- HTTP-003-E06: later commit that again changes `&MAY;` to prose while retaining retry.
- HTTP-004-E04: initial separate HTTP and HTTPS recommendation paragraphs.
- HTTP-004-E05: consolidation into a general URI-in-protocol-elements recommendation.

The new evidence records are linked to relevant historical/interpretive claims by claim IDs and attached to the proposition records. Source linkage is not semantic entailment; the force of lowercase `can`, the non-monotonic HTTP-003 sequence, and cross-version identity still require human adjudication.

## Annotation boundary

All seven propositions retain:
- `annotation_status = machine_candidate`;
- `requirement_family_id = null`;
- `confidence = null`.

The repair establishes exact source-text and record-level traceability. It does not adjudicate actor/action/object/scope fields, decide semantic equivalence, or create gold labels.
