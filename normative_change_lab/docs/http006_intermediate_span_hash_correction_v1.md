# HTTP-006 intermediate-span checksum correction — 2027-01-01

## Why this note exists

During the researcher-ratification read-back for intermediate-span batch 1, the initial proposal export's SHA-256 fields were found not to reproduce the known-good full-document SHA-256 already stored for the adjacent HTTP-006 VERSION-002 source. The hash-constant generation routine used for the original proposal-time export was incorrect.

## What was and was not affected

The correction concerns digest metadata only:
- Exact proposition surface text was rechecked inside the raw commit-pinned RFCXML.
- Git blob SHA-1 values continued to match the version-context source records.
- Stored section excerpts continued to match raw pinned sections character-for-character.
- Candidate source offsets and line ranges were revalidated inside the correct section of each pinned raw file.
- The initial v1 proposal files are left unchanged as review history.

The corrected SHA-256 implementation was checked against the previously accepted VERSION-002 full-document digest: `851d8a8a3e696a770a9be688f947ee8a2e69db70ec03773c2663c66344c32447`.

## Corrected outputs

- `http006_intermediate_span_audit_manifest_v2.json` records corrected SHA-256 values for the five ratified checkpoints and raw-source integrity checks.
- `http006_intermediate_span_provenance_v1_adjudicated.jsonl` contains 20 corrected provenance rows for the ratified batch.
- `http006_intermediate_proposition_span_candidates_v1_adjudicated.jsonl` contains 20 ratified proposition rows with recomputed exact-span hashes.
- `adjudicated_propositions_v5.jsonl` is the new cumulative gold snapshot (66 records), preserving v4 (46) as its immutable predecessor.

The v1 proposed candidate/provenance files and v1 audit manifest remain preserved, but their SHA-256 values are superseded for adjudicated use. No temporal relation, claim-to-proposition relation or causal adoption claim is added by this correction.
