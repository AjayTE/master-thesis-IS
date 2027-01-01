# HTTP-004 proposition lineage — candidate audit v1

**Status:** source-grounded proposal, pending researcher ratification. Prepared 2027-01-01. The existing v4 proposition gold, episode claims/evidence, and version-context snapshots are not modified.

## Research question for this case

Can the framework recover the lineage of an existing recommendation as it is reframed from request-line lengths into scheme-specific URI requirements, consolidated into a general URI requirement, retained through the PR history, and published in RFC 9110?

## Core finding from predecessor verification

RFC 7230 §3.1.1 already uses uppercase **RECOMMENDED** for the 8,000-octet request-line guidance. The predecessor therefore does not start as lowercase/informal advice. The core transformation is one of object, scope and document placement, while the BCP 14 recommendation force is retained. The issue opening (HTTP-004-E01) explicitly interprets the predecessor's intent as encouraging support for longer URIs and proposes placing guidance in Semantics. The first PR patch then introduces separate HTTP- and HTTPS-URI recommendations.

This corrects a possible but unsupported reading that the change was a modal-force upgrade. The source record supports continuity of RECOMMENDED, not an upgrade from non-normative prose.

## Proposed lineage map

`RFC 7230 §3.1.1 request-line recommendation`
→ two scheme-specific recommendations in the initial PR commit (HTTP and HTTPS)
→ one scheme-independent URI recommendation for protocol elements in the relocation revision
→ retained at upstream merge
→ retained through the change-note commit
→ retained in the final PR branch head
→ retained in the PR merge result
→ published in RFC 9110 §2.3.

The five new candidate proposition snapshots are not merged into v4. They represent the upstream merge, change-note commit, final PR head, PR merge result and published RFC. A separate predecessor candidate represents RFC 7230. The two initial scheme-specific proposition records and the relocation proposition already exist in the 46-row v4 set and are referenced by their existing IDs.

## Source and version checkpoints

| Checkpoint | Version / locator | Role in proposed lineage |
|---|---|---|
| RFC 7230 (June 2014) | §3.1.1 | Published predecessor recommendation for request-line lengths |
| PR base | commit 80883c3e…; `uri#L606-L661`; 2019-10-28 | Comparison baseline only; no 8,000-octet recommendation appears in this URI-section excerpt |
| Initial PR commit | b194a8d1…; `http.uri#L785-786` and `https.uri#L831-832`; 2019-09-02 | Existing gold: two separate scheme-specific recommendations |
| Relocation revision | efb66fc8…; `uri#L655-656`; 2019-09-04 | Existing gold: one recommendation for URIs in protocol elements |
| Upstream merge | 04e2772d…; `uri#L599-L660`; 2019-09-04 | New pending snapshot; requirement retained |
| Change-note commit | 3307b221…; `uri#L599-L660`; 2019-09-30 | New pending snapshot; requirement retained while change log is added |
| Final PR branch head | 9451ae09…; `uri#L606-L667`; 2019-10-29 | New pending snapshot; requirement retained |
| PR merge result | 2b190fc3…; `uri#L606-L667`; 2019-10-29 | New pending snapshot; target-section blob matches final head |
| RFC 9110 (June 2022) | §2.3 | New pending published outcome snapshot |

**Important ordering caveat:** the PR base commit is dated 2019-10-28, after the initial feature-branch commit (2019-09-02) and relocation revision (2019-09-04). It is a comparison state for the PR, not the first chronological version of the requirement. The stored context file lists it first as a base role; it must not be put first in a time-ordered proposition trajectory. Likewise, the two initial scheme-specific contexts are separate section excerpts from the same commit, not two sequential commits.

## Normative dimensions

