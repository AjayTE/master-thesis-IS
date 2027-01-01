# Independent proposition annotation protocol v1

**Status:** 42-unit blind packet built; awaiting two independent annotator passes. Created 2027-01-01. No first-pass labels, agreement statistics or proposition reliability results exist yet.

## Purpose

Two annotators independently identify every normative proposition in a frozen set of technical-standard source windows and annotate exact spans and normative dimensions. This task is separate from the existing 114-unit discourse A/B reliability study and separate from the 82-row researcher-adjudicated proposition reference layer.

The 82 existing researcher-ratified proposition references are used only in the researcher-held alignment key to check coverage after blind annotation. They are not exhaustive gold, and they must not be shown to annotators. Annotators should identify all normative propositions in each window, including those not previously registered.

## Source-window inventory

The packet contains 42 annotation units:

| Source mode | Count | What the annotator receives |
|---|---:|---|
| Commit-pinned source text windows | 37 | Exact embedded text, UTF-8 SHA-256, source offset instructions |
| Published-standard text excerpts already materialized in the repository | 2 | Exact embedded text, UTF-8 SHA-256, source offset instructions |
| Official RFC locator-only tasks | 3 | Official RFC URI and exact section/line locator; annotator retrieves text and returns a verbatim quotation and line locator |

The 37 commit-pinned windows consist of the original 34 source-context rows plus three supplementary sections from immutable commits: HTTP-003 `response.cacheability` (commit `5c377a6...`), HTTP-004 `media.type.reg` and `attack.injection` (commit `efb66fc...`). They are separate source windows within already represented versions, not new versions.

The two embedded published-standard excerpts are the HTTP-007 RFC 7234 predecessor context and HTTP-010 RFC 9110 §11.6.1 context. The three locator-only tasks are RFC 9110 §4.1 for HTTP-004, RFC 9110 §13.1.4 for HTTP-006, and RFC 9111 §3 for HTTP-007. They are stable official RFC Editor locators, but their text is not embedded or locally hashed in this packet. Do not mix their annotation offsets with the inline-source character-offset denominator. Their quotations and line locators require separate verification after submission.

**Count reconciliation:** the cumulative v6 proposition manifest reports 39 source-context excerpts, including 37 commit-pinned rows and two published-standard excerpts. Direct enumeration of the base context files yielded 34 commit-pinned rows plus two published excerpts. Three supplementary section windows from the same immutable commits bring the embedded source-window inventory to 39 text excerpts (37 commit-pinned plus two published). Three locator-only RFC tasks are additional annotation units beyond those 39 excerpts. This is now reconciled at the level of annotation windows; supplementary windows do not increase the number of unique version states.

**HTTP-004 locator correction candidate:** an existing RFC 9110 provenance record cited §2.3 for the URI-length recommendation. The RFC Editor text places that recommendation in §4.1, lines 968–972; §2.3 is titled “Length Requirements”. The external task uses §4.1, and the researcher source master preserves the earlier §2.3 locator as a correction candidate. The earlier source record is not silently rewritten by this annotation package.

## Blinding and distribution

Annotator A and annotator B receive the same 42 opaque annotation IDs in different deterministic orders. Each packet contains only an annotation ID, source mode, and either the exact source text/hash or official locator. It does not expose episode IDs, version IDs, commits, source-record IDs, evidence IDs, claim IDs, proposition IDs, requirement-family IDs, researcher decisions, or existing gold fields.

The repository is public. This is operational blinding, not technical access control. Distribute only the individual annotator packet file to each annotator. Do not give annotators repository access, the source-window master, v6 gold, alignment key, source provenance sidecars or researcher manifest until both independent annotation passes are returned and locked.

Each annotator must work independently and must not consult the other annotator or model predictions. Preserve the submitted JSONL exactly; malformed spans should be returned for clarification or recorded as invalid, not silently repaired.

## Unit and task

For each source window, determine whether it contains one or more normative propositions. Annotate **all** propositions expressed in the supplied window, not only an apparent focal sentence. A proposition can be expressed by an uppercase BCP 14 term, ordinary-language wording, an imperative, a negative construction, or a contextual construction whose force is inherited from another sentence.

Use one window-level label:

- `yes`: at least one obligation, prohibition, recommendation, recommendation against, permission/option, or explicit normative/procedural instruction appears in the supplied window.
- `no`: the window contains no normative proposition; purely descriptive, definitional, syntactic, historical, explanatory or informative statements belong here.
- `uncertain`: the decision requires context or interpretation that is unavailable, or the boundary/force cannot be determined reliably. Explain what is missing.

Do not infer normativity from a keyword alone. `can`, `could`, `may`, `should` and similar words may be descriptive, permissive or normative depending on context and encoding. Do not infer semantic equivalence between differently encoded terms solely from wording.

## Proposition spans

For each proposition, select the smallest complete source span that expresses its operative requirement. Include the modal/operative wording and enough syntax to make actor, action and object intelligible. Do not include an entire surrounding list unless the requirement itself spans the list.

