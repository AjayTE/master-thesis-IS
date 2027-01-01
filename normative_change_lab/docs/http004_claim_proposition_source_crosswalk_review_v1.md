# HTTP-004 claim-to-proposition/source crosswalk — review v1

**Status:** Both batches (C01–C05 and C06–C08) are researcher-ratified; all eight claim rows are complete. Prepared 2027-01-01. The original proposal and initial pending decision ledger remain unchanged. No claim, evidence, proposition, source-provenance, or version-context source records are modified by this adjudication.

## Purpose and evidence model

This crosswalk connects each episode claim to the exact proposition/source states its existing evidence records can locate. A direct relation means that the same episode evidence ID appears on the claim and on the source-specific proposition/source node. It is a documentary pointer, not a second independent evidence vote and not automatic semantic entailment.

Contextual-only relations have no shared evidence-ID overlap. They record a historically relevant source mentioned by an evidence item, but do not claim that the evidence item is the proposition source. Source-node status is kept separate from relation status: the three existing focal HTTP-004 spans are already researcher-ratified in v6; later version checkpoints and external RFC nodes remain source-verified candidates, not proposition-span gold.

## Proposed mapping

| Claim | Direct source pointers | Contextual-only links | Unmapped direct-pointer evidence |
|---|---:|---:|---|
| C01 — issue proposal | 2 (initial HTTP and HTTPS scheme passages, E04) | 1 (RFC 7230 predecessor via E01) | E01 (context only) |
| C02 — issue/PR workflow | 0 | 0 | E02 |
| C03 — published requirement | 1 (RFC 9110 §2.3 via E03) | 0 | — |
| C04 — analyst interpretation | 6 (initial HTTP/HTTPS E04; generalized relocation E05; RFC 9110 E03; final PR head and merge E08) | 1 (RFC 7230 predecessor via E01) | E01 (context only) |
| C05 — initial textual change | 2 (HTTP and HTTPS passages in the same initial commit E04) | 0 | — |
| C06 — scope generalization | 2 (general URI passage E05; upstream-merge checkpoint E06) | 0 | — |
| C07 — final version and change log | 3 (change-note checkpoint E07; final PR head and merge E08) | 0 | — |
| C08 — deliberation | 0 | 0 | E01, E09 |
| **Total** | **16** | **2** | **5 claim-evidence occurrences** |

The 16 direct relations use eight source nodes: three existing adjudicated focal proposition spans and five source-verified candidate checkpoints (upstream merge, change-note commit, final PR head, PR merge result, and RFC 9110). The two contextual relations point to the RFC 7230 predecessor candidate. The predecessor and later candidate nodes are not upgraded to proposition-span gold by this review.

## Decision rationales and caveats

### C01 — proposal to move the guidance to URI support

E04 is the initial commit patch and contains the exact HTTP and HTTPS scheme-specific recommendation passages. Those are two separate proposition spans in one commit, so the two direct links are not two independent commit events. E01 is the issue opening; it quotes/links the RFC 7230 request-line recommendation and describes the intent as encouraging longer URI support. It therefore gets a contextual-only relation to the predecessor candidate, with empty evidence overlap. E01 is not treated as the exact source span for either new requirement.

### C02 — workflow metadata only

E02 says that issue #169 is closed and links PR #243. It is not normative text, consensus evidence, or an exact proposition source. The PR-base excerpt associated with this workflow context is a comparison baseline only and contains no focal URI-length paragraph in the URI-section excerpt. No proposition link is proposed.

### C03 — published outcome

E03 is the RFC Editor source record for RFC 9110 §2.3. It points directly to the RFC 9110 URI-length requirement candidate. The exact official section text was checked, but the RFC outcome is not one of the three already-adjudicated HTTP-004 proposition spans in v6. The link can be ratified as a claim-to-source pointer without promoting that external source candidate to span gold. No raw character offsets, full-document digest, or Git blob are claimed.

### C04 — analyst interpretation

The direct links locate the documentary states used by the interpretation: both initial scheme-specific passages (E04), the generalized URI-section passage (E05), the published RFC outcome (E03), and the final PR branch head and merge result (E08). The RFC 7230 predecessor receives a separate contextual-only relation through E01. These pointers locate the before/after texts; they do not themselves validate every semantic part of the analyst's interpretation.

E06 and E07 are not added to C04 because the claim's evidence list does not include them. This preserves the claim's existing documentary basis rather than expanding it using nearby version history.

### C05 — initial textual change

E04 points to the exact HTTP and HTTPS recommendation spans in the same initial commit. Both source sections are distinct and independently addressable, but they share one commit and one evidence record.

### C06 — scope generalization

E05 points directly to the generalized URI recommendation in the relocation revision. E06 points to a separately pinned upstream-merge checkpoint that retains the same generalized recommendation. The upstream-merge node is source-verified from its immutable version-context excerpt, but is not a separately adjudicated proposition span.

### C07 — final version and change note

E07 points to the change-note checkpoint: it records a Changes-section entry while the focal recommendation remains unchanged. E08 points to two distinct version roles, final PR head and PR merge result. Their target-section Git blob SHA-1 is identical, but the head and merge remain separate immutable version states. The source nodes are candidate checkpoints, not span gold.

### C08 — deliberation only

C08 summarizes issue/PR discussion. The already-ratified HTTP-004 discussion-to-claim crosswalk explicitly treats deliberation links as claim alignment, not proposition lineage. E01 and E09 therefore remain unmapped as direct proposition-source pointers; no contextual proposition link is added. This prevents a discussion summary from being mistaken for adoption, consensus, or final normative text.

## Version ordering and source-status safeguards

