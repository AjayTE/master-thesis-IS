# Inherited results and provenance ledger

**Status:** transparent carry-over record; not a substitute for re-opening raw project artefacts.

The following quantities and findings were recorded in the prior working sessions. They are retained so the project does not discard work already completed. The associated local files and raw Git bundle are not currently mounted in this execution environment, so these figures are **inherited results** and should be re-verified against the original manifests before final publication.

## Corpus discovery (reported previously)

| Measure | Inherited value | Interpretation / limitation |
|---|---:|---|
| Commits affecting XML | 5,227 | Repository-history census result |
| Likely HTTPbis specification XML commits | 3,025 | Path-based heuristic; may miss non-XML sources |
| Historical XML paths | 856 | File inventory |
| PR integration merge candidates | 433 | Pull-request integration candidates |
| PRs with net spec XML changes | 433 | First-parent net integration view; not all development discussion |
| Commits with likely uppercase BCP 14 keyword changes | 852 | Heuristic signal, not semantic gold labels |
| Issue-linked commit references | 773 | Issue links are candidate-generation evidence, not causal proof |

## Candidate triage (reported previously)

| Measure | Inherited value |
|---|---:|
| Candidates screened | 433 |
| Net-diff uppercase BCP 14 signal | 165 |
| Ancestry-only BCP 14 signal | 60 |
| Deterministic review batch | 60 |
| Git/diff errors or truncations in that run | 0 |

The earlier notes further state that the review batch used seed `20261230`, with up to 30 net BCP 14 candidates, 15 ancestry-only candidates, 10 semantic/scope candidates and stratified audit remainder. Candidate ranks were screening priorities, not probabilities.

## First episode: GET and DELETE request content

The prior reconstruction identified this sequence:

- Issue #202 opened 2019-03-19 by Evert: ambiguity around the meaning of request content on GET/DELETE and possible stronger normative wording.
- IETF 104 HTTP Core meeting minutes: decision to strengthen GET language and open a separate issue to discuss DELETE.
- Issue #258 opened 2019-09-30 as a separate DELETE discussion.
- PR #250 introduced and merged the GET wording.
- PR #300 introduced and merged the DELETE wording.
- Prior local history inspection identified the DELETE recommendation being introduced, removed during the earlier PR #250 line of work, and later reintroduced in the separate PR #300, with some security rationale trimmed before merge.

Specific commit prefixes recorded in the earlier reconstruction:

`11a5c88a`, `b88a2bdd`, `e5fbb43d`, `2ec16df9`, `b537743e`, `3685a0bd`, `e8efc4d5`, `f34f6774`, `bfc79b8d`, `4972b14d`, `45a9f59a`, `09a5aae2`.

The prior analysis distinguished PR integration merges from upstream sync merges and compared PR merge commits against their first parents to isolate net PR changes. That detail should be re-run against the original bundle before publication.

## Annotation carry-over

Earlier working sessions report:

- A collaborative human–LLM annotation pilot of 26 atomic units across a 12-record calibration sample, plus six supplementary records.
- A second annotator independently produced 21 annotation units across 12 source records.
- The two sets differ in segmentation and some construct interpretations. They are not a clean inter-human reliability sample because the first set was collaboratively developed with model assistance.
- A fresh independently double-coded subset is needed for an interpretable inter-human agreement analysis. Existing materials should be reconciled, not overwritten.

## Provenance rules

All inherited counts and commit-level claims must be labelled `inherited_prior_session` until matched to original raw artefacts. Public primary-source facts collected in this new workspace are separately marked `web_primary_source`. Hypotheses about the other candidate episodes remain `provisional_candidate`.