For embedded source windows, offsets are zero-based Python Unicode code-point offsets into the exact `source_text` value; `span_end` is exclusive. `surface_text` must equal `source_text[span_start:span_end]` exactly. Preserve XML entities, punctuation, whitespace and source spelling. Do not normalize before selecting offsets.

For a locator-only external task, quote the exact operative source span and provide the RFC Editor line locator. Set `span_start` and `span_end` to null and use `official_source_line_locator` as the offset unit. Do not invent character offsets for text not embedded in the packet.

## Normative dimensions

For every proposition, annotate:

| Field | Instruction |
|---|---|
| `force` | obligation, prohibition, recommendation, recommendation_against, permission, permission_or_option, descriptive, or unclear |
| `modal_surface` | Exact modal/operative expression, or null when implicit |
| `modal_encoding` | RFCXML entity, plain text, implicit, non-modal operative construction, or unknown |
| `actor` | Entity bound, advised, permitted or addressed; null if unsupported |
| `action` | Required/recommended/permitted action, preferably a concise verb phrase |
| `object` | Entity or activity affected by the action, when identifiable |
| `scope` | Applicable protocol, implementation, message, resource, role or other scope |
| `condition` | Trigger, applicability constraint or antecedent, if stated |
| `polarity` | positive, negative, mixed or unclear |
| `exception` | Explicit exception or null |
| `context_dependency` | Whether the proposition's force depends on inherited/cross-sentence/cross-paragraph context |

Use null when a field is not expressed or cannot be reliably determined. Use `unclear` only when the text gives some basis but the value remains genuinely ambiguous. Do not turn missing context into a guessed actor or force.

### Inherited force and context

When a list item, bullet or sentence inherits force from an enclosing rule, annotate the target item as the proposition span and record the force-bearing antecedent in `force_context_text` and its offsets (for inline sources). Example patterns include a list item beneath an enclosing `MUST NOT ... unless` sentence, or a sentence introduced by “similar considerations apply”. Do not copy the whole list as one proposition merely because the force paragraph governs it.

If the exact antecedent is outside the supplied window, mark `context_dependency` as `uncertain` or `other_context`, explain the missing context and do not invent inherited force. Do not treat satisfying a necessary precondition as an independent positive permission.

## Confidence and notes

Use `high`, `medium` or `low` confidence for each proposition and for the window-level decision. In notes, state only concise reasons for difficult boundaries, implicit force, context dependencies or uncertain labels. Do not add hidden source identities or speculation about adoption/consensus.

For `no` and `uncertain` labels, `propositions` must be empty. For `uncertain`, populate `uncertainty_reason`. If source text is unreadable or inaccessible in a locator-only task, mark uncertain and explain the retrieval failure rather than guessing.

## Reliability and adjudication workflow

1. Distribute annotator A and annotator B packets separately. Each annotator completes all assigned units independently.
2. Lock both raw submissions and verify packet IDs/coverage and hashes before comparison.
3. Validate inline span offsets and hashes; validate external quotations against the official RFC source and line locator.
4. Compute agreement before adjudication: window-label confusion matrix, raw agreement and Cohen's κ; span exact-boundary precision/recall/F1 and token/character-overlap sensitivity; fieldwise exact agreement and nominal κ for force/categorical fields; weighted κ only for genuinely ordinal fields.
5. Report embedded-text and locator-only results separately. Also report per-episode and per-window-family results, and cluster repeated versions/near-identical contexts rather than treating all rows as independent.
6. Only after first-pass agreement is frozen may a researcher adjudicate disagreements, compare to the 82-row existing reference layer, extend the proposition set or update provenance. Preserve both raw annotator submissions and all adjudication decisions.

The 82-row researcher-led, AI-assisted existing layer is not an independent annotator and must not be counted as one. Existing gold is a coverage reference and comparison target, not a substitute for the independent annotation passes.

## Files and reproducibility

- `annotator_a_blind_v1.jsonl` and `annotator_b_blind_v1.jsonl`: share separately with annotators.
- `source_windows_master_v1.jsonl`: researcher-only complete source-window and source provenance inventory.
- `researcher_gold_alignment_key_v1.jsonl`: researcher-only mapping from existing proposition IDs to opaque window IDs and exact/locator matches.
- `researcher_source_window_manifest_v1.json`: researcher-only file hashes, counts and source-count reconciliation.
- `annotation_response_schema.json`: response shape for returned annotations.
- `build_independent_proposition_annotation_batch.py`: deterministic packet and alignment-key builder using only local frozen files.

The builder computes SHA-256 over exact UTF-8 source text, uses deterministic FNV-1a ordering to shuffle packet rows, and emits both blind packets and the researcher alignment key. Opaque annotation IDs are stable hashes of researcher source-window keys. Tests are authored but not executed. No annotator labels, reliability results or adjudication outcomes are present yet.