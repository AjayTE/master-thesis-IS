# Annotation codebook v1.1-working

This codebook translates the earlier pilot lessons into an explicit, batch-usable schema. It is a working continuation, not a claim that the unavailable v2.2 file has been compared line-by-line.

## Core principle

Code the smallest meaningful proposition that can be interpreted without severing its context. Preserve the source wording. Do not silently rewrite lowercase `should` as uppercase BCP 14 `SHOULD`.

## Unitisation

A unit is one proposition or discourse move. Split a comment when it performs distinct functions (for example, describes a technical risk, proposes a normative requirement, and suggests an alternative mechanism). Retain common `source_record_id` and sequential `unit_order` so the sequence remains reconstructable. Do not split so finely that actor, target or condition becomes uninterpretable.

## Fields

| Field | Values / instruction |
|---|---|
| `discourse_function` | proposal; support; objection; rationale; clarification; question; decision_or_report; implementation_evidence; editorial; other; unclear |
| `stance_target` | proposed_normative_change; technical_claim; process_decision; other; none |
| `stance` | supports; opposes; qualifies_or_mixed; asks_or_unclear; not_applicable |
| `actor` | Exact role/person/system governed by the proposition; `unspecified` if not recoverable |
| `actor_role` | client; origin_server; intermediary; recipient; sender; implementer; working_group; editor; other; unclear |
| `is_normative_candidate` | yes; no; uncertain |
| `modal_surface` | Exact text, preserving case and negation; blank if absent |
| `modal_normalized` | obligation; prohibition; recommendation; recommendation_against; permission; discretion; capability; descriptive; unclear |
| `action` | Minimal verb phrase, preserving polarity |
| `object` | What the action applies to |
| `scope` | Method, message type, implementation context, deployment condition or other applicability domain |
| `condition` | Explicit exception / trigger; `none_stated` where appropriate |
| `polarity` | positive; negative; conditional; mixed; unclear |
| `change_dimension` | modal; actor; action; object; scope; condition; polarity; rationale; structure; status; no_normative_change; multiple |
| `temporal_status` | proposed; supported; opposed; under_discussion; decided; incorporated; rejected; superseded; unresolved; unknown |
| `rationale_type` | interoperability; security; implementation_behavior; semantic_consistency; deployability; simplicity; compatibility; editorial; other; none |
| `evidence_basis` | direct_quote; paraphrase; analyst_inference; external_measurement; unknown |
| `confidence` | 1–3, where 1 = uncertain, 2 = plausible, 3 = strongly supported by local context |

## Modal handling

- Record exact case and spelling (`SHOULD NOT`, `should not`, `MUST`, etc.).
- Separate `modal_surface` from `modal_normalized`.
- Mark uppercase BCP 14 expressions as surface candidates, not automatically valid normative statements; read the surrounding specification/context and applicability of RFC 8174.
- Lowercase forms may be ordinary prose, quotations or informal recommendations. Do not normalize them to a BCP 14 force without evidence.
- If a requirement is expressed without an explicit modal keyword, it can still be a normative candidate; explain why in `adjudication_note`.

## Stance vs discourse function

A comment can be a proposal while its author's stance toward the proposition is support, opposition or qualification. Code these fields independently. A comment can quote another participant; use `author` for the writer and `attributed_actor` for the speaker whose position is reported.

## Agreement and adjudication

Independent annotators use frozen source excerpts and the same codebook version. Keep original labels. Do not compute reliability until unit matching is complete. Report per-field agreement and label prevalence. Adjudication produces a separate `adjudicated_*` value with a written reason and supporting evidence IDs.
