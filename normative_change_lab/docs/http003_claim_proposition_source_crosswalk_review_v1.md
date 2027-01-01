# HTTP-003 claim-to-proposition/source crosswalk — review v1

**Status:** Both batches (C01–C05 and C06–C07) are researcher-ratified; all seven claim rows are complete. Prepared 2027-01-01. No claim, evidence, proposition, source-provenance or version-context source records are modified.

## Purpose

This crosswalk links each episode claim to the exact focal proposition/source states located by its existing evidence IDs. A direct relation means an existing episode evidence ID is shared by the claim and source-specific proposition/source node. It is a documentary pointer, not an independent evidence vote, a semantic-entailment decision, or evidence of consensus/adoption/causality.

Contextual-only relations have no shared evidence-ID overlap. They record a relevant formal source context without claiming that the episode evidence is an exact proposition-span source. Candidate source nodes stay candidate-only; this crosswalk does not promote them to proposition-span gold.

## Summary of proposed mapping

| Claim | Direct links | Contextual links | Evidence without direct proposition pointer |
|---|---:|---:|---|
| C01 — issue proposal | 2 | 0 | — |
| C02 — workflow status | 0 | 0 | E02 |
| C03 — published requirement | 1 | 0 | — |
| C04 — interpretation | 5 | 1 | — |
| C05 — version lineage | 6 | 0 | — |
| C06 — final version | 3 | 0 | — |
| C07 — deliberation coverage | 0 | 0 | E10 |
| **Total** | **17** | **1** | **2 evidence records** |

Batch 1 contains C01–C05 (14 direct links and one contextual link). Batch 2 contains C06–C07 (three direct links, no contextual links).

The proposal reuses four focal adjudicated gold spans and adds five direct source-verified candidate nodes: the 23 October and 27 October upstream-sync snapshots, the PR-base snapshot, the PR-merge result, and RFC 9111 §4.3.3. It also references RFC 9111 §1.1 as contextual formal-notation context. The candidate source nodes are not proposition-span gold.

## Decision rationales

### C01 — issue proposal

E01 and E04 point to the old BCP 14 MAY clause and the initial feature-patch replacement. The two direct links are the pre-change parent proposition and the initial lowercase-can/retry proposition. The patch's removed and added hunks identify two different document states, not two independent commits.

### C02 — issue/PR workflow metadata

E02 records issue closure and its link to PR #468. It does not identify normative text, consensus, or a proposition source. No proposition link is proposed.

### C03 — published requirement

E03 points to RFC 9111 §4.3.3. The exact focal wording was checked against the official RFC Editor HTML. The RFC passage remains a source-verified candidate, not proposition-span gold; this relation ratifies only a claim-to-source pointer.

### C04 — analyst interpretation

Five direct pointers locate the four focal documentary states (pre-change MAY; initial lowercase can; reintroduced MAY at the two-parent merge; final lowercase can) and the published RFC outcome. A separate contextual-only relation points to RFC 9111 §1.1, which states that BCP 14 keywords are interpreted as such only when they appear in all capitals. This contextual reference frames the notation issue; it does not resolve whether lowercase can was intended to carry exactly the same deontic permission as MAY. The captured discussion contains no substantive adjudication of that question.

The four unchanged 5xx antecedent propositions are not included as focal change links. They provide the condition antecedent for “in the latter case” but are separate contextual propositions, not the changed stored-response/retry requirement.

### C05 — version lineage

Six direct pointers locate:
- the old and changed clauses in the initial patch (E04);
- the two separate upstream-sync states (E08);
- the PR-base state (E07); and
- the two-parent upstream merge result (E05).

The PR base remains a comparison branch, not the chronological parent of the feature branch. Its MAY clause includes the constraints qualification and precedes the later merge's retained retry option. The two upstream-sync commits share evidence record E08 but remain separate exact version snapshots.

A metadata discrepancy is preserved: E11's evidence record lists C05 under supports_claim_ids, but E11 is absent from C05's declared evidence_ids. Because the direct-pointer rule follows claim evidence_ids, the change-note snapshot VERSION-003 is not linked to C05. No source metadata is silently rewritten.

### C06 — final version

Three direct pointers locate the final review-revision focal span (E06), the distinct PR merge-result snapshot (E09), and the published RFC outcome (E03). The PR merge-result text matches the final review-revision surface, but the merge-result state has no separately adjudicated proposition span and stays candidate-only.

### C07 — deliberation coverage

E10 describes two approval submissions, two commented submissions, and duplicate one-line suggestions, with little substantive rationale. This is review-process evidence, not an exact source for a normative proposition. No proposition link is proposed.

## Version-order and scope safeguards

