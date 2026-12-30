# HTTP-002 — Transfer-Encoding, HTTP/1.0 and request-smuggling ambiguity

**Status:** source-supported candidate; discussion and final published text inspected, but the exact PR #905 patch and intermediate draft commits still require line-level verification.

## Why this case matters

This case is methodologically valuable because it does not reduce to a clean `ought` → `SHOULD`/`MUST` substitution. Issue #879 began with an ambiguity about whether HTTP/1.0 recipients should interpret `Transfer-Encoding`. It developed into a broader question about ambiguous message framing, the risks of request smuggling, compatibility with deployed implementations, and how to close connections safely without requiring every recipient to reject every suspicious message.

The issue page links the discussion to PR #905 and records the issue as closed. RFC 9112 §6.3 contains the resulting message-framing rules; §11.2 explicitly notes that the specification introduced new request-parsing requirements to reduce request-smuggling effectiveness. The final text preserves `ought to be handled as an error` in the generic Transfer-Encoding + Content-Length case, while adding specific connection-closing requirements and an explicit HTTP/1.0 rule. This is a more nuanced outcome than simply strengthening `ought` to `SHOULD` or `MUST`.

## Reconstructed deliberative arc (source-supported, not exhaustive)

1. **Problem framing (22 June 2021).** The issue authors describe conflicting interpretations of a paragraph stating that HTTP/1.1 fields are generally defined for all HTTP/1.x versions and a separate paragraph saying HTTP/1.0-only implementations might not understand transfer-coded content. They outline a proxy/backend parsing mismatch and report observations from testing a small set of deployed proxies and servers. Those observations are participant-reported evidence, not an independently sampled measurement study.
2. **Standards-version constraint (22 June–1 July).** A contributor argues that new requirements cannot simply be retrofitted onto servers that only implement HTTP/1.0. Another participant points to the existing `ought` warning for conflicting framing fields and asks whether it is sufficient or should be strengthened.
3. **Evidence and interpretive disagreement (8–14 July).** The issue authors report that only one of six tested servers rejected requests with both fields. Other participants question whether stronger wording would change implementations that already do not follow the existing text. Participants also disagree about when a connection should close and whether immediate rejection could break legacy behavior.
4. **Alternative design proposals (14–21 July).** A proposal to reject more cases is debated. A later proposal focuses instead on processing the suspicious request, refusing to process subsequent requests on the same connection, and then closing the connection. A contributor explains historical reasons for the interaction of `Content-Length` and `Transfer-Encoding`; another accepts the proposed new requirements while asking that the rationale be made explicit.
5. **Published specification (RFC 9112, June 2022).** Section 6.3 permits a server to reject a request containing both fields or process it using Transfer-Encoding alone, but in either case requires the connection to be closed after responding. Separately, a server or client receiving an HTTP/1.0 message with Transfer-Encoding must treat framing as faulty and close the connection after processing. The generic `ought` statement remains in the first rule.

## Analytical interpretation

The main evolution is not a single scalar increase in deontic strength. The final specification disaggregates the problem into distinct contexts and assigns different requirements to each:

- **Generic TE + Content-Length:** rejection is permitted, but not mandatory; connection closure after processing is mandatory.
- **HTTP/1.0 message containing Transfer-Encoding:** faulty framing must be assumed and the connection must be closed after processing.
- **Forwarding:** the RFC also imposes requirements on intermediaries that choose to forward such a message.

The case is therefore a strong candidate for modelling **scope, actor, action and sequencing** of normative requirements. The key semantic change is better expressed as a change in the *structure of the rule* than as a replacement of one modal token with another.

## Evidence limitations

- The issue page directly exposes the discussion, but the exact PR #905 patch, branch commit sequence and document snapshot immediately before and after the PR have not been independently recovered in this workspace.
- The deployment observations are participant-reported and limited to the authors' described sample. They must not be presented as representative prevalence estimates.
- The issue closure and linked PR identify a resolution path, but closure alone is not proof of working-group consensus. The HTTP Core contribution guide explicitly warns against that inference.
- The official RFC proves the final published wording, not that every discussion statement caused a particular sentence.

## Sources

- Issue #879: https://github.com/httpwg/http-core/issues/879
- Mailing-list request for implementer input: https://lists.w3.org/Archives/Public/ietf-http-wg/2021JulSep/0042.html
- Linked PR #905 (patch still to verify): https://github.com/httpwg/http-core/pull/905
- RFC 9112 §6.3 and §11.2: https://www.rfc-editor.org/rfc/rfc9112.html
- HTTP Core contribution guidance: https://github.com/httpwg/http-core/blob/main/CONTRIBUTING.md

## Current coding recommendation

- Episode type: security/interoperability requirement evolution.
- Change dimensions: scope, actor/recipient role, required action, connection lifecycle, exception/option structure, rationale.
- Discourse functions present: proposal, objection, technical rationale, implementation report, compatibility concern, counter-proposal, editor response.
- Consensus status: final published text observed; formal consensus instrument not independently verified from the issue/PR sources currently inspected.
- Corpus inclusion: **high-priority candidate**, pending exact PR/diff verification.