| Dimension | RFC 7230 predecessor | Initial PR text | Generalised text / RFC 9110 |
|---|---|---|---|
| Actor | all HTTP senders and recipients | all senders and recipients | all senders and recipients |
| Force | RECOMMENDED | RECOMMENDED | RECOMMENDED |
| Action | support | support | support |
| Object | request-line lengths | HTTP URIs / HTTPS URIs | URIs |
| Scope | request line; 8,000 octets | individual schemes; 8,000 octets | protocol elements; 8,000 octets |
| Placement | HTTP/1.1 message syntax / Request Line | HTTP and HTTPS URI scheme sections | general URI section / Length Requirements |

The explicit scope expansion occurs in the transition from two scheme-specific paragraphs to one URI-level paragraph covering protocol elements. The actor, deontic force and core support action are retained. The note about on-wire structures (such as the HTTP/1.1 request line) being larger remains explanatory context, not a separate proposition.

## Candidate artifacts

- `http004_proposition_lineage_candidates_v1.jsonl`: six pending proposition snapshots (one RFC 7230 predecessor, four later commit checkpoints, one RFC 9110 published outcome).
- `http004_proposition_lineage_relations_v1_proposed.jsonl`: nine proposed temporal relations.
- `http004_proposition_lineage_source_provenance_v1.jsonl`: two RFC Editor section-level provenance records. These do not claim raw offsets, full-document digests or Git blob IDs.
- The three pre-existing focal proposition nodes remain in `adjudicated_propositions_v4.jsonl`: `HTTP-004-PROP-98efc3e3c78113abc489`, `HTTP-004-PROP-dbd441085404e941f80c`, and `HTTP-004-PROP-e862c18618b42a260fa5`.

The four new commit snapshots reuse the existing commit-pinned context records and their blob hashes. The RFC 7230 predecessor is not yet a curated HTTP-004 evidence row; it remains an externally verified source candidate. No evidence ID is manufactured for it.

## Review batch 1: five proposed relations

| Relation | From → to | Proposed interpretation |
|---|---|---|
| LREL-001 | RFC 7230 predecessor → initial HTTP URI proposition | Request-line scope reframed as HTTP-URI support recommendation |
| LREL-002 | RFC 7230 predecessor → initial HTTPS URI proposition | Request-line scope reframed as HTTPS-URI support recommendation |
| LREL-003 | Initial HTTP URI proposition → general URI proposition | Scheme-specific requirement consolidated into general URI requirement |
| LREL-004 | Initial HTTPS URI proposition → general URI proposition | Scheme-specific requirement consolidated into general URI requirement |
| LREL-005 | General URI proposition at relocation revision → upstream merge snapshot | Requirement retained unchanged at upstream merge |

I recommend these five relations. The first two assert a documented lineage/reframing, not strict text identity. The next two assert that both initial scheme-specific paragraphs feed into the later unified requirement. LREL-005 treats the upstream merge as a separate version checkpoint, not a duplicate to collapse.

## Review batch 2: four proposed relations

The remaining proposed links follow the generalized requirement through the change-note commit, final branch head, PR merge and RFC 9110 publication. They remain pending until reviewed.

## Evidence model and limits

- Issue evidence E01 and initial patch evidence E04 ground the predecessor-to-scheme-specific discussion and patch sequence. The official RFC 7230 section citation is retained separately; it is not silently assigned an episode evidence ID.
- E04 and E05 ground the two-to-one generalisation; E05/E06, E06/E07, E07/E08, E08, and E03/E08 support the later retention/publication edges.
- The PR base excerpt is a section-level negative comparison: the 8,000-octet recommendation is absent from the URI section at that base revision. It does not show that the full document or HTTP protocol lacks all related guidance.
- RFC Editor published text is anchored by section locators only. No raw offsets, full-document hash or Git blob is claimed for RFC 7230 or RFC 9110.
- Proposed relationships are not gold. No user ratification has yet been recorded.
- The existing `HTTP-004-CH01` change record remains `published_with_lineage_pending` pending review and subsequent reconciliation.
- The 46-row v4 proposition reference set and seven HTTP-004 proposition spans remain unchanged.