- The PR-base snapshot is VERSION-006, a branch comparison context; do not treat it as the chronological parent of the feature branch.
- The two upstream-sync snapshots are VERSION-004 and VERSION-005 and share one evidence record, E08.
- The gold proposition records for commits c3fbc4e25bd8... and 5c377a6f720f... carry version_order values 5 and 6, while the episode version-context rows carry orders 6 and 7. The proposal uses the context-row order in version_order and preserves the gold record's value in proposition_record_version_order. No underlying gold/context record is changed.
- Four focal spans are reused. The four 5xx antecedent spans and the unrelated response.cacheability control are left out of the focal crosswalk, consistent with the ratified proposition-scope crosswalk.
- RFC 9111 §4.3.3 and §1.1 are exact official RFC Editor references, but they are candidate/context records without proposition-span adjudication. No raw offsets, full-document digest, or Git blob is claimed.
- The sparse PR record is a limitation of the case, not a basis for inferring missing deliberation or consensus.

## Requested researcher review

- **Batch 1:** C01–C05 (five rows; 14 direct pointers and one contextual-only reference).
- **Batch 2:** C06–C07 (two rows; three direct pointers and no contextual links).

Accepting a row adjudicates only the claim-to-proposition/source relation. It does not change proposition gold, promote source candidates, decide modal equivalence, or add causal/temporal edges. Original proposal and decision files remain pending until the researcher explicitly ratifies them.


## Batch 1 ratification — 2027-01-01

The researcher explicitly accepted C01–C05 exactly as proposed with the text “Yess sounds good”. The five-row adjudicated layer contains fourteen direct shared-evidence-pointer links and one contextual-only reference. C01 retains two direct pointers; C02 is unlinked as workflow metadata; C03 points to the published RFC candidate; C04 retains five direct documentary pointers and one contextual-only formal-notation reference to RFC 9111 §1.1; C05 retains six direct links across the initial patch, two upstream-sync snapshots, PR base and upstream merge.

The question of whether lowercase **can** was intended to carry exactly the same normative force as BCP 14 **MAY** remains unresolved. The RFC §1.1 contextual link frames the all-capitals convention but does not settle authorial intent. The PR-base snapshot remains a branch comparison, not the chronological parent. The existing version-order discrepancy between proposition records and context rows is preserved explicitly; no source record is rewritten.

The [Batch 1 adjudicated layer](../corpus/experiments/proposition_reference_audit_v1/http003_claim_proposition_source_crosswalk_batch1_adjudicated.jsonl), [Batch 1 decision ledger](../corpus/experiments/proposition_reference_audit_v1/http003_claim_proposition_source_decisions_batch1_adjudicated.jsonl), [seven-row status ledger](../corpus/experiments/proposition_reference_audit_v1/http003_claim_proposition_source_decisions_v2_status.jsonl), and [partial manifest v2](../corpus/experiments/proposition_reference_audit_v1/http003_claim_proposition_source_crosswalk_manifest_v2.json) record the decision. C06–C07 remain pending with three direct pointers and no contextual links. The original seven-row proposal and initial pending ledger remain unchanged. Candidate source nodes remain candidate-only; no proposition gold, source provenance, temporal edges or causal claims are changed. Tests are authored but not executed.


## Batch 2 and final ratification — 2027-01-01

The researcher explicitly accepted C06–C07 exactly as proposed with the text “yesss sounds great”. C06 retains three direct pointers: the final review-revision proposition span, the distinct PR merge-result snapshot, and the published RFC 9111 §4.3.3 outcome. The latter two remain source-verified candidates rather than proposition-span gold. C07 is ratified with no direct or contextual proposition link because E10 is sparse PR review metadata, not proposition-source evidence.

The final [effective v2 crosswalk](../corpus/experiments/proposition_reference_audit_v1/http003_claim_proposition_source_crosswalk_v2_adjudicated.jsonl) contains seven researcher-ratified claim rows, seventeen direct shared-evidence-pointer links, one contextual-only reference to RFC 9111 §1.1, and zero pending decisions. The [Batch 2 layer](../corpus/experiments/proposition_reference_audit_v1/http003_claim_proposition_source_crosswalk_batch2_adjudicated.jsonl), [Batch 2 decision ledger](../corpus/experiments/proposition_reference_audit_v1/http003_claim_proposition_source_decisions_batch2_adjudicated.jsonl), [consolidated decision ledger v3](../corpus/experiments/proposition_reference_audit_v1/http003_claim_proposition_source_decisions_v3_adjudicated.jsonl) and [final manifest v3](../corpus/experiments/proposition_reference_audit_v1/http003_claim_proposition_source_crosswalk_manifest_v3.json) record completion.

C02 remains workflow-only and C07 remains deliberately proposition-unlinked as sparse deliberation coverage. The RFC candidate states and four version-specific candidate checkpoints remain candidate-only; the four existing focal adjudicated proposition spans are unchanged. Lowercase-can equivalence remains unresolved. The proposition/context version-order discrepancy and E11/C05 evidence metadata discrepancy remain documented, not silently rewritten. The original seven-row proposal and initial pending-decision ledger are preserved. No temporal/causal edges or adoption claims are added. Completion tests are authored but not executed.
