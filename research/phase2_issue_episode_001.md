# HTTP-EPISODE-001 — Preliminary Manual Reconstruction

**Title:** Request-body semantics for GET and DELETE  
**Repository:** `httpwg/http-core`  
**Period:** 2019–2022  
**Annotation status:** Preliminary reconstruction; not gold-standard evaluation data

## 1. Overview

Issue #202 originally concerned ambiguity around request bodies for GET and DELETE. The HTTP Working Group subsequently decided to strengthen GET wording and consider DELETE separately. The DELETE concern became issue #258, explicitly split from #202. Separate pull requests #250 and #300 were merged and the corresponding wording appeared in successive HTTP Semantics drafts.

## 2. Source records

- S1 — Issue #202: https://github.com/httpwg/http-core/issues/202
- S2 — IETF 104 HTTP Working Group minutes: https://github.com/httpwg/wg-materials/blob/gh-pages/ietf104/minutes.md
- S3 — PR #250: https://github.com/httpwg/http-core/pull/250
- S4 — Issue #258: https://github.com/httpwg/http-core/issues/258
- S5 — PR #300: https://github.com/httpwg/http-core/pull/300
- S6 — HTTP Semantics draft -05: https://datatracker.ietf.org/doc/draft-ietf-httpbis-semantics/05/
- S7 — HTTP Semantics draft -06: https://datatracker.ietf.org/doc/draft-ietf-httpbis-semantics/06/
- S8 — HTTP Semantics draft -07: https://datatracker.ietf.org/doc/draft-ietf-httpbis-semantics/07/
- S9 — RFC 9110: https://www.rfc-editor.org/rfc/rfc9110.html

## 3. Preliminary chronology

| Date | Event | Record |
|---|---|---|
| 2019-03-19 | Original issue opened | #202 |
| March 2019 | Working-group discussion separates GET and DELETE handling | IETF 104 minutes |
| 2019-09 | PR #250 initially proposes changes to GET and DELETE | #250 |
| 2019-09-30 | DELETE is separated into child issue | #258 |
| 2019-11-03 | GET PR merged | #250 |
| 2019-11-04 | Draft -06 published | Draft -06 |
| 2020-02-04 | DELETE PR merged | #300 |
| 2020-03-07 | Draft -07 published | Draft -07 |
| 2022-06 | RFC 9110 published | RFC 9110 |

Dates and details must be confirmed from complete raw records before final annotation.

## 4. Branch A — GET

- Original concern: ambiguity and interoperability implications of GET request bodies.
- PR: #250.
- Draft endpoint: -06.
- Published specification: RFC 9110, Section 9.3.1.
- Preliminary disposition: documented change incorporated.

## 5. Branch B — DELETE

- Original concern: initially part of #202, then separated into #258.
- PR: #300.
- Draft endpoint: -07.
- Published specification: RFC 9110, Section 9.3.5.
- Preliminary disposition: documented change incorporated.

## 6. Relationship inventory

| Source | Relationship | Target | Preliminary evidence |
|---|---|---|---|
| #258 | SPLIT_FROM | #202 | Explicit issue description |
| PR #250 | FIXES | #202 | PR description |
| PR #300 | FIXES | #258 | PR description |
| Draft -06 change | DOCUMENTS_CHANGE_FOR | #202 | Change history and section comparison |
| Draft -07 change | DOCUMENTS_CHANGE_FOR | #258 | Change history and section comparison |

## 7. Evidence levels

- E1: explicit reference in a source record.
- E2: explicit documentary decision in minutes or review comments.
- E3: textual correspondence in document revisions.
- E4: relationship reconstructed by researcher/model inference.

These levels are provisional and will be formalised in the annotation guidelines.

## 8. Outstanding verification

- Retrieve complete raw comments and timeline events.
- Retrieve PR review comments and reviews.
- Retrieve all commits and patches for PRs #250 and #300.
- Download exact draft text/XML and relevant RFC source.
- Compare normative sections and change logs.
- Attach exact evidence excerpts and precise locators.
- Confirm chronology and relationship semantics.

**Warning:** This document is a researcher summary. It must not be used as verbatim source evidence or supplied to the model as though it were original material.
