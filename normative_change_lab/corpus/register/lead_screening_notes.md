# Additional public issue leads — initial screening notes

These are not yet included episodes. Each requires linked pull-request discovery, draft/commit history and before/after text verification.

| Issue | Topic | What the public issue record shows | Why it may be useful | Current status |
|---|---|---|---|---|
| #879 | Transfer-Encoding in HTTP/1.0 requests | A July 2021 contributor questions whether the wording around conflicting Transfer-Encoding and Content-Length implies optional rejection or a binding requirement; discussion includes implementation compatibility and request-smuggling concerns. | Strong candidate for modality interpretation, technical rationale, implementation evidence and security trade-offs. | High-priority lead; verify final change and linked PR. |
| #99 | Retry-After scope | The issue frames ambiguity over whether applicability is server-, request-, resource- or connection-wide, and suggests request/resource scope. | Good scope/condition extraction case, possibly a clarification or no-change control. | Medium-priority lead; verify outcome. |
| #839 | Last-Modified validation scope | The issue discusses the effect of validation on multiple responses associated with one URI and the risk of updating the wrong representation metadata. | Good semantic scope and edge-case reasoning case. | Medium-priority lead; verify eventual document delta. |
| #462 | Validation failures | The issue proposes changing a MAY expressed in cache validation fallback text into prose and adding retry as an option. | Boundary between normative force change, editorial rephrasing and semantic option expansion. | Medium-priority lead; verify outcome. |
| #277 | GET vs POST for sensitive retrieval parameters | The issue revisits information retrieval and request content on GET, including sensitive parameters. | Could expose recurring conceptual debate but may overlap the GET/DELETE episode. | Related lead; avoid double-counting until independence assessed. |
| #1111 | If-Match and caching intermediaries | The issue asks what a cache/intermediary may ignore or evaluate and highlights tension between wording and procedure. | Role/scope ambiguity and potential clarification. | Open/unresolved at time of crawl; boundary lead only. |
| #1113 | Invalid Content-Length with valid Transfer-Encoding | The issue asks whether gateways must not forward messages with invalid Content-Length while valid Transfer-Encoding is present. | Potential normative interpretation and security/framing case, but postdates RFC 9110 publication. | Newer lead; verify if spec/errata changed. |

Initial source pages:
- https://github.com/httpwg/http-core/issues/879
- https://github.com/httpwg/http-core/issues/99
- https://github.com/httpwg/http-core/issues/839
- https://github.com/httpwg/http-core/issues/462
- https://github.com/httpwg/http-core/issues/277
- https://github.com/httpwg/http-core/issues/1111
- https://github.com/httpwg/http-core/issues/1113

Source visibility status is recorded in `additional_issue_leads.csv`. Avoid converting issue-page text into a full episode until document history is verified.
