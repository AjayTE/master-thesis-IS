# HTTP-006 intermediate-version proposition-span audit — proposal v1

**Status:** Source audit complete; all 36 candidate proposition spans and their provenance remain pending researcher ratification. The cumulative v4 gold is unchanged at 46 records (13 for HTTP-006).

## Purpose

The existing HTTP-006 reference set has four focal requirement families at VERSION-001, VERSION-002 and VERSION-011, plus the published RFC outcome. The eight pinned contexts VERSION-003 through VERSION-010 had source snapshots but no proposition-span references. This audit closes the *source-span identification* work for those eight contexts without treating a pinned section excerpt as if it were already adjudicated proposition gold.

## What was checked

The exact RFCXML file was fetched from each immutable `httpwg/http-core` commit URL. All eight Git blob SHA-1 values match the existing version-context manifest; all eight stored section excerpts match the raw pinned XML character-for-character; and all 36 proposed spans are exact substrings of the corresponding raw file. Full-document SHA-256 values, code-point offsets, line ranges, paragraph context, section anchors and existing episode evidence/source pointers are recorded in the provenance proposal sidecar.

The proposed set contains:
- 32 repeated source-specific spans: four existing focal requirement families (evaluation, prohibition, response, validator) at each of the eight snapshots.
- Four additional anomaly spans: the literal `If-Modified-Since` MUST-ignore sentence at VERSION-004 through VERSION-007.
- Nine review decisions arranged in two batches (five decisions, then four).

No proposition, evidence, source-record, version-context or adjudicated crosswalk file was modified. Candidate records use `annotation_status=unresolved`; provenance rows use `pending_researcher_review`.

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

The pending decision ledger groups the 36 candidate spans into nine coherent decisions:
1. VERSION-003 core proposition set (four spans).
2. VERSION-004 core proposition set (four spans).
3. Repeated If-Modified-Since anomaly, VERSION-004–007 (four spans).
4. VERSION-005 core proposition set (four spans).
5. VERSION-006 core proposition set (four spans).
6. VERSION-007 core proposition set (four spans).
7. VERSION-008 core proposition set (four spans).
8. VERSION-009 PR-base core proposition set (four spans).
9. VERSION-010 upstream-sync core proposition set (four spans).

Batch 1 contains decisions 1–5; batch 2 contains decisions 6–9. A decision ratifies only the listed candidate spans for that source checkpoint. It does not by itself establish the temporal relation, causal adoption, or a full claim-to-proposition link. Those relations remain separately adjudicated.

## Files

- `http006_intermediate_proposition_span_candidates_v1.jsonl` — 36 unresolved proposition candidates.
- `http006_intermediate_span_provenance_v1_proposed.jsonl` — 36 exact source-provenance rows.
- `http006_intermediate_span_decisions_v1_proposed.jsonl` — nine pending decision bundles.
- `http006_intermediate_span_audit_manifest_v1.json` — counts, raw-source integrity checks and correction notes.

## Scope and limitations

This is proposition-span coverage, not independent annotation reliability. The candidate records reuse the existing episode evidence IDs as source pointers; repeated pointers do not count as independent evidence. The decision to ratify a span is separate from the decision to ratify lineage edges. The eight contexts also have different branch/merge roles, so version order alone is not a sufficient temporal graph.

**No candidate is promoted to gold in this proposal.** The 46-record cumulative reference set and the 13 HTTP-006 adjudicated records remain untouched.
