# HTTP-006 intermediate-version proposition-span audit — proposal v1

**Status:** All nine decisions and all 36 candidate spans are researcher-ratified. The frozen v4 gold remains at 46 records; v5 (66 records) is preserved as an intermediate snapshot; the current cumulative v6 gold contains 82 records (49 for HTTP-006).

## Purpose

The existing HTTP-006 reference set has four focal requirement families at VERSION-001, VERSION-002 and VERSION-011, plus the published RFC outcome. The eight pinned contexts VERSION-003 through VERSION-010 had source snapshots but no proposition-span references. This audit closes the *source-span identification* work for those eight contexts without treating a pinned section excerpt as if it were already adjudicated proposition gold.

## What was checked

The exact RFCXML file was fetched from each immutable `httpwg/http-core` commit URL. All eight Git blob SHA-1 values match the existing version-context manifest; all eight stored section excerpts match the raw pinned XML character-for-character; and all 36 proposed spans are exact substrings of the corresponding raw file. Full-document SHA-256 values, code-point offsets, line ranges, paragraph context, section anchors and existing episode evidence/source pointers are recorded in the provenance proposal sidecar.

The proposed set contains:
- 32 repeated source-specific spans: four existing focal requirement families (evaluation, prohibition, response, validator) at each of the eight snapshots.
- Four additional anomaly spans: the literal `If-Modified-Since` MUST-ignore sentence at VERSION-004 through VERSION-007.
- Nine review decisions arranged in two batches (five decisions, then four).

The original proposal candidate, provenance and decision files were not modified. Twenty approved candidates were promoted to a new adjudicated layer; 16 core candidates remain pending. The frozen v4 gold was not modified; a new cumulative v5 snapshot was created.

## Snapshot-by-snapshot reading

| Context | Source role | Requirement-span reading | Additional note |
|---|---|---|---|
| VERSION-003 | Review revision | Evaluation is restored to apply before performing **the method**; the prohibition and 412/qualifying-2xx response remain conditional on a last-modification date being available. | Validator consequence remains present. |
| VERSION-004 | Review revision | Same four core requirement families as VERSION-003. | Adds a separate no-date sentence that literally says the **If-Modified-Since** field MUST be ignored. |
| VERSION-005 | Upstream merge result | Four core families persist. | The same field-name anomaly persists after the merge; this is a merge result with two parents. |
| VERSION-006 | Review revision | Four core families persist; prohibition condition is rephrased as the selected representation having a modification date available. | The anomalous If-Modified-Since sentence remains. |
| VERSION-007 | Change-note commit | Four core families and the rephrased condition persist. | The anomaly remains. Its commit-parent metadata does not make it safe to assume a simple linear next step from VERSION-006. |
| VERSION-008 | Review revision | Four core families persist; the condition is shortened to “has a last modification date.” | The separate anomalous sentence has been removed. |
| VERSION-009 | Pull-request base | The earlier unqualified evaluation/prohibition/response/validator text is present. | This is a **comparison baseline**, not a chronological continuation of VERSION-008. |
| VERSION-010 | Upstream-sync commit | Four core families are present with the date-available condition; no separate anomaly sentence remains. | This is a distinct upstream-sync snapshot with two parents, not a direct linear successor to the PR-base snapshot. |

## Important source-locator correction

The existing version-context rows label the section locator for VERSION-009 and VERSION-010 as `header.if-unmodified-since`. Inspection of the actual pinned XML shows the section anchor is `field.if-unmodified-since` at both commits. The candidate proposition and provenance rows use the verified raw anchor. The original context file is deliberately left unchanged; this discrepancy is recorded as a correction rather than silently rewriting frozen source metadata.

## The field-name anomaly must stay separate

At VERSION-004 through VERSION-007, the literal sentence is:

> If the origin server does not have a last modification date available for the selected representation, the If-Modified-Since header field MUST be ignored.

It appears within the If-Unmodified-Since section. The proposal therefore treats each occurrence as a separate anomaly candidate with an unspecified actor, the object `If-Modified-Since header field`, and the literal modal wording. It does **not** substitute If-Unmodified-Since, infer that the clause correctly states the later IUS rule, or connect it to the published RFC proposition as an exact textual ancestor. The later RFC 9110 rule names If-Unmodified-Since; that distinction matters to the reconstruction.

## Review decisions

The original proposal decision ledger groups the 36 candidate spans into nine coherent decisions (five ratified; four pending):
1. VERSION-003 core proposition set (four spans).
2. VERSION-004 core proposition set (four spans).
3. Repeated If-Modified-Since anomaly, VERSION-004–007 (four spans).
4. VERSION-005 core proposition set (four spans).
5. VERSION-006 core proposition set (four spans).
6. VERSION-007 core proposition set (four spans).
7. VERSION-008 core proposition set (four spans).
8. VERSION-009 PR-base core proposition set (four spans).
9. VERSION-010 upstream-sync core proposition set (four spans).

