# Primary and methodological source catalogue

## Primary technical and process sources

| Source | Use | URL |
|---|---|---|
| Issue #202 — Tighten language around GET request bodies | Initial ambiguity and proposed stronger wording | https://github.com/httpwg/http-core/issues/202 |
| IETF 104 HTTP Core minutes | Documented issue-splitting decision | https://httpwg.org/wg-materials/ietf104/minutes.html |
| Issue #258 | Separate DELETE discussion | https://github.com/httpwg/http-core/issues/258 |
| PR #250 | GET wording development | https://github.com/httpwg/http-core/pull/250 |
| PR #300 | DELETE wording development | https://github.com/httpwg/http-core/pull/300 |
| RFC 9110 | Final GET/DELETE semantics | https://www.rfc-editor.org/rfc/rfc9110.html |
| RFC 8174 | BCP 14 capitalization / keyword semantics | https://www.rfc-editor.org/rfc/rfc8174.html |
| RFC 7282 | Rough consensus principles | https://www.rfc-editor.org/rfc/rfc7282.html |
| IETF Standards Process guide | Process stages and WGLC | https://www.ietf.org/process/process/ |
| IETF Working Groups guide | Working group operations and consensus | https://www.ietf.org/process/wgs/ |
| RFC 9307 | IAB workshop on analysing IETF data | https://www.rfc-editor.org/rfc/rfc9307.html |

## Candidate issue leads beyond the original shortlist

- Issue #879 — Transfer-Encoding in HTTP/1.0 requests: https://github.com/httpwg/http-core/issues/879
- Issue #99 — Scope of Retry-After: https://github.com/httpwg/http-core/issues/99
- Issue #839 — Last-Modified and scope of updates: https://github.com/httpwg/http-core/issues/839
- Issue #462 — Validation failures: https://github.com/httpwg/http-core/issues/462
- Issue #277 — GET versus POST for information retrieval: https://github.com/httpwg/http-core/issues/277

These are *leads*, not yet validated corpus episodes. A discussion page alone does not establish that a corresponding normative change reached a document version.

## Current standards-process and 2026 methodological context

- RFC 8174 — BCP 14 upper/lowercase rules: https://www.rfc-editor.org/rfc/rfc8174.html
- RFC 7282 — rough consensus, not majority voting: https://www.rfc-editor.org/rfc/rfc7282.html
- IETF standards process guide: https://www.ietf.org/process/process/
- IETF working group guide: https://www.ietf.org/process/wgs/
- Perkins et al., *Analysing Internet Standards Data*, active IRTF Internet-Draft, version 01 (2026-11-02; work in progress): https://datatracker.ietf.org/doc/draft-irtf-rasprg-analysing-ietf-data/01/

## Additional prospect-screening records added in Phase 2 Batch 1

- Issue #18 — TE: trailers; linked PR #341; final context in RFC 9110 §§6.5 and 10.1.4: https://github.com/httpwg/http-core/issues/18 ; https://github.com/httpwg/http-core/pull/341
- Issue #99 — Retry-After scope: https://github.com/httpwg/http-core/issues/99 ; RFC 9110 §10.2.3
- Issue #28 — Vary/cache-key explanation: https://github.com/httpwg/http-core/issues/28 ; RFC 9111 §§2 and 4.1
- Issue #46 — wildcard in Accept-* fields: https://github.com/httpwg/http-core/issues/46 ; RFC 9110 §12.5
- Issue #235 — OPTIONS and empty response Content-Length; erratum 5806: https://github.com/httpwg/http-core/issues/235 ; https://www.rfc-editor.org/errata/eid5806
- Issue #1111 — If-Match and caching intermediaries (open interpretive issue at source check): https://github.com/httpwg/http-core/issues/1111
- Issue #1113 — invalid Content-Length with valid Transfer-Encoding (post-publication interpretation issue): https://github.com/httpwg/http-core/issues/1113

## Contribution-process caution

The HTTP Core contribution guide explains that issue closure is used to organise discussion and reflect a proposed resolution in drafts; it explicitly says closure does not necessarily reflect Working Group consensus. Some issues require an explicit consensus call and are labelled accordingly. Source: https://github.com/httpwg/http-core/blob/main/CONTRIBUTING.md
