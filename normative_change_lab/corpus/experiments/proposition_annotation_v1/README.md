# Independent proposition annotation v1

**Status:** 42-unit blind packet built; awaiting independent annotator returns.

- [Protocol](../../docs/independent_proposition_annotation_protocol_v1.md)
- `annotator_a_blind_v1.jsonl` and `annotator_b_blind_v1.jsonl` — share separately with annotators
- `source_windows_master_v1.jsonl` — researcher-only source registry
- `researcher_gold_alignment_key_v1.jsonl` — researcher-only 82-row coverage alignment
- `researcher_source_window_manifest_v1.json` — source and hash inventory
- [`annotation_response_schema.json`](annotation_response_schema.json) — response contract
- [Shared response schema](../../../schemas/independent_proposition_annotation.schema.json)
- [Deterministic packet builder](../../../scripts/build_independent_proposition_annotation_batch.py)
- [Integrity tests](../../../tests/test_independent_proposition_annotation_package_v1.py) (authored; not executed)

The packet contains **39 inline hash-identified text windows** (37 commit-pinned source windows, including three supplementary sections, plus two published-standard excerpts) and **three official RFC locator-only tasks**. All 82 current proposition references align to one of these windows: 80 exact embedded-text matches and two external locator matches.

The previous source-count discrepancy is reconciled by adding three supplementary section-level excerpts from commits already represented in the source portfolio. They are not new version states. The three external locator-only tasks have no embedded text hash and must be scored separately.

HTTP-004 includes a correction candidate: the URI-length recommendation cited previously as RFC 9110 §2.3 is located in RFC 9110 §4.1, lines 968–972. The older source locator remains preserved in the master record.

Do not share master/key/manifest files with annotators before both first-pass annotations are locked. The repo is public; blinding depends on distributing only the individual packet files.

No independent annotation submissions or reliability results have been collected yet; the package is ready for separate distribution to two annotators.