Batch 1 contains decisions 1–5 and has been ratified; batch 2 contains decisions 6–9 and remains pending. A decision ratifies only the listed candidate spans for that source checkpoint. It does not by itself establish the temporal relation, causal adoption, or a full claim-to-proposition link. Those relations remain separately adjudicated.

## Files

- `http006_intermediate_proposition_span_candidates_v1.jsonl` — 36 unresolved proposition candidates.
- `http006_intermediate_span_provenance_v1_proposed.jsonl` — 36 exact source-provenance rows.
- `http006_intermediate_span_decisions_v1_proposed.jsonl` — nine pending decision bundles.
- `http006_intermediate_span_audit_manifest_v1.json` — counts, raw-source integrity checks and correction notes.

## Scope and limitations

This is proposition-span coverage, not independent annotation reliability. The candidate records reuse the existing episode evidence IDs as source pointers; repeated pointers do not count as independent evidence. The decision to ratify a span is separate from the decision to ratify lineage edges. The eight contexts also have different branch/merge roles, so version order alone is not a sufficient temporal graph.

**Batch 1 is ratified; batch 2 remains pending.** The 20 accepted spans are in the new v5 layer. The 46-record v4 file and all original proposal files remain unchanged.


## Batch 1 ratification — 20 spans accepted

On 2027-01-01, the researcher ratified HTTP-006-INTSPAN-DEC-01 through HTTP-006-INTSPAN-DEC-05. The accepted core spans are the four requirement families at VERSION-003, VERSION-004, VERSION-005 and VERSION-006 (16 records). Decision 03 separately accepts four literal If-Modified-Since anomaly occurrences from VERSION-004 through VERSION-007. The four anomaly occurrences have no requirement-family ID, are not corrected or linked as exact textual ancestors of the RFC 9110 If-Unmodified-Since MUST-ignore proposition, and are not counted among the focal or companion requirement-family records.

The cumulative v5 reference set now contains 66 records (HTTP-006: 33), while frozen v4 remains at 46. Sixteen core proposition candidates across VERSION-007–010 remain pending. No temporal edge or claim-to-proposition link is inferred by span ratification alone.

## Checksum correction and adjudicated provenance

During the ratification read-back, the SHA-256 routine used when producing the original proposal sidecar was found to generate incorrect digest values. The exact source spans, Git blob SHAs, section excerpts and code-point offsets were independently rechecked against the raw pinned XML and remain exact. The adjudicated proposition and provenance layers therefore recompute all surface, paragraph, context and full-document SHA-256 fields for the ratified five source checkpoints using a standard SHA-256 implementation cross-checked against the previously accepted VERSION-002 full-document digest. The original v1 proposal files remain unchanged as review history; their hash fields are superseded by `http006_intermediate_span_audit_manifest_v2.json` and the adjudicated provenance sidecar. Hashes for pending contexts will be rechecked before promotion.


## Final ratification — batch 2 complete

On 2027-01-01, the researcher ratified HTTP-006-INTSPAN-DEC-06 through HTTP-006-INTSPAN-DEC-09, accepting 16 further core spans across VERSION-007–VERSION-010. All nine decisions now cover all 36 candidates (32 core requirement spans and four anomaly-only occurrences). The PR-base VERSION-009 and upstream-sync VERSION-010 remain separate source contexts; neither decision asserts a chronological edge. VERSION-007's anomaly was already accepted under DEC-03; VERSION-008 records its removal.

The cumulative v6 reference snapshot contains 82 records (49 HTTP-006). The original v4 and v5 snapshots and original v1 proposal files remain unchanged. The complete intermediate provenance sidecar is `http006_intermediate_span_provenance_v2_adjudicated.jsonl`, covering all 36 spans. The final audit manifest is `http006_intermediate_span_audit_manifest_v3.json`.

## Final integrity recheck

The SHA-256 implementation passed the standard `abc` and 56-byte multi-block test vectors. For every one of the eight pinned source contexts, the Git blob SHA-1 matched the content returned for the immutable commit; the stored section excerpt occurred in the raw document; all 36 proposition spans and paragraph contexts matched their recorded code-point offsets exactly; and the full-document, section, paragraph and proposition SHA-256 values matched the recomputed values. All 20 previously ratified provenance rows also passed the same checks. No claim-to-proposition links or temporal/causal relations were inferred by this span ratification. Tests were authored but not executed; no CI was run.
