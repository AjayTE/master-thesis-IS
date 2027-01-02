# HTTP-003 — Cache validation failures and the transformation of a MAY into prose

**Status:** exact version lineage verified from the pre-change parent through the PR merge result and checked against RFC 9111 §4.3.3. The lower-case `can` wording's exact normative equivalence to BCP 14 `MAY` remains an interpretive question.

Issue #462 (opened 8 October 2020) concerns cache behavior when a 5xx response is received during validation. Its author proposes that the existing uppercase `MAY` be written in prose and that retrying the validation request be added as another option.

The initial feature-branch patch (8bc0ea53, 9 October) implements both changes: `&MAY;` becomes lower-case `can`, and retry is added. Two upstream synchronization merges preserve that wording. However, the PR base on 29 October still contains `&MAY;`; when the feature branch merges that upstream base in c3fbc4e2, the resulting section again uses `&MAY;` while retaining retry and the stored-response constraints qualification. The final review-revision commit (5c377a6f, 12 November) changes it back to `can`, retaining both retry and the constraints qualification. PR merge result 417261ca preserves that final text. RFC 9111 §4.3.3 (June 2022) publishes the same focal wording.

This creates a non-monotonic branch-history sequence in modal surface form: `MAY → can → MAY → can`. The middle reintroduction is tied to upstream branch integration, not evidence of a separate normative decision. The sequence illustrates why a PR aggregate diff or one commit cannot stand in for the full version history.

**Evidence coverage is asymmetric.** The normalized snapshot has 19 records, but only four text-bearing contributions: the issue description, PR description and two inline review comments. The review submissions have empty bodies; the two inline comments contain the same one-line suggested change. There are two approval and two commented review submissions. This is sufficient for a version-history case, but not for a robust discourse-classification evaluation.

The change also raises a semantic question: the issue explicitly requests that `MAY` be expressed in prose, but the captured discussion does not contain substantive argument about whether ordinary-language `can` preserves exactly the same deontic permission. The added retry option is a separate, directly observable change. The case study therefore separates modal surface transformation, action-option expansion and the interpretation of normative force.

See `analysis/case_study_analysis_v1.md` and `versioned_requirement_contexts_v1_1.jsonl` for the detailed reconstruction and immutable source excerpts.

## Sources

- Issue #462: https://github.com/httpwg/http-core/issues/462
- PR #468: https://github.com/httpwg/http-core/pull/468
- Initial change: https://github.com/httpwg/http-core/commit/8bc0ea53faf2cafc076315bd56541781743781e2
- Upstream merge: https://github.com/httpwg/http-core/commit/c3fbc4e25bd8d6e144aeeeb0b4bab714eb6b80b4
- Review revision: https://github.com/httpwg/http-core/commit/5c377a6f720fef7e485ae59282399e0770d119ea
- PR merge result: https://github.com/httpwg/http-core/commit/417261caf72d519a0ad619477d505acc6338899e
- RFC 9111 §4.3.3: https://www.rfc-editor.org/rfc/rfc9111.html#section-4.3.3
