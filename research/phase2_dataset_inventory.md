# Phase 2 — Dataset Inventory and Feasibility

**Status:** Source inventory and preliminary reconstruction complete; raw acquisition outstanding.

## 1. Candidate A: HTTP Core

**Primary pilot candidate:** request-body semantics for GET and DELETE.

### Records identified

- Issue #202: https://github.com/httpwg/http-core/issues/202
- Issue #258: https://github.com/httpwg/http-core/issues/258
- Pull request #250: https://github.com/httpwg/http-core/pull/250
- Pull request #300: https://github.com/httpwg/http-core/pull/300
- HTTP Working Group IETF 104 minutes: https://github.com/httpwg/wg-materials/blob/gh-pages/ietf104/minutes.md
- HTTP Semantics draft -05: https://datatracker.ietf.org/doc/draft-ietf-httpbis-semantics/05/
- HTTP Semantics draft -06: https://datatracker.ietf.org/doc/draft-ietf-httpbis-semantics/06/
- HTTP Semantics draft -07: https://datatracker.ietf.org/doc/draft-ietf-httpbis-semantics/07/
- RFC 9110: https://www.rfc-editor.org/rfc/rfc9110.html

### Preliminary history

Issue #202 opened on 19 March 2019 and originally covered GET and DELETE request-body semantics. HTTP Working Group minutes from IETF 104 record an intention to strengthen the GET wording and discuss DELETE separately. PR #250 initially included both methods; the DELETE changes were removed during review. Issue #258 was then opened and explicitly described as split from #202. PR #250 was merged on 3 November 2019 and PR #300 on 4 February 2020. Draft -06 (4 November 2019) contains the GET change; draft -07 (7 March 2020) contains the DELETE change. The resulting recommendations appear in RFC 9110.

These are preliminary source-level findings from public records previously inspected. Verify full contents, exact dates, all intermediate commits and section-level changes after raw acquisition.

### Why HTTP Core is the primary pilot

- Explicit issue and pull-request relationships.
- An observable issue split.
- Multiple commits and review discussion.
- Versioned normative documents.
- A published RFC endpoint.
- Potentially useful evidence for testing many-to-many relationships and issue-boundary changes.

## 2. Candidate B: TLS 1.3

Candidate issue: TLS 1.3 0-RTT anti-replay protections.

Sources identified:

- Issue #1001: https://github.com/tlswg/tls13-spec/issues/1001
- TLS 1.3 draft -20: https://datatracker.ietf.org/doc/draft-ietf-tls-tls13/20/
- TLS 1.3 draft -21: https://datatracker.ietf.org/doc/draft-ietf-tls-tls13/21/
- RFC 8446: https://www.rfc-editor.org/rfc/rfc8446.html

Preliminary inspection suggests a security-review issue, an explicit comment that a new anti-replay section was added, and a corresponding change between draft revisions. The complete intermediate discussion, commits and mailing-list history have not been reconstructed. Retain as a secondary candidate until inspected.

## 3. Comparison

| Criterion | HTTP Core | TLS 1.3 |
|---|---|---|
| Explicit issue references | Strong | Some explicit evidence identified |
| Issue splitting | Yes | Not established |
| Pull requests | Two identified | Full chain not yet reconstructed |
| Commit histories | Available to acquire | Available to acquire |
| Draft revisions | Identified | Identified |
| Published RFC | RFC 9110 | RFC 8446 |
| Pilot suitability | High | Secondary/contrast case |

## 4. Data acquisition inventory

| Data type | Acquisition method | Status |
|---|---|---|
| Repository metadata | GitHub REST API | Not acquired locally |
| Issues and comments | GitHub REST API | Not acquired locally |
| Issue events/timelines | GitHub REST API | Not acquired locally |
| PR metadata and reviews | GitHub REST API | Not acquired locally |
| Commits and changed files | GitHub REST API / Git | Not acquired locally |
| Meeting minutes | GitHub raw file / Git | Source identified, raw file not acquired locally |
| Internet-Draft snapshots | IETF archive | Source identified, raw files not acquired locally |
| RFC 9110 | RFC Editor | Source identified, raw file not acquired locally |

## 5. Feasibility conclusion

HTTP Core provides a promising initial pilot because its records contain explicit relationships and a branching issue history. The data inventory is not equivalent to a downloaded dataset. Phase 2 is complete only after raw acquisition, metadata preservation, checksums and manual reconstruction from exact source passages.

## 6. Next tasks

1. Acquire GitHub issue, comment, event, timeline, pull-request, review, commit and file records.
2. Acquire the original HTTP Semantics draft snapshots and RFC text/XML.
3. Save meeting minutes with retrieval provenance.
4. Generate checksums.
5. Reconstruct the issue episode from raw records and precise locators.
