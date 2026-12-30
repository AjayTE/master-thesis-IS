# HTTP-P013 — OPTIONS and empty response Content-Length requirement

**Screening status:** erratum_path_pending  
**Prospect type:** erratum_boundary_control  
**Priority:** medium

## Source-supported issue summary

The issue identifies a statement in RFC 7231 that a server MUST generate Content-Length: 0 when no payload body is sent, and argues this is wrong for 204 responses and responses using chunked encoding. The issue links RFC erratum 5806 and is labelled erratum/semantics.

## Published-text check

The case should be checked against the erratum record and the superseding HTTP semantics text. Because the origin is a published-RFC erratum rather than ordinary editor-draft evolution, it is analytically distinct from the main episode sample.

## Analytical value and current interpretation

Valuable boundary/control for detecting change pathways outside the ordinary issue→PR→draft→RFC sequence. Keep in a separate errata stratum.

## Required next verification

Retrieve RFC errata 5806 status, disposition, submitter/response and corresponding RFC 9110 text; classify verified erratum correction separately.

## Sources

- https://github.com/httpwg/http-core/issues/235
- https://www.rfc-editor.org/errata/eid5806

## Inclusion rule

Do not count this prospect as a validated episode until the source pathway and before/after document evidence meet the corpus quality gate.
