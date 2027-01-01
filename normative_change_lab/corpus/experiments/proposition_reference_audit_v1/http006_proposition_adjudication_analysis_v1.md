# HTTP-006 — normative proposition graph and adjudication analysis v1

**Analysis ID:** `HTTP-006-NORMATIVE-PROPOSITION-GRAPH-DRAFT-V1`  
**Status:** analytical proposal; all new proposition structures and relationships remain pending researcher ratification.  
**Purpose:** calibrate how NormTrace represents a versioned requirement when a change is expressed through applicability conditions, companion obligations, a withdrawn intermediate revision, and a later published-standard formulation.

## 1. Main finding

HTTP-006 should not be represented as a simple replacement of one sentence by another, nor should its trajectory be labelled unqualifiedly as a “scope narrowing”.

The source history supports a more precise account:

- The baseline says that an origin server MUST evaluate the If-Unmodified-Since condition before performing the method, and MUST NOT perform the method when the selected representation's last modification date is later than the date in the field.
- The initial PR temporarily limits evaluation to unsafe methods. That limitation is challenged and explicitly backed out.
- The draft makes modification-date availability explicit as a condition on the focal MUST-NOT rule.
- A separate no-date paragraph is briefly added, but it names **If-Modified-Since** inside the If-Unmodified-Since section. It is a historical source anomaly, not a valid proposition about the focal field.
- That separate paragraph is later deleted while the date-availability condition remains.
- The PR merge therefore expresses the no-date case through a conditional formulation, not through a separate explicit MUST-ignore sentence.
- RFC 9110 §13.1.4 later states the no-date outcome explicitly: a recipient MUST ignore If-Unmodified-Since when the resource has no modification date available.

The strongest interpretation is **condition explicitisation / applicability specification with a material no-date consequence**. Whether that should be described as a strict narrowing of the previous rule is less certain: the baseline comparison presupposes a last-modification date, and participants explicitly discuss how the condition should behave when no date exists. The source change is unambiguous; its semantic relation is not reducible to token-level diff.

## 2. Separate proposals from document requirements

Issue #326 contains at least two competing no-date positions:

1. The issue author proposes returning 412 if the modification date cannot be determined.
2. A response proposes that an origin server can ignore If-Unmodified-Since when the resource has no concept of modification time.

A third proposal concerns method scope: evaluate the condition only before unsafe methods. That proposal is actually incorporated into the first PR commit, challenged by a reviewer, and later explicitly withdrawn by its proposer.

These must be represented as **discourse proposals**, not treated as if they were all document requirements. The final normative text is a separate layer. In particular, “can ignore” in the discussion is not equivalent in force to the published RFC's “MUST ignore”.

## 3. Five proposition families, not one sentence

The paragraph contains multiple normative propositions. I recommend distinguishing at least four related families, with the no-date outcome recorded as a later explicit formulation.

| Family | Normative content | Role in this case |
|---|---|---|
| Evaluate condition | Origin server MUST evaluate If-Unmodified-Since before performing the method | Companion requirement; temporarily limited to unsafe methods and then restored |
| Do not perform method | Origin server MUST NOT perform the method when the date comparison makes the condition false | Focal requirement whose date-availability condition becomes explicit |
| Respond with 412 / qualifying 2xx | Origin server MUST respond with one of the specified outcomes when the prohibition condition applies | Companion conditional obligation; should not be lost inside the larger sentence |
| Do not send validator | In the qualifying 2xx case, origin server MUST NOT send a validator unless the request is verified as a duplicate | Nested companion prohibition |
| Ignore when no date | Recipient MUST ignore If-Unmodified-Since when the resource has no modification date available | Explicit published-standard formulation of the no-date outcome |

This decomposition is analytically useful, but the final dataset may choose to represent a compound clause as one proposition with structured subclauses. The key requirement is that the 412/2xx outcome and validator restriction must not disappear merely because the focal research question concerns date availability.

## 4. Focal baseline and PR-merge propositions

### Baseline (pre-change parent and later PR base)

The focal span is:

```text
The origin server &MUST-NOT; perform the requested method if the selected
representation's last modification date is more recent than the date
provided in the field value;
```

Proposed structure:

| Dimension | Proposed value |
|---|---|
| Actor | origin server |
| Force | prohibition |
| Action | perform |
| Object | the requested method |
| Condition | selected representation's last modification date is more recent than the field value |
| Explicit date-availability gate | absent from this focal clause |

The surrounding context separately says the server MUST evaluate the condition before performing the method, MUST respond with 412 or a qualifying 2xx, and in the latter case MUST NOT send a validator unless the request is verified as a duplicate.

### PR merge result

The focal span is:

```text
If the selected representation has a last modification date, the origin server
&MUST-NOT; perform the requested method if that date is more recent than the date
provided in the field value.
```

Proposed structure:

| Dimension | Proposed value |
|---|---|
| Actor | origin server |
| Force | prohibition |
| Action | perform |
| Object | the requested method |
| Condition | selected representation has a last modification date AND that date is more recent than the field value |

The modal force, actor and action remain stable. The explicit availability gate is added to the condition. The 412/2xx response obligation and nested validator rule remain in the paragraph and should be represented as related companion propositions or subclauses.

**Recommended alignment label:** `condition_explicitation_and_applicability_specification`. Avoid a bare `scope_narrowing` label unless the researcher explicitly accepts the interpretation that the baseline covered the no-date case in a determinate way.

## 5. The published RFC is related, not verbatim

RFC 9110 §13.1.4 states:

```text
A recipient MUST ignore the If-Unmodified-Since header field if the resource
does not have a modification date available.
```

This changes the surface formulation and the grammatical actor:

