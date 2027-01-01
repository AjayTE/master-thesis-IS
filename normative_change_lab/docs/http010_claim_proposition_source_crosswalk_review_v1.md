# HTTP-010 claim-to-proposition/source crosswalk — review v1

**Status:** proposed; all five claim rows await researcher ratification. Prepared 2027-01-01. The twelve proposition spans and their source provenance were already researcher-ratified in the existing v4/v6 reference set; this crosswalk adds no proposition gold.

## Purpose and governing rule

This crosswalk links each episode claim to source-specific normative propositions only where the claim's declared evidence IDs exactly overlap the proposition record's evidence IDs. A direct relation is a documentary pointer, not an independent evidence vote, a semantic-entailment judgement, or evidence of consensus, adoption or causality.

HTTP-010 is the informative-only negative control: the document changes, but the focal grammar and the three BCP 14 requirements do not. The WWW-Authenticate grammar production is a syntax comparator, not a fourth deontic proposition. The interoperability warning and Changes entry are documentary changes, not a new normative requirement.

## Proposed mapping

| Claim | Direct links | Contextual links | Evidence without direct proposition pointer |
|---|---:|---:|---|
| C01 — problem and discussion | 0 | 0 | E01, E02 |
| C02 — selected informative resolution | 0 | 0 | E02, E03, E07 |
| C03 — PR version delta | 9 | 0 | E03 |
| C04 — published standard | 9 | 0 | — |
| C05 — negative-control interpretation | 9 | 0 | E01, E02, E03 |
| **Total** | **27** | **0** | **9 claim-evidence occurrences** |

All 27 proposed direct pointers reuse the twelve existing researcher-ratified proposition spans. Each of the three requirement families is represented in PR base, PR head, merge result and RFC 9110 §11.6.1. No candidate-only proposition node is introduced.

## Claim-by-claim rationale

**C01 — problem and discussion.** No proposition link is proposed. E01 and E02 are issue/discussion sources for the interoperability problem and debate; they do not identify an exact source span for one of the three normative clauses. The grammar production remains syntax, not a deontic proposition.

**C02 — selected resolution.** No proposition link is proposed. E02 discusses alternatives; E03 records the informative warning and Changes entry; E07 records two empty PR approval submissions. The selected outcome is an informative interoperability warning, not one of the three normative proposition spans. Approval metadata is procedural, not independent technical-consensus evidence.

**C03 — PR version delta.** Nine direct pointers locate the three unchanged requirement families in the PR base (E04), PR head (E05) and merge result (E05). E05 identifies two separate immutable version states even though their target section blob is identical. E03 remains an unmatched PR-diff pointer because it identifies the informative/documentary addition, not exact normative proposition spans.

**C04 — published standard.** Nine direct pointers locate the same three families in the PR head and merge (E05) and RFC 9110 §11.6.1 (E06). The RFC proxy clause says WWW-Authenticate header fields, whereas the draft says WWW-Authenticate fields. Existing researcher adjudication accepts semantic continuity of actor, action, force and forwarding condition, but not verbatim identity. RFC provenance uses RFC Editor line locators only.

**C05 — negative-control interpretation.** Nine direct pointers locate the three families across the PR base (E04), PR head and merge (E05). The claim does not declare E06, so the published RFC propositions are not added. E01–E03 remain discussion and PR-diff sources without exact proposition-span overlap. The pointers do not independently prove the analyst interpretation.

## Evidence-to-version trace safeguards

- E04 maps to PR base 298e0ce67e793dddea0fb4a29419a7f3660b4b2.
- E05 maps separately to PR head 4abe5262608b5b1e75cc25af854eec40a72367ac and merge result c9b6682853e04071695e9d9d314520c41e60297e. They share the section blob and evidence ID; they are not independent observations.
- E06 maps to the published RFC 9110 §11.6.1 text extraction.
- E01/E02/E03/E07 remain issue, discussion, PR-diff or workflow evidence and are not silently converted into proposition-span pointers.

## Requested researcher review

One batch contains all five claims: C01–C05. The proposed disposition is to accept all five rows as written, including the deliberate no-link decisions for C01 and C02. Ratification accepts only the claim-to-proposition/source mapping. It does not change the twelve proposition spans, source provenance, nine proposition-lineage edges, grammar comparator or documentary-change sequence.

## Reproducibility and limitations

The proposal records source hashes for claims, episode evidence, cumulative proposition gold, proposition source provenance and HTTP-010 researcher decisions. Tests have been authored but not executed. The existing twelve proposition spans were researcher-led, AI-assisted source adjudications; the separate dialogue A/B track does not establish independent proposition-span annotation reliability.
## Ratification outcome — Batch 1 complete

All five claim rows (C01–C05) were explicitly researcher-ratified exactly as proposed on 2027-01-01. The effective v2 adjudicated crosswalk contains 27 direct shared-evidence-pointer links and zero contextual-only links. The direct distribution is C01=0, C02=0, C03=9, C04=9, C05=9; C01 and C02 remain deliberately proposition-unlinked.

The 27 pointer instances cover all twelve distinct researcher-ratified HTTP-010 proposition spans across three families and four version states. E05 continues to trace PR head and merge separately although they share a section blob; these are not independent observations. Remaining evidence without direct proposition pointers is preserved claim by claim: C01 E01/E02; C02 E02/E03/E07; C03 E03; C04 none; C05 E01/E02/E03.

The original proposal and initial pending decision ledger remain unchanged as review history. New outputs are the Batch 1 adjudicated layer, Batch 1 decision ledger, v2 effective crosswalk, consolidated decision ledger v2 and ratification manifest v2. The twelve proposition gold records, source provenance and nine temporal relation edges are unchanged. Tests are authored but not executed.