# HTTP-006 evidence-chain crosswalk — proposal and review v1

**Status:** All 16 discussion-to-claim mappings were researcher-ratified on 2027-01-01. All nine HTTP-006 claim-to-proposition/source decisions (C01–C09) are researcher-ratified across two batches. The intermediate-version proposition-span gaps remain open.  
**Portfolio slice:** 16 discourse units, 9 claims, 13 researcher-ratified proposition references, 11 version-context rows, 13 episode evidence records.

## Why HTTP-006 is the next case

HTTP-006 has a useful combination of source density and interpretive complexity: an issue author's proposed 412 default, an alternative "can ignore" discussion proposal, a temporary unsafe-method limitation that is implemented and withdrawn, a no-date applicability clarification, and an RFC 9110 MUST-ignore formulation. It can test whether the framework distinguishes discussion proposals, versioned draft text, contextual conditions and published outcomes.

## Evidence-chain design

The proposal keeps three distinct link types separate:

1. **Discussion unit → claim:** an alignment between the content/function of a particular contribution and a case-level claim. This is not a new evidence assertion.
2. **Claim → proposition:** a candidate connection to a version-specific proposition. A shared episode evidence ID is reported explicitly where one exists. Shared pointers are not counted as independent evidence votes.
3. **Proposition → version → source:** the canonical proposition record and its existing source-provenance record provide exact commit/version locator, blob hash and span provenance where available. Published RFC text uses the RFC Editor extraction locator and does not invent raw offsets or Git hashes.

