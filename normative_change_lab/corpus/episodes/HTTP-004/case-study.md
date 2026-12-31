# HTTP-004 — Generalising the 8,000-octet URI-length recommendation

**Status:** exact PR base, initial HTTP/HTTPS edits, relocation commit, upstream merge, change-note commit, final branch head and PR merge text are source-verified. The final recommendation is confirmed in RFC 9110 §2.3. The 20-unit discourse batch is now dual-annotated and has completed researcher-led, AI-assisted adjudication. First-pass agreement (before adjudication) was 90.0% for primary move (κ=0.886), 70.0% for relation to change (κ=0.643), and 50.0% for reply relation (κ=0.167); exact agreement across all seven dimensions was 2/20. The complete dimension-level results and adjudicated exports are in `annotation_batches/HTTP-004-discourse-v1/adjudication_v1/`.

Issue #169 (opened 11 November 2018) argues that the existing 8,000-octet request-line recommendation was intended to encourage support for longer URIs. The issue author proposes moving the guidance into HTTP Semantics and initially phrases it in terms of HTTP(S) URIs. The discussion later records a modified proposal to cover all URI schemes.

The initial PR commit adds separate uppercase `&RECOMMENDED;` paragraphs to the HTTP and HTTPS URI scheme sections. On 4 September 2019, a relocation commit removes both and adds one recommendation in the general Uniform Resource Identifiers section: support URIs with lengths of 8000 octets in protocol elements. The modal surface remains unchanged; the object and scope are generalized. The document explicitly notes that serialized structures such as HTTP/1.1 request lines can be larger than the URI itself.

Reviewers discuss whether the limit should be tied to scheme names, where it belongs in the document, and whether the edit should be noted as a normative change. A 30 September commit adds a change-log note. The final PR branch head and merge result contain the same target-section blob. RFC 9110 §2.3 retains the generalized uppercase RECOMMENDED wording.

Eight immutable source contexts are stored in `versioned_requirement_contexts_v1_1.jsonl`. See `analysis/case_study_analysis_v1.md` for the detailed reconstruction and the formal distinction between modal continuity and scope generalisation.

The 20-unit discourse annotation batch in `annotation_batches/HTTP-004-discourse-v1/` has independent A/B first-pass labels, a frozen agreement report, and completed researcher-led, AI-assisted adjudication. Original A/B labels are preserved separately from the adjudicated dataset; adjudication is not a third independent annotation.

## Sources

- Issue #169: https://github.com/httpwg/http-core/issues/169
- PR #243: https://github.com/httpwg/http-core/pull/243
- Initial change: https://github.com/httpwg/http-core/commit/b194a8d1040ff69a2287edbb5882f5fe50975afe
- Relocation: https://github.com/httpwg/http-core/commit/efb66fc82a3fc8402eed7521d6cf0b198d989448
- Upstream merge: https://github.com/httpwg/http-core/commit/04e2772d2a2dce427e86c6853c3dbeddc200cb96
- Change note: https://github.com/httpwg/http-core/commit/3307b22107b287c857e2cb2d48b26e6a6b6dc08e
- PR merge: https://github.com/httpwg/http-core/commit/2b190fc3a46f74e812a9d032a7d2626d23ef550b
- RFC 9110 §2.3: https://www.rfc-editor.org/rfc/rfc9110.html#section-2.3
