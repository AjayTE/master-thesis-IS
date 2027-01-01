# HTTP-004 proposition-lineage review — batch 1 ratification

**Decision date:** 2027-01-01  
**Status:** Five relations researcher-ratified; four relations remain pending.

The user explicitly ratified all five relations in review batch 1, accepting each as proposed:

| Relation | Accepted interpretation |
|---|---|
| HTTP-004-LREL-001 | RFC 7230 request-line recommendation is reframed as an HTTP-URI recommendation. |
| HTTP-004-LREL-002 | RFC 7230 request-line recommendation is reframed as an HTTPS-URI recommendation. |
| HTTP-004-LREL-003 | The HTTP-scheme recommendation is consolidated into the general URI recommendation. |
| HTTP-004-LREL-004 | The HTTPS-scheme recommendation is consolidated into the general URI recommendation. |
| HTTP-004-LREL-005 | The general URI recommendation is retained unchanged at the upstream-merge checkpoint. |

The adjudicated relation layer and decision ledger are recorded separately from the original proposal. The proposal file remains unchanged, with all nine candidates still marked pending in that historical proposal artifact. The four batch-2 relations (LREL-006 through LREL-009) remain pending and are not promoted by this decision.

This ratification concerns temporal proposition lineage only. It does not change proposition spans, modify the 46-record adjudicated proposition reference set, imply independent proposition-span annotation, or establish that the overall five-case benchmark is complete. It also does not alter HTTP-004's underlying change record status pending a later complete lineage reconciliation.

## Artifacts

- `corpus/experiments/proposition_reference_audit_v1/http004_proposition_lineage_relations_v1_adjudicated.jsonl`
- `corpus/experiments/proposition_reference_audit_v1/http004_proposition_lineage_decisions_v1.jsonl`
- `schemas/http004_proposition_lineage_adjudicated_relation.schema.json`
- `schemas/http004_proposition_lineage_decision.schema.json`
- `tests/test_http004_proposition_lineage_batch1_adjudicated.py`

The integrity test is authored but has not been executed in this environment.
