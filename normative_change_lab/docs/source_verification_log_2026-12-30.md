# Source verification log — 2026-12-30

This log records primary-source pages directly retrieved during the current work session. It supplements (and does not replace) the per-record evidence in `corpus/episodes/*/evidence.jsonl`.

## Directly viewed issue / process sources

| Research item | Primary source | What the source directly establishes | What it does not establish |
|---|---|---|---|
| HTTP-001: GET/DELETE request content | [Issue #202](https://github.com/httpwg/http-core/issues/202) | The issue author describes ambiguity in “no defined semantics” and proposes stronger wording for DELETE; the issue page links PR #250. | It does not by itself establish the final outcome or complete intermediate wording history. |
| HTTP-001: split decision | [IETF 104 HTTP Core minutes](https://httpwg.org/wg-materials/ietf104/minutes.html) | The minutes record that clarity was desired, ask whether DELETE is like GET or OPTIONS, and record the decision to strengthen GET language and open a separate issue for DELETE. | It does not prove that every later wording detail was agreed in that meeting. |
| HTTP-002: Transfer-Encoding in HTTP/1.0 | [Issue #879](https://github.com/httpwg/http-core/issues/879) | The issue page identifies the HTTP/1.0 interpretation question and links PR #905. Retrieved discussion excerpts show debate over whether `ought` should become `SHOULD` or `MUST`, alongside the limit that HTTP/1.0 implementations cannot simply be retrofitted with new requirements. | Participant reports about deployed behaviour are not representative measurement data; final PR lineage still needs commit/diff verification. |
| HTTP-003: cache validation failures | [Issue #462](https://github.com/httpwg/http-core/issues/462) | The issue author proposes changing an existing `MAY` to prose and adding retrying as another option when validation receives a 5xx. The page links PR #468. | The issue body alone does not establish the adopted final rule or the exact patch. |
| HTTP-004: URI / request-line length | [Issue #169](https://github.com/httpwg/http-core/issues/169) | The issue quotes the 8,000-octet request-line recommendation, explains its intended purpose, and proposes moving/generalising it to HTTP(S) URIs in semantics. The page links PR #243. | It does not establish the exact scope or force of the final wording; PR/draft diff still required. |
| HTTP-005: Last-Modified validator scope | [Issue #839](https://github.com/httpwg/http-core/issues/839) | The issue explains a possible over-broad cache-update effect when Last-Modified is treated as a strong validator; it explicitly relates the question to issues #832 and #510 and links PR #892. | It remains provisional until the exact response-text change and its relationship to related issues are reconstructed. |
| HTTP-006: If-Unmodified-Since with unknown date | [Issue #326](https://github.com/httpwg/http-core/issues/326) | The issue asks what a server should do when the request includes If-Unmodified-Since but the target has no known modification date; the author proposes 412 as an intuition. The page links PR #348. | The author’s intuition is a proposal, not evidence of adoption; patch and final text comparison remain required. |
| HTTP-007: status-code understanding and caching | [Issue #120](https://github.com/httpwg/http-core/issues/120) | The issue challenges the existing claim that a response cannot be stored when a cache does not understand its status code. The page links PR #241. | The issue body does not establish the final normative scope or whether the change is a genuine relaxation, clarification, or restatement. |

## Search/retrieval observations retained for follow-up

- The GitHub search result for issue #879 exposed comments dated 22 June, 1 July and 6 July 2021. It showed that participants distinguished a new requirement for HTTP/1.0 implementations from stronger handling of suspicious messages by implementations that already process the relevant framing rules.
- The current `sampling_frame_v1.csv` groups issue #120 with PR #241 and issue #839 with PR #892. These links are visible on the issue pages but must not be treated as proof that the PR patch caused every later RFC wording difference.
- The direct PR pages for #343, #345, #468, #243, #348, #241, #892 and #905 were not retrievable through the current browser route during this check. They remain explicit source-verification tasks. No patch-level claim is upgraded based only on the failed retrieval attempt.

## Evidence-status rule

A record can be `primary_source_viewed` while a linked causal/chronological claim remains `pending`. Viewing an issue establishes what the issue says; it does not establish that its proposal was adopted. The next verification pass must recover the linked pull-request diff, review, commit, and pre/post draft text for each candidate.
