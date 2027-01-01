# HTTP-010 proposition-reference review brief v1

**Status:** source-grounded reference proposal; all twelve normative proposition candidates remain pending researcher review and are not gold.

## Research purpose

HTTP-010 is the negative control for normative-rule-change detection. PR #438 adds an interoperability warning and a Changes-section entry. The focal WWW-Authenticate grammar and three BCP 14 requirements are unchanged across the PR base, PR head and merge result, and are retained in RFC 9110 §11.6.1.

The reference package separates three normative requirement families, the grammar production as a syntactic comparison (not a deontic proposition), and the informative warning as a documentary addition, not a normative rule.

## Three proposed requirement families

| Family | Force | Actor | Action | Condition |
|---|---|---|---|---|
| `HTTP-010-FAM-SERVER-401-MUST-CHALLENGE` | obligation | server | send WWW-Authenticate containing at least one challenge | generating a 401 response |
| `HTTP-010-FAM-SERVER-MAY-OTHER-RESPONSES` | permission | server | generate WWW-Authenticate | other response messages, to indicate credentials might affect the response |
| `HTTP-010-FAM-PROXY-MUST-NOT-MODIFY` | prohibition | proxy | modify WWW-Authenticate fields | forwarding a response |

Each family has four source-version candidates: PR base, PR head, merge result and RFC 9110. This gives twelve version-specific candidates. The three draft snapshots preserve exact RFCXML text, Git blob SHA-1, full-document SHA-256, source offsets, line locators and section-context hashes. RFC 9110 candidates use RFC Editor text-extraction lines and do not claim a raw HTML digest or Git blob.

## Five proposed researcher decisions

1. **Keep the three BCP 14 clauses as three distinct requirement families.** They concern different actors/actions and have different deontic force.
2. **Treat each requirement as unchanged across PR base, head and merge.** Do not mistake the informative paragraph or Changes entry for a normative-rule change.
3. **Treat the RFC 9110 clauses as published continuations of the same families.** The MUST and MAY wording is aligned; the proxy clause is rendered as “WWW-Authenticate header fields” rather than the RFCXML draft's “WWW-Authenticate fields”. Preserve this lexical refinement rather than claiming exact string identity.
4. **Represent `WWW-Authenticate = #challenge` as an unchanged grammar production, not as a fourth deontic proposition.**
5. **Represent the interoperability warning as a separate informative/documentary change.** It is absent from the PR base, added in the head, retained in the merge and RFC 9110. The draft spells “recognise”; the published RFC spells “recognize”. Neither adds a BCP 14 requirement.

## Source and logic caveats

- The PR head and merge result have the same section blob and content, but remain distinct version states.
- The grammar production and ordered BCP 14 token sequence are unchanged in the three commit-pinned sources; RFC 9110 retains the same grammar line and corresponding three requirements.
- The final RFC's proxy clause includes “header” before “fields”. Compare actor, action and force semantically; do not score this as a verbatim match.
- The informative sentence says the form “might not be interoperable”; modal-like prose is not enough to make it a BCP 14 requirement. Its function is explanatory.
- All twelve candidate propositions remain `pending_researcher_review_not_gold`. No HTTP-010 proposition has yet been added to cumulative gold v3.

## Files

- `../corpus/experiments/proposition_reference_audit_v1/http010_unchanged_rule_candidates_v1.jsonl`
- `../corpus/experiments/proposition_reference_audit_v1/http010_document_comparison_v1.jsonl`
- `../corpus/experiments/proposition_reference_audit_v1/http010_documentary_change_v1.jsonl`
- `../corpus/episodes/HTTP-010/http010_versioned_requirement_contexts_v1.jsonl`
- `../schemas/http010_unchanged_rule_candidate.schema.json`
- `../tests/test_http010_negative_control_reference_v1.py`
