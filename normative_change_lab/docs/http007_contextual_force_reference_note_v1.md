# HTTP-007 — Context-inherited normative-force reference design v1

**Status:** source-grounded reference candidate package; all five candidates remain pending researcher review and are not gold.

## 1. Why the surface span is not the whole proposition

The focal RFCXML list item has no local BCP 14 modal token. Its normative force is inherited from the preceding paragraph:

`A cache &MUST-NOT; store a response ... unless:`

The proposition therefore has two linked textual spans:
- the target list item (the local surface span for the status-code-understanding condition);
- the enclosing paragraph that supplies the prohibition.

The third layer—the complete seven-item list—is retained as a hash-and-offset reference into the immutable version-context row, rather than copied again into each candidate. The target item and force-bearing paragraph remain available as exact surfaces, and each has a separately verifiable source location. The proposed force is **prohibition**, the actor is **cache**, the action is **store**, and the object is **response**. The item is not annotated as a standalone obligation to understand every status code.

## 2. Logical representation

The enclosing form is:

`MUST-NOT store(response) UNLESS C1 AND C2 AND C3 AND C4 AND C5 AND C6 AND C7`

All seven top-level list items are conjunctive preconditions. The seventh item is itself a nested disjunction: the response must satisfy at least one of the listed freshness/cacheability alternatives. These are necessary preconditions inside an exception to a prohibition; their satisfaction is not, on its own, a positive grant of permission to store. The representation therefore records the one-way reading `NOT(C1 AND ... AND Cn) IMPLIES MUST NOT store`, not the inverse implication `C1 AND ... AND Cn IMPLIES MAY store`.

The focal condition differs by version:

| Version | Focal C3 |
|---|---|
| PR base | `cache_understands_response_status_code` |
| PR head | `(must_understand_present OR status_code_in_{206,304}) IMPLIES cache_understands_response_status_code` |
| Merge result | Same focal expression as PR head; distinct commit/version record |
| RFC 9111 §3 | `(status_code_in_{206,304} OR must_understand_present) IMPLIES cache_understands_response_status_code` |

The RFC 9111 wording reverses the order of the disjuncts but preserves the trigger logic. Importantly, other conditions in the full storage list are not verbatim identical between the PR draft and the published RFC: the treatment of the shared-cache private directive and the alternatives in the nested freshness list are refined. The relation proposed here is therefore restricted to the focal status-understanding condition, not the entire cache-storage rule.

RFC 9111 §3 also states that a cache extension can override any of the listed requirements. The candidate package stores this as a separate contextual qualifier rather than absorbing it into the target list item.

## 3. Source coverage

The package contains five version-specific candidates, ordered from predecessor standard through draft history to published outcome:
- PR base commit `ddc769a6954324e481a49bf6a04692eb8c4763c4`;
- PR head commit `93f0cace285ab9496d09ca4ec9e6a89a69268055`;
- merge result `cd4b9f59c7642bf3aacc2abb418ee9462ec9c750`;
- published predecessor RFC 7234 §3 (June 2014);\n- published outcome RFC 9111 §3 (June 2022).

For each draft version, the candidate JSONL preserves the exact RFCXML focal list item and enclosing MUST-NOT paragraph, a non-duplicating hash-and-offset reference to the full seven-item list, a paraphrased condition inventory, Git blob SHA-1, full-source SHA-256, source line ranges, and Unicode code-point offsets into the version-context excerpt. The head and merge point to the same section blob and the same focal section text, but are retained as distinct version states.\n\nThe predecessor RFC 7234 reference is stored separately in `HTTP-007/published_standard_contexts_v1.jsonl` using the RFC Editor plain-text source. Its list has six top-level conditions, not seven: C1 contains two conjunctive method predicates, C2 is the focal status-understanding condition, and C6 contains six disjunctive freshness/cacheability alternatives. For every version, the conditions are necessary preconditions only; satisfying them does not independently create a MAY to store. The excerpt and focal/context spans are hashed and line-located; no full-document digest or Git blob SHA is claimed for this published text source.

The published RFC candidate uses the RFC Editor's rendered HTML source. It records exact source text and extracted line ranges (focal bullet line 247; list lines 241–260; override note line 261), but it does not claim a Git blob SHA, raw-HTML digest, or commit-pinned RFCXML offsets.

## 4. Review boundary

All five records are `pending_researcher_review_not_gold`. No record has been copied into the adjudicated proposition set. Review should decide whether:
1. the focal list item is the correct target span;
2. the enclosing paragraph is the correct source of inherited force;
3. the entire list should be treated as an AND of seven top-level conditions, with C7 as a nested OR;
4. the base-to-head relation is an applicability narrowing of the status-understanding precondition;
5. RFC 7234 §3 is accepted as the predecessor-standard checkpoint, with its own six-condition list structure;\n6. the RFC 9111 formulation is a logically aligned, non-verbatim successor for this focal condition, without overclaiming identity of the complete storage rule.

The machine-readable records and schema are `../corpus/experiments/proposition_reference_audit_v1/http007_contextual_force_reference_v1.jsonl` and `../schemas/http007_contextual_force_reference_candidate.schema.json`. No proposition-level gold or performance result is claimed here.


## 5. Version-specific list structure and focal trajectory

| Version | Top-level unless-conditions | Focal status-understanding condition | Nested freshness alternatives |
|---|---:|---|---:|
| RFC 7234 §3 | 6 | C2: unconditional | 6 under C6 |
| PR #241 base | 7 | C3: unconditional | 6 under C7 |
| PR #241 head | 7 | C3: conditional on must-understand or status 206/304 | 6 under C7 |
| PR #241 merge | 7 | Same as head; separate version state | 6 under C7 |
| RFC 9111 §3 | 7 | Same logical trigger as head/merge, reversed disjunct order | 7 under C7 |

The structure is version-specific: a system must not transfer the head/merge/RFC 9111 list structure backward to RFC 7234, or mistake equality of the focal condition for equality of the complete storage rule.
