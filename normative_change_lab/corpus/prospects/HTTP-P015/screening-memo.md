# HTTP-P015 — Invalid Content-Length with valid Transfer-Encoding

**Screening status:** closed_discussion_no_pr_visible  
**Prospect type:** post_publication_interpretation_control  
**Priority:** medium

## Source-supported issue summary

Opened in February 2024, the issue asks whether a gateway must not forward a message with an invalid Content-Length but valid Transfer-Encoding. The author presents two potentially competing readings of RFC 9110 §8.6 and RFC 9112 §6.3, and later edits the opening post to say the question has been answered.

## Published-text check

The issue page showed no linked PR or document revision. It is post-publication interpretation, not evidence that the 2022 normative text changed.

## Analytical value and current interpretation

Useful control for evidence-grounded interpretation: a question can be resolved in discussion without a specification change. It also tests whether a model attributes the answer to an actual source rather than inventing a revision event.

## Required next verification

Capture the answer/comment IDs and test whether the interpretation is documented in errata or later RFC text; otherwise retain as non-change control.

## Sources

- https://github.com/httpwg/http-core/issues/1113
- https://www.rfc-editor.org/rfc/rfc9110.html#section-8.6
- https://www.rfc-editor.org/rfc/rfc9112.html#section-6.3

## Inclusion rule

Do not count this prospect as a validated episode until the source pathway and before/after document evidence meet the corpus quality gate.
