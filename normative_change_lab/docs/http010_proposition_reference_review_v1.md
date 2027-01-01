# HTTP-010 proposition-reference review brief v1

**Status:** all twelve source-grounded normative proposition candidates were researcher-ratified on 2027-01-01 and are included in cumulative adjudicated proposition reference set v4.

## Research purpose

HTTP-010 is the negative control for normative-rule-change detection. PR #438 adds an interoperability warning and a Changes-section entry. The focal WWW-Authenticate grammar and three BCP 14 requirements are unchanged across the PR base, PR head and merge result, and are retained in RFC 9110 §11.6.1.

The reference package separates three normative requirement families, the grammar production as a syntactic comparison (not a deontic proposition), and the informative warning as a documentary addition, not a normative rule.

## Three adjudicated requirement families

| Family | Force | Actor | Action | Condition |
|---|---|---|---|---|
| `HTTP-010-FAM-SERVER-401-MUST-CHALLENGE` | obligation | server | send WWW-Authenticate containing at least one challenge | generating a 401 response |
| `HTTP-010-FAM-SERVER-MAY-OTHER-RESPONSES` | permission | server | generate WWW-Authenticate | other response messages, to indicate credentials might affect the response |
| `HTTP-010-FAM-PROXY-MUST-NOT-MODIFY` | prohibition | proxy | modify WWW-Authenticate fields | forwarding a response |

Each family has four source-version propositions: PR base, PR head, merge result and RFC 9110. This gives twelve adjudicated version-specific proposition records. The three draft snapshots preserve exact RFCXML text, Git blob SHA-1, full-document SHA-256, source offsets, line locators and section-context hashes. RFC 9110 candidates use RFC Editor text-extraction lines and do not claim a raw HTML digest or Git blob.

## Five ratified researcher decisions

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
- All twelve propositions are included in `adjudicated_propositions_v4.jsonl`; the cumulative reference set now has 46 records. The 12 HTTP-010 spans use researcher-led, AI-assisted source adjudication, not independent dual annotation at proposition-span level.

## Files

- `../corpus/experiments/proposition_reference_audit_v1/http010_unchanged_rule_candidates_v1.jsonl`
- `../corpus/experiments/proposition_reference_audit_v1/http010_document_comparison_v1.jsonl`
- `../corpus/experiments/proposition_reference_audit_v1/http010_documentary_change_v1.jsonl`
- `../corpus/episodes/HTTP-010/http010_versioned_requirement_contexts_v1.jsonl`
- `../schemas/http010_unchanged_rule_candidate.schema.json`
- `../tests/test_http010_negative_control_reference_v1.py`


## Ratified outcome

The three families are linked by nine researcher-ratified temporal edges (base→head, head→merge and merge→RFC for each family). Five decisions record the family separation, unchanged draft trajectory, published-standard continuity, syntax-only treatment of the grammar, and informative-only treatment of the warning. The proxy clause's merge-to-RFC edge records the addition of “header” as a lexical refinement rather than a verbatim match.

The cumulative v4 set preserves all 34 v3 propositions unchanged and adds these 12 HTTP-010 records. Its provenance sidecar distinguishes immutable RFCXML codepoint offsets and hashes for the three draft checkpoints from RFC Editor line-based source locators for the published RFC. No raw HTML offsets or full-document digest are claimed for RFC 9110.

These twelve proposition records are researcher-led, AI-assisted source adjudications, not independently dual-annotated proposition spans. The separate A/B dialogue annotation track does not establish proposition-span inter-annotator reliability.

## Machine-readable outputs

- `../corpus/annotations/adjudicated_propositions_v4.jsonl` (46 cumulative records)
- `../corpus/annotations/http010_adjudicated_source_provenance_v1.jsonl` (12 source-specific provenance rows)
- `../corpus/annotations/http010_proposition_relations_v1.jsonl` (9 temporal lineage edges)
- `../corpus/annotations/http010_researcher_decisions_v1.jsonl` (5 researcher decisions)
- `../corpus/annotations/adjudicated_proposition_reference_set_v4_manifest.json`