Discussion-only proposals (the issue author's 412 intuition, the server-can-ignore proposal, the temporary unsafe-method restriction and the later alternative logical formulation) remain in the separate `HTTP-006-DISC-PROP-*` discourse-proposal layer. They are not inserted into proposition gold. Contextual links to later proposition records identify what the discussion concerns or contrasts with; they do not imply textual identity, causal adoption or independent documentary support.

## Candidate claim-to-proposition coverage

The deterministic shared-evidence intersection yields the following direct candidate links:

| Claim | Direct shared-evidence proposition references | Interpretation |
|---|---|---|
| C01 | None | Issue-author 412 proposal is discussion-only, not a versioned normative sentence. |
| C02 | None | Workflow association only. |
| C03 | None | Published-rule summary is grounded in E03; the exact proposition-span record uses E13. A separate contextual same-clause link is proposed. |
| C04 | None | Analyst interpretation of the difference between the 412 proposal and final outcome; contextual link only. |
| C05 | Evaluate V000; Prohibition V000; Response V000 | Baseline source evidence E04 overlaps these three proposition records. |
| C06 | Evaluate/Prohibition/Response/Validator V001 and V010 | Initial-patch E05 and PR-merge E12 overlap eight proposition records. |
| C07 | Prohibition V010 | Merge evidence E12 is shared; discussion bundle E08 and change-note/revision evidence E09/E10 remain separate. |
| C08 | No-date RFC 9110 proposition (E13) | C08 and the published proposition record share E13, giving a direct evidence-pointer match. |
| C09 | Prohibition V010; No-date RFC 9110 | E12/E13 respectively overlap the two outcome states. |

The full machine-readable candidate table is authoritative for the exact link records. Where the source IDs and proposition records do not share an evidence ID, the proposal uses a distinct contextual-link type rather than forcing a direct match.

## Critical version-coverage gap

The 11 exact source contexts cover the pre-change parent, initial patch, several later review/merge commits, PR base/head states and PR merge. However, the 13 proposition-span records are concentrated in only three draft checkpoints (VERSION-001 pre-change parent, VERSION-002 initial change commit, and VERSION-011 PR merge) plus the published RFC outcome. In particular, claim C06 refers to source history across VERSION-003 through VERSION-010, but the current proposition references do not provide separately adjudicated proposition spans for those eight intermediate contexts.

This is not a source gap: the contexts are pinned and provenance records exist for the 13 selected proposition rows. It is a proposition-span coverage gap and must be retained as such until any missing states are explicitly selected, sourced and reviewed.

## Discussion-to-claim proposal: first review batch

| Unit | Proposed link(s) | Reason |
|---|---|---|
| DM-001 | C01 | Originating issue statement proposes a 412 default for a resource without a modification date. |
| DM-002 | C06, C09 | Contains two proposals: temporary unsafe-method limitation and alternative no-date "can ignore" outcome. The accepted target span is the no-date proposal, but both sub-proposals are preserved. |
| DM-003 | C02 | PR body says "Fixes #326"; procedural association only. |
| DM-004 | C06 | Reviewer challenges whether evaluation should be restricted to unsafe methods. |
| DM-005 | C06 | Author explains the feasibility rationale for the temporary unsafe-method restriction. |

The proposal links discussion units to claims, not to evidential support. DM-001 has an issue-source match to E01. DM-011–DM-013 are named members of the aggregate review-thread record E08; membership is not individual direct support. The remaining units have no exact episode evidence-catalog row. No evidence ID is manufactured.

## Remaining batches

- Batch 4: DM-016

Each candidate row stores the exact source-map URL, original speaker code, source-record ID where available and researcher-adjudicated discourse labels. The pending decision ledger has one row per contribution.

## Integrity / limitations

- 16 of 16 source-map rows and adjudicated discourse rows join on annotation ID.
- All proposed claim IDs resolve to the nine HTTP-006 claims.
- All contextual proposition IDs resolve to the existing 13 HTTP-006 proposition records.
- Direct claim-to-proposition links use only exact shared evidence IDs.
- The candidate mapping does not change claims.json, evidence.jsonl, proposition v2/v4, source provenance, proposition relations or discourse annotations.
- Researcher adjudication of discourse labels is not an independent third-annotator pass.
- The 13 proposition spans are researcher-led AI-assisted adjudications; do not report independent proposition-span agreement.
- Integrity tests are authored but not executed.


# HTTP-006 claim-to-proposition and source crosswalk — proposal

This file is a source-grounded proposed crosswalk for the nine episode claims. Direct links are generated only where the claim's existing episode evidence IDs overlap the source-specific proposition record's evidence IDs. This records a shared trace pointer, not an additional independent evidence judgement.

The crosswalk deliberately distinguishes contextual links from direct shared-pointer links. C03 and C04 describe or interpret the same published RFC 9110 §13.1.4 no-date outcome, but use E03 while the exact proposition span is anchored through E13; this is retained as a separate contextual relation. C07 describes deliberation and documentation debate, not the normative proposition itself. C01 and C02 have no document-proposition counterpart in this selected reference set because one is a discussion proposal and the other is workflow metadata.

A significant coverage gap is visible for C06: the claim describes the evolution across HTTP-006-VERSION-003 through VERSION-010, while the 13 adjudicated proposition rows currently supply exact spans only for the pre-change parent, initial patch, PR merge and published RFC. The source contexts exist for the intervening versions, but there are no proposition-span references for those eight intermediate version contexts in the current 13-row HTTP-006 set. This is a span-coverage gap, not missing raw source history.

All rows remain pending review; this file does not revise claims, evidence, propositions or provenance.


## Batch 1 ratification — DM-001–DM-005

On 2027-01-01, the researcher explicitly ratified the five proposed discussion-to-claim mappings in batch 1 as presented. The adjudicated layer is stored separately from the immutable proposal file. The accepted mappings are DM-001 → C01; DM-002 → C06 and C09; DM-003 → C02; DM-004 → C06; and DM-005 → C06 (six accepted links across five contributions).

The decision preserves the distinction between discussion-to-claim alignment and evidence support. DM-001 has the exact issue-source identity match to E01; DM-002–DM-005 have no exact individual evidence-catalog link. The ratification does not endorse the candidate proposition-context links as adjudicated relations, does not ratify any claim-to-proposition link, and does not create proposition spans or evidence records. At the close of batch 1, the other eleven discussion units (DM-006–DM-016) remained pending; the subsequent batch decisions are recorded below.

Files: `http006_discussion_claim_crosswalk_v1_adjudicated.jsonl` (five accepted rows) and `http006_discussion_claim_decisions_v1.jsonl` (five ratified, eleven pending).


## Batch 2 ratification — DM-006–DM-010

On 2027-01-01, the researcher explicitly ratified the five proposed batch-2 decisions. DM-006 → C06 records the reviewer's characterisation of the temporary unsafe-method restriction as a normative change and request for rationale/change-history documentation. DM-007 → C06 records the author's explicit withdrawal of that temporary restriction. DM-008 → C06 is retained at **low strength and contextual only**: it invokes a pre-existing general rule about methods that do not select or modify a representation; it is not evidence that the final HTTP-006 wording adopted that rule. DM-009 and DM-010 remain without claim links because they concern editorial readability and later harmonisation under a separate issue, respectively.

This batch adds three accepted discussion-to-claim links across five contributions. None of DM-006–DM-010 has an exact individual episode evidence-catalog link. The adjudicated rows preserve the original source trace and candidate proposition-context links for orientation, but no proposition-context link is ratified. No claim-to-proposition relation, proposition span or evidence record is created or modified.

Files: `http006_discussion_claim_crosswalk_v1_adjudicated.jsonl` (ten accepted rows) and `http006_discussion_claim_decisions_v1.jsonl` (ten ratified, six pending).

## Batch 3 review proposal — DM-011–DM-015

| Unit | Proposed link(s) | Reason and review caveat |
|---|---|---|
| DM-011 | C07 | Asks whether the no-date rule is a new normative requirement and says it should appear in the Changes section. The linked E08 evidence is aggregate membership only. |
| DM-012 | C07, C09 | Proposes a false-condition formulation when there is no selected representation or no modification date. C09 is an interpretive alignment with the no-date outcome, not proof of causal adoption or textual identity. E08 membership only. |
| DM-013 | C06, C07 | Says the separate no-date paragraph may be deleted because the result is already implied by the conditional clause; also participates in the normative/change-log discussion. E08 membership only. |
| DM-014 | C07 | Argues that the no-date behaviour should still be identified as a normative change even if characterised as a bug fix. No exact individual evidence-catalog link. |
| DM-015 | C07 | Challenges adding small changes to the Changes section, while acknowledging the decision is open. No exact individual evidence-catalog link. |

**Recommendation:** accept the proposed discussion-to-claim mappings as shown. Keep the two C09 links (DM-012 and earlier DM-002) conceptually distinct: DM-012 is an interpretive/logical formulation of the no-date outcome, while the final published wording remains its own proposition. For DM-011–DM-013, E08 only lists the comments within an aggregate review record; this does not create independent unit-level evidence support. The candidate proposition-context links remain orientation only unless separately reviewed.

**Do you ratify the five proposed DM-011–DM-015 mappings exactly as shown, including DM-012 → C09 as a semantic/interpretive alignment rather than direct evidence of final-text adoption?**


## Batch 3 ratification — DM-011–DM-015

On 2027-01-01, the researcher explicitly ratified the five proposed discussion-to-claim mappings in batch 3. DM-011 → C07 records the question about whether the no-date rule is a new normative requirement and should be reported in the Changes section. DM-012 → C07 and C09 records both the normative-debate setting and the proposed false-condition interpretation for the no-date case; the C09 relation is explicitly semantic/interpretive, not evidence that the final text adopted that formulation or proof of causal adoption. DM-013 → C06 and C07 captures both the suggestion to delete the separate no-date paragraph because its effect is implied by the conditional clause and the surrounding debate about normative status/change history. DM-014 → C07 and DM-015 → C07 capture the opposing positions on whether this small behavioural clarification should be recorded as a normative change.

This batch adds seven accepted discussion-to-claim links across five contributions. DM-011–DM-013 are named members of aggregate review evidence E08 only; membership is not individual direct support. DM-014 and DM-015 have no exact individual episode evidence-catalog link. The adjudicated rows do not ratify candidate proposition-context links. No claim-to-proposition relation, proposition span or evidence record is created or modified.

Files: `http006_discussion_claim_crosswalk_v1_adjudicated.jsonl` (fifteen accepted rows) and `http006_discussion_claim_decisions_v1.jsonl` (fifteen ratified, one pending).

## Batch 4 review proposal — DM-016

| Unit | Proposed link | Reason and review caveat |
|---|---|---|
| DM-016 | C07 | The reviewer argues that Changes sections should help implementers identify implementation work and that this edge case should be included. This is a rationale about change-history practice, not a new normative proposition. |

The contribution has no exact individual episode evidence-catalog link. Its proposed low-strength link to the published RFC no-date proposition is contextual orientation only and is not included in this discussion-to-claim ratification.

**Decision:** DM-016 → C07 was explicitly researcher-ratified on 2027-01-01. The contribution is an implementer-facing rationale for including a small but implementation-relevant change in the Changes section, not direct evidence for the RFC's normative sentence.

The adjudicated row retains the no-exact-individual-evidence status. Its candidate link to the published no-date proposition remains contextual orientation only and is not ratified as proposition support.


## Final ratification — complete HTTP-006 discussion-to-claim crosswalk

On 2027-01-01, the researcher explicitly ratified DM-016 → C07. This completes the four review batches: all 16 discussion contributions are now represented in the separate adjudicated crosswalk, with 17 accepted discussion-to-claim links. DM-009 and DM-010 remain explicitly unlinked because they do not align with claims about the selected HTTP-006 change.

The complete discussion-to-claim layer does **not** close the full evidence chain. The separate nine-claim-to-proposition/source crosswalk remains a proposal and has not been ratified. No candidate proposition-context link is promoted; the thirteen proposition records, thirteen evidence records, nine claims, eleven pinned version contexts, source-provenance sidecar and underlying episode data remain unchanged. Eight intermediate version contexts (VERSION-003 through VERSION-010) still lack adjudicated proposition-span records in the current thirteen-row HTTP-006 proposition set.

The source-evidence trace remains: one issue-root source match (DM-001/E01), three members of aggregate review evidence E08 (DM-011–DM-013; membership only), and twelve contributions without an exact individual episode evidence-catalog link. This does not turn discussion-to-claim alignment into direct evidence support.

Final files: `http006_discussion_claim_crosswalk_v1_adjudicated.jsonl` (16 rows), `http006_discussion_claim_decisions_v1.jsonl` (16 ratified decisions), immutable proposal `http006_discussion_claim_crosswalk_v1_proposed.jsonl` (16 original candidate rows), and updated `coverage.json`. Integrity tests are authored but not executed.


# HTTP-006 claim-to-proposition/source crosswalk — review protocol and batch 1

The separate claim-to-proposition/source layer contains nine candidate claim rows. It is not part of the already-ratified discussion-to-claim layer. The proposed links are divided into two relation families:

1. **Direct shared-evidence-pointer links**: a claim and a source-specific proposition row point to the same existing episode evidence ID. This is a trace relationship only, not a second independent evidence judgement, semantic entailment, or a claim that the proposition is fully summarised by the claim text.
2. **Contextual proposition links**: the claim is related to a proposition through the same published source or interpretive context, but the episode evidence IDs differ. These must not be recoded as direct evidence links.

The current proposal contains 22 direct shared-pointer links and three contextual links. The 13 proposition rows and source-provenance sidecar remain unchanged. Eight pinned intermediate version contexts (VERSION-003 through VERSION-010) still have no corresponding adjudicated proposition-span rows.

## Claim-to-proposition/source review batch 1 — C01–C05

| Claim | Proposed proposition mapping | Evidence/source trace | Review assessment |
|---|---|---|---|
| C01 | No proposition link | E01 is the issue author's 412 proposal; no proposition-span row represents this discussion-only proposal. | Accept no link. The proposal remains in the separate discussion-proposal layer, not proposition gold. |
| C02 | No proposition link | E02 is issue closure / PR linkage metadata. | Accept no link. Workflow status is not a normative proposition. |
| C03 | Contextual link to `HTTP-006-PROP-NODATE-RFC9110` (medium) | Claim evidence E03 points to RFC 9110 §13.1.4; proposition evidence E13 anchors the exact no-date sentence from the same published section. The evidence IDs differ. | Accept as contextual same-published-requirement relation, not a direct shared-evidence pointer. |
| C04 | Contextual link to `HTTP-006-PROP-NODATE-RFC9110` (medium) | E01 records the issue author's 412 proposal and E03 the published rule; the proposition row is anchored separately by E13. | Accept as contextual outcome reference for the analyst's comparison. It does not claim that the proposition itself contains the discussion history or proves causal adoption. |
| C05 | Four direct shared-evidence pointers: `EVALUATE-V000`, `PROHIBITION-V000`, `RESPONSE-V000`, and `VALIDATOR-V000`. | E04 is the exact shared evidence pointer to VERSION-001. E11 also points to PR-base/upstream-sync contexts VERSION-009 and VERSION-010, but there are no proposition-span rows for those contexts in the current 13-row set. | Accept the four links as source-trace pointers only. The VALIDATOR proposition is a companion clause in the same source section and is not separately stated in the C05 claim text; do not treat that link as semantic entailment. Retain the E11 / VERSION-009–010 gap. |

**Additional C05 caveat:** the four propositions are all anchored to one source-section evidence item (E04), so they should not be counted as four independent evidence observations. The `VALIDATOR-V000` link records same-source trace adjacency; the proposition constrains validator transmission in the qualifying 2xx case, a detail not separately expressed in C05. E11's PR-base and upstream-sync sources are present and pinned, but no exact proposition spans from VERSION-009 or VERSION-010 are currently in the reference set; do not attach the V000 propositions to those later versions.

**Recommendation:** accept C01 and C02 with no proposition links; accept C03 and C04 with their existing contextual-only relation to the published RFC proposition; accept C05's four exact shared-E04 pointers with the explicit companion-clause caveat for VALIDATOR-V000 and no fabricated spans for VERSION-009/010.

**Batch 1 review question — closed:** The user ratified the C01–C05 mappings as described, including the contextual-only status for C03/C04 and the source-pointer-only caveat for C05 → VALIDATOR-V000. The decision is recorded in the adjudicated crosswalk and ledger.

A separate nine-row [decision ledger](../corpus/experiments/proposition_reference_audit_v1/http006_claim_proposition_source_decisions_v1.jsonl) records the claim-level decisions. At the initial proposal stage all nine rows were pending; subsequent ratifications are recorded in the adjudicated crosswalk. The original proposed crosswalk remains unchanged.


## Claim-to-proposition/source batch 1 ratification — C01–C05

On 2027-01-01, the researcher ratified all five batch-1 claim decisions. C01 and C02 have no proposition link: the former is a discussion-only issue proposal and the latter is procedural workflow metadata. C03 and C04 each retain one contextual-only relation to `HTTP-006-PROP-NODATE-RFC9110`, because their episode evidence differs from the E13 pointer anchoring the exact proposition span. C05 retains four direct shared-E04 source-pointer relations to the four V000 proposition records.

The C05 relations are not four independent evidence observations. All four point to one baseline source-section evidence item. In particular, `HTTP-006-PROP-VALIDATOR-V000` is a companion clause in the same section and is not separately stated in the C05 claim text; the accepted relation is explicitly a source-trace pointer only, not semantic entailment. C05's E11 pointer to PR-base/upstream-sync contexts VERSION-009 and VERSION-010 remains without proposition-span coverage. No missing spans have been inferred or fabricated.

The adjudicated rows are separate from the immutable proposal. Four claims (C06–C09) remain pending in batch 2. The 13 proposition-span records, 13 evidence rows and source-provenance sidecar are unchanged.

Files: `http006_claim_proposition_source_crosswalk_v1_adjudicated.jsonl` (five ratified rows), `http006_claim_proposition_source_decisions_v1.jsonl` (five ratified, four pending), and `http006_claim_proposition_source_crosswalk_v1_proposed.jsonl` (immutable proposal).


## Claim-to-proposition/source review batch 2 — C06–C09

| Claim | Proposed proposition mapping | Evidence/source trace | Review assessment |
|---|---|---|---|
| C06 | Eight direct shared-pointer links: EVALUATE / PROHIBITION at V001 and V010, plus RESPONSE / VALIDATOR at V001 and V010. | E05 anchors VERSION-002; E12 anchors VERSION-011. E06, E07, E08, E10 and E11 also belong to the claim but have no shared proposition pointer in the current reference set. | Accept the eight links as source-pointer traces only, not eight semantic entailment decisions. They cover selected initial and merged endpoints, not the intervening lineage. The source-backed eight-version proposition-span gap remains explicit. |
| C07 | Four direct shared-pointer links to all V010 proposition records via E12; one low-strength contextual link to the published RFC no-date proposition. | E12 anchors the PR-merge state. E08 review discussion, E09 change-note commit and E10 revision remain separate evidence items without proposition-span pointers. | Accept the four E12 links as final-merge source pointers. Accept the RFC link as contextual only: a later outcome is not direct evidence of the deliberation itself. Preserve E08's aggregate-record nature. |
| C08 | One direct shared-pointer link to `HTTP-006-PROP-NODATE-RFC9110` via E13. | Exact published RFC 9110 §13.1.4 source; RFC Editor HTML extraction locator at line 2844. | Accept. This is the cleanest direct claim-to-published-proposition pointer in the case. |
| C09 | Five direct shared-pointer links: four V010 propositions via E12 and the published no-date proposition via E13. | E12 anchors the merged conditional-prohibition state; E13 anchors the explicit RFC MUST-ignore outcome. E01 and E11 remain unlinked to proposition spans. | Accept as documentary trace pointers for this analyst interpretation, not as evidence that any single proposition alone captures the full 412-to-ignore comparison or proves the causal path. |

**Shared-pointer caveat:** the four propositions at a given version checkpoint share one evidence item (E05 or E12). These links must not be counted as four independent observations. C06's eight links are drawn from two evidence items across two endpoint versions; C07's four links share E12; C09's five links use only E12 and E13. The existing proposal does not supply new proposition spans for VERSION-003 through VERSION-010.

**Recommendation:** accept C06–C09 as proposed with the stated relation semantics and coverage caveats. Keep all four rows' `evidence_ids_without_shared_proposition_pointer` intact. C06 and C09 must not be presented as complete source-history reconstructions until missing intermediate proposition spans are explicitly reviewed.

**Batch 2 review question — closed:** The user ratified C06–C09 exactly as proposed, treating each direct edge as a shared-evidence-pointer trace (not independent evidence support) and retaining all intermediate-version gaps. The decision is recorded in the adjudicated crosswalk and ledger.


## Claim-to-proposition/source batch 2 ratification — C06–C09

On 2027-01-01, the researcher ratified all four remaining claim rows. C06 retains eight direct shared-pointer links: the four initial-change V001 proposition records via E05 and the four PR-merge V010 records via E12. C07 retains four direct shared-E12 links to V010 plus one low-strength contextual-only link to the published RFC no-date proposition. C08 retains the exact direct E13 pointer to the RFC 9110 §13.1.4 no-date proposition. C09 retains four V010/E12 pointers and the E13 pointer to the published RFC no-date proposition.

These are documentary source-trace relations, not independent evidence votes or automatic semantic-entailment judgements. In particular, four propositions from a single version checkpoint may share one evidence record and therefore do not constitute four independent observations. C07's RFC relation remains contextual only because a later published outcome does not directly evidence the earlier deliberation. C09's links locate the two documentary states discussed by the analyst but do not by themselves establish the causal path from the 412 proposal.

The intermediate source gap remains explicit: VERSION-003 through VERSION-010 are pinned source contexts, but the current 13-row proposition reference set does not include source-specific proposition spans for those eight contexts. C06 and C09 are therefore not complete source-history reconstructions at intermediate checkpoints. Evidence IDs E06, E07, E08, E09, E10 and E11 remain in the relevant claim/source trace without invented proposition links.

The adjudicated claim-to-proposition/source layer now contains all nine claim rows: 22 direct shared-evidence-pointer links and three contextual links. The original nine-row candidate proposal remains immutable. No proposition spans, episode evidence records, source-provenance rows or temporal relations were modified.

Files: `http006_claim_proposition_source_crosswalk_v1_adjudicated.jsonl` (nine ratified rows), `http006_claim_proposition_source_decisions_v1.jsonl` (nine ratified decisions), and the unchanged `http006_claim_proposition_source_crosswalk_v1_proposed.jsonl`.
