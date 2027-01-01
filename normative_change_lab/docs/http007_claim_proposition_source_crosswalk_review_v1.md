# HTTP-007 claim-to-proposition/source crosswalk — review v1

**Status:** Both batches are researcher-ratified. All eight claims are adjudicated in the effective v2 crosswalk; the initial eight-row proposal and initial pending decision ledger remain unchanged. The five proposition references in the cumulative v6 reference set and their source-provenance/lineage records are unchanged.

## Scope and inputs

This crosswalk covers all eight claims and eight evidence records in `corpus/episodes/HTTP-007`. It maps claim-level source references to the five researcher-ratified version-specific proposition references for the focal cache status-code-understanding condition.

The five proposition states are: RFC 7234 §3 predecessor; PR #241 base; PR #241 head; PR merge result; and RFC 9111 §3 published standard. The proposal does not claim that these five focal records exhaust every normative proposition in the HTTP-007 episode. Their force is inherited from the enclosing cache MUST NOT store unless paragraph; satisfying the list conditions is not itself a positive permission to store.

## Proposed mapping summary

| Claim | Type | Direct pointers | Contextual links | Treatment |
|---|---|---:|---:|---|
| C01 | Issue problem statement | 0 | 1 | Contextual link to predecessor RFC 7234 proposition |
| C02 | Prior published requirement | 1 | 0 | Exact E02 → RFC 7234 predecessor proposition |
| C03 | Final published requirement | 1 | 0 | Exact E03 → RFC 9111 proposition |
| C04 | Workflow association | 0 | 0 | Keep procedural metadata separate |
| C05 | Analyst interpretation | 2 | 0 | E02 → predecessor and E03 → published outcome |
| C06 | Versioned text difference | 2 | 0 | E05 → PR base; E06 → PR head |
| C07 | Normative deliberation | 0 | 1 | Low-strength contextual link to PR-head conditional proposition |
| C08 | Merge result verification | 1 | 0 | Exact E07 → merge-result proposition |
| **Total** | **8 claims** | **7** | **2** | **3 claims have no direct source pointer** |

## Decision rationales and caveats

### C01 — issue references the predecessor requirement (contextual only)

Issue #120 explicitly links to RFC 7234 §3 and asks whether the status-code-understanding prerequisite is correct. The issue evidence E01 and the published RFC evidence E02 are distinct evidence records. The proposal therefore does not create a direct shared-evidence pointer. It proposes a medium-strength contextual-only relation from C01 to `HTTP-007-PROP-STATUS-UNDERSTANDING-V000`, with E01 retained in the unmapped-direct-pointer set.

### C02 — prior published requirement (direct)

E02 is the exact published RFC 7234 §3 source record attached to V000. This is one direct source pointer.

### C03 — final published requirement (direct)

E03 is the exact published RFC 9111 §3 source record attached to V004. This is one direct source pointer. The proposition provenance uses RFC Editor HTML extraction line 247 and does not claim a Git blob SHA, full-document digest, or separate episode version-context ID.

### C04 — workflow association (no proposition link)

E04 records issue closure and the PR link. These are workflow facts, not proposition content, adoption evidence, or formal consensus.

### C05 — analyst interpretation of published before/after text (two direct)

The claim explicitly compares published predecessor and final standard text. E02 and E03 therefore point directly to V000 and V004, respectively. The interpretation that applicability narrowed remains an analyst-level claim; the pointers locate its documentary bases but do not by themselves validate the interpretation.

### C06 — exact PR base/head text difference (two direct)

E05 maps to the exact PR-base span V001; E06 maps to the exact PR-head span V002. The PR merge E07 is deliberately not added to C06 because the claim is specifically framed as a base/head comparison. The PR base, head and merge remain distinct version states.

### C07 — deliberation around the conditional proposal (contextual only)

E08 aggregates issue comments, PR review and inline review. Those sources explicitly discuss whether the proposal creates a new normative requirement and why 206/304 and validation responses need special treatment. A low-strength contextual relation to V002 is proposed to represent that deliberative relationship. E08 has no exact single version-context/source-span pointer in the episode evidence catalogue, so it remains unmapped as a direct pointer. This relation does not establish adoption, consensus, or a causal path from a particular comment to the final wording.

### C08 — merge-result verification (direct)

E07 is the exact merge-result specification source and directly points to V003. The merge remains a separate version record from the PR head even though the focal section blob and wording are identical.

## Evidence trace

- E01 — Issue #120; explicitly references RFC 7234 §3, but is issue/discussion evidence rather than the published proposition source.
- E02 — RFC 7234 §3; V000.
- E03 — RFC 9111 §3; V004.
- E04 — issue closure/PR-link metadata; no proposition link.
- E05 — immutable PR base `ddc769a6954324e481a49bf6a04692eb8c4763c4`; V001.
- E06 — immutable PR head `93f0cace285ab9496d09ca4ec9e6a89a69268055`; V002.
- E07 — immutable PR merge `cd4b9f59c7642bf3aacc2abb418ee9462ec9c750`; V003.
- E08 — aggregate issue/PR deliberation; contextual-only mapping, no exact version pointer.

## Decisions requested

Two batches were proposed: batch 1 covers C01–C05; batch 2 covers C06–C08. Batch 1 is now ratified exactly as proposed: four direct pointers and one contextual-only link. Batch 2 has now also been ratified exactly as proposed: three direct shared-evidence pointers (C06 ×2, C08 ×1) and one contextual-only relation (C07). The direct pointers preserve exact shared evidence IDs, pinned version roles, source locators, Git blob SHA-1 and source-document SHA-256 where available. Published RFC records retain null blob/full-document digest fields rather than invented values.

No proposition, evidence or provenance records are changed by these crosswalk decisions. No causal edges, temporal edges or normative-adoption relations are added. The original proposal JSONL and original pending decision ledger remain unchanged as the review record.

## Batch 1 ratification — 2027-01-01

The researcher explicitly accepted C01–C05 exactly as proposed. The resulting adjudicated batch contains five rows, four direct shared-evidence pointers (C02, C03 and C05) and one contextual-only relation (C01). C04 remains an explicit no-link workflow record. E01 and E04 remain unmatched as direct proposition-source evidence.

C06–C08 were ratified on 2027-01-01. The effective eight-row v2 crosswalk is `http007_claim_proposition_source_crosswalk_v2_adjudicated.jsonl`; the two batch layers and ledgers remain separately available as ratification records. The consolidated eight-decision ledger is `http007_claim_proposition_source_decisions_v3_adjudicated.jsonl`.


## Batch 2 ratification — 2027-01-01

The researcher explicitly accepted C06–C08 exactly as proposed. C06 receives two direct pointers (E05 to PR base V001; E06 to PR head V002). C07 receives the proposed low-strength contextual-only relation to V002; E08 remains unmapped as a direct pointer. C08 receives the exact E07 pointer to merge proposition V003. The PR base, head and merge remain separate immutable version states.

## Final status

All eight claims are researcher-ratified. The effective v2 crosswalk contains **seven direct shared-evidence-pointer relations and two contextual-only relations**. E01, E04 and E08 remain without direct proposition-source pointers for the documented reasons. The original proposal and initial pending-decision ledger remain unchanged; no temporal or causal edges are inferred.