- PR merge: an origin server, with a date-availability condition on the MUST-NOT action.
- RFC: a recipient, with an explicit MUST-ignore action when no modification date exists.

The RFC text is substantively aligned with the PR's date-availability treatment and with the change-note explanation, but it is not a verbatim successor sentence. I recommend a relationship such as `substantively_aligned_non_verbatim_explicit_outcome`, with the relation marked as researcher-adjudicated rather than inferred from string similarity.

The issue author's 412 proposal is not the final outcome. The March 20 “can ignore” response anticipates the no-date disregard concept, but its permission-like wording is not identical in force to the published MUST-ignore rule.

## 6. Important companion requirement: evaluating the condition

The first PR commit changes:

```text
MUST evaluate the condition prior to performing the method
```

to:

```text
MUST evaluate the condition prior to performing an unsafe method
```

A reviewer questions whether this restriction is intended. The proposer initially defends the restriction, then later writes that the change is not supportable and is backed out. The final branch/merge returns to the general method wording.

This is an important temporal test. A system that looks only at the first commit could incorrectly report “unsafe methods only” as the final requirement. We should capture the transient state and the retraction explicitly, while keeping it separate from the focal no-date applicability change.

## 7. Intermediate field-name anomaly

The 27 April revision briefly adds a paragraph stating that when the origin server has no modification date, the **If-Modified-Since** header field MUST be ignored. This is in the If-Unmodified-Since section, but the field name is literally different.

Recommended treatment:

- preserve the exact historical text and version locator;
- classify it as a field-name mismatch/anomalous intermediate clause;
- do not silently correct the name to If-Unmodified-Since;
- do not count it as a valid focal If-Unmodified-Since proposition;
- retain it as an error/revision event in the version history.

This is a useful stress test for source-faithful extraction and entity resolution.

## 8. Proposed logical representation

Let:

- (D): a last modification date is available;
- (L): the available last modification date;
- (T): the timestamp in If-Unmodified-Since;
- (Q): the origin server verifies that the requested state change is already reflected in the current resource state.

The shared companion requirements include:

- evaluate the If-Unmodified-Since condition before performing the method;
- when the focal condition prohibits the method, respond with 412, or a qualifying 2xx when (Q) holds;
- in the qualifying 2xx case, do not send a validator unless the request is verified as a duplicate.

The focal condition can be rendered:

[
	ext{Baseline: } (L > T) Rightarrow 	ext{MUST NOT perform the method}
]

[
	ext{PR merge: } (D land L > T) Rightarrow 	ext{MUST NOT perform the method}
]

The published RFC explicitly states the no-date branch:

[

eg D Rightarrow 	ext{MUST ignore If-Unmodified-Since}
]

These formulae are a proposed abstraction, not a replacement for the exact RFCXML text. In particular, the baseline expression assumes a defined (L); the discussion shows that the treatment of the absent-date case was contested. The formalisation must preserve that uncertainty instead of pretending that the baseline logically entailed one specific response.

## 9. Recommendations on the three queued candidates

| Candidate | Recommendation | Required refinement |
|---|---|---|
| HTTP-006-REF-CAND-001 | Accept the exact focal baseline span | Add links/context for the separate MUST-evaluate and MUST-respond clauses |
| HTTP-006-REF-CAND-002 | Accept the exact PR-merge focal span | Use condition explicitisation/applicability specification as the proposed relation; retain uncertainty about the baseline's no-date semantics |
| HTTP-006-REF-CAND-003 | Accept as a separate published-standard proposition | Link as substantively aligned, non-verbatim explicit outcome, not as an identical PR successor |

These are analytical recommendations only. All three remain pending researcher ratification. The version-relation classification for the baseline-to-PR proposition has since been researcher-approved; this does not accept or gold any of the three proposition candidates.

## 10. Proposed additions to the reference data

In addition to the three queued focal candidates, prepare companion reference candidates for:

1. MUST evaluate the condition before performing the method (including the temporary unsafe-method-only state and retraction);
2. MUST respond with 412 or a qualifying 2xx under the focal condition;
3. MUST NOT send a validator in the qualifying 2xx case unless the request is verified as a duplicate.

The three companion requirements should not automatically be counted as three additional focal changes. Their purpose is to test whether a reconstruction system preserves the full normative context and does not discard linked obligations.

## 11. Researcher decisions still required

1. **Approved 2027-01-01:** classify the baseline-to-PR relationship as `condition_explicitation_and_applicability_specification`, rather than unqualified scope narrowing. This decision covers the relationship label only; it does not settle every semantic consequence of the baseline's under-specified no-date case.
2. Should the response obligation and validator prohibition be separate sibling/child proposition records, or structured subclauses of the focal proposition?
3. Is the PR-to-RFC relation appropriately represented as substantively aligned but non-verbatim?
4. Should the erroneous intermediate If-Modified-Since sentence be treated as an anomaly and excluded from the focal IUS proposition gold?
5. Should the issue author's 412 proposal and the March 20 “can ignore” proposal be retained as discourse-proposal nodes only?

## Provenance

The analysis uses:
- the 48-record source snapshot, blob SHA `b26fe18a0a040c2ab9df94826057368a38f4b687`;
- the 11 exact version-context rows, blob SHA `6505db16cb4921e4446cddef3f4303c0ef293e6f`;
- HTTP-006 claims, blob SHA `e854dd499f8a77fcfcd369a2ef02ce0ee3da54a1`;
- HTTP-006 evidence, blob SHA `dd24162c39ddf673a1de55354016c8f6b910d045`;
- the published-standard source record HTTP-006-E13 (RFC 9110 §13.1.4).

The original proposition candidate queue and existing adjudicated records are not modified by this draft.