- The PR-base context VERSION-001 (commit 80883c3e…, 28 October 2019) is a comparison baseline and postdates the initial feature commit (2 September 2019) and the relocation revision (4 September 2019). It is not the chronological predecessor and is not included in the focal proposition trajectory.
- The two initial HTTP and HTTPS contexts are separate section excerpts from commit b194a8d… on the same date, not two sequential commits.
- The active temporal lineage has ten researcher-ratified edges (LREL-001–008 and LREL-010–011); LREL-009 is superseded by the draft-19 checkpoint chain. Temporal lineage is not the same as proposition-span adjudication.
- The draft-19 (§4.1) node is part of the ratified lineage but has no episode claim evidence ID; it is not proposed as a direct claim pointer.
- The three direct-linked focal proposition spans already present in v6 are HTTP-004-PROP-98efc3e3c78113abc489, HTTP-004-PROP-dbd441085404e941f80c, and HTTP-004-PROP-e862c18618b42a260fa5.
- The upstream merge, change-note, final-head and PR-merge checkpoints are candidate nodes sourced from exact immutable version-context excerpts. Their surface hash is the exact focal sentence hash; separate adjudicated offsets are not claimed. RFC 9110 is an official RFC Editor section-level source candidate. All remain marked source_verified_candidate_not_span_gold.

## Episode metadata discrepancies preserved

The claims file and evidence supports_claim_ids arrays are not fully synchronized. At minimum, the following discrepancies were observed: C05 lists E04 although E04's supports_claim_ids omits C05; C06 lists E05 although E05 omits C06; C04 lists E08 although E08 omits C04; and C08 lists E01 although E01 omits C08. The underlying source records are left unchanged. This proposal uses the claim's declared evidence IDs, then independently checks source identity and proposition provenance before proposing a pointer. The discrepancies are not silently repaired or treated as extra evidence.

## Requested researcher review

- **Batch 1:** C01–C05 (five rows; 11 direct pointers and two contextual links across those rows).
- **Batch 2:** C06–C08 (three rows; five direct pointers and no contextual links).

Batch 1 is now researcher-ratified exactly as proposed: five rows, eleven direct shared-evidence-pointer links and two contextual-only predecessor links. C01 and C04 each retain one contextual-only reference to RFC 7230 §3 through E01; E01 remains unmatched as a direct proposition-source pointer. C02 remains ratified with no proposition link. Batch 2 (C06–C08) is now researcher-ratified exactly as proposed: five direct shared-evidence-pointer links and no contextual links. The effective eight-row v2 crosswalk and consolidated decision ledger v3 record all eight claims as ratified, with sixteen direct pointers, two contextual-only links and zero pending decisions. C08 remains unlinked as a deliberation claim; E01 and E09 remain unmapped as direct proposition-source pointers. The original eight-row proposal and original pending decision ledger remain unchanged. Accepting these rows adjudicates only the claim-to-proposition/source relation; it does not change v6 proposition gold, promote any candidate source node, add temporal/causal edges, or alter episode claims/evidence. Integrity tests are authored but have not been executed.

## Batch 1 ratification — 2027-01-01

The researcher explicitly accepted C01–C05 exactly as proposed with the text “Yess Agree”. C01 has two direct E04 pointers to the initial HTTP and HTTPS scheme passages plus a medium-strength contextual-only relation to the RFC 7230 predecessor through E01. C02 retains no proposition link because E02 is workflow metadata only. C03 receives its direct E03 pointer to the RFC 9110 §2.3 candidate. C04 receives six direct source pointers and one RFC 7230 contextual-only link; these locate the documentary bases without independently validating the analyst's interpretation. C05 receives two direct E04 pointers to the separate HTTP and HTTPS spans in the same commit.

The five-row adjudicated layer records **11 direct links and two contextual-only links**. The three remaining claim rows (C06–C08) remain pending. The v6 proposition set and all source/evidence records are unchanged.


## Batch 2 ratification — 2027-01-01

The researcher explicitly accepted C06–C08 exactly as proposed. C06 retains two direct pointers: E05 to the generalized URI recommendation in the relocation revision and E06 to the distinct upstream-merge checkpoint. C07 retains three direct pointers: E07 to the change-note checkpoint and E08 to the final PR-head and PR-merge states. The two E08 version roles remain separate even though their target-section blob is identical. C08 is ratified with no proposition link because its evidence is deliberation, not an exact proposition-source pointer; E01 and E09 remain unmapped as direct pointers.

The final [effective v2 crosswalk](../corpus/experiments/proposition_reference_audit_v1/http004_claim_proposition_source_crosswalk_v2_adjudicated.jsonl) contains eight researcher-ratified claim rows, sixteen direct shared-evidence-pointer links, two contextual-only RFC 7230 predecessor links and zero pending decisions. The [Batch 2 adjudicated layer](../corpus/experiments/proposition_reference_audit_v1/http004_claim_proposition_source_crosswalk_batch2_adjudicated.jsonl), [Batch 2 decision ledger](../corpus/experiments/proposition_reference_audit_v1/http004_claim_proposition_source_decisions_batch2_adjudicated.jsonl), [consolidated decision ledger v3](../corpus/experiments/proposition_reference_audit_v1/http004_claim_proposition_source_decisions_v3_adjudicated.jsonl) and [final manifest v3](../corpus/experiments/proposition_reference_audit_v1/http004_claim_proposition_source_crosswalk_manifest_v3.json) preserve the completion.

The five later direct-linked source nodes (RFC 9110, upstream merge, change-note, final PR head and PR merge) remain source-verified candidates, not proposition-span gold; the RFC 7230 predecessor also remains contextual candidate-only. The three pre-existing focal v6 spans remain unchanged. Original proposal and initial pending-decision ledger are preserved as immutable review history. No causal/temporal edges or adoption claims are added. Completion tests are authored but not executed.
