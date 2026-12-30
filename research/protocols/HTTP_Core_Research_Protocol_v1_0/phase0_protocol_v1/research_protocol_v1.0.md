# Research Protocol v1.0

## Evidence-linked reconstruction of normative change in Internet standards

**Empirical setting:** IETF HTTP Core development records  
**Protocol status:** Proposed for lock-in; literature review and corpus census still required  
**Protocol version:** 1.0  
**Pilot episode:** HTTP-EPISODE-001 (issues #202/#258; PRs #250/#300)

---

## 1. Research purpose

This project investigates whether a reproducible, evidence-grounded computational workflow can reconstruct how normative propositions in technical standards are proposed, debated, revised, incorporated into specification text, or left unresolved across distributed development records.

The project is not primarily an automated summarization system. Its target is **documentary traceability**: connecting a claim or proposal in a discussion to the relevant revision of a specification, while preserving the source evidence and the uncertainty of the relationship.

The first empirical setting is the public IETF HTTP Core development repository. HTTP-EPISODE-001 is a development and pilot case used to build the collection and annotation workflow. It must not be treated as a held-out test case after its records have informed codebook or prompt design.

### Provisional contribution statement

A hybrid, evidence-linked method and research dataset for reconstructing normative-change episodes across standards discussions, review records, version-control history, and specification text. The contribution will be claimed only to the extent that the literature review and evaluation establish a defensible gap and measurable performance.

Do not claim that the project is the first of its kind until the related-work review has tested that claim.

## 2. Research questions

**RQ1 — Documentary retrieval and episode reconstruction**  
How effectively can computational methods identify and retrieve the discussion records, reviews, commits, diffs, and specification snapshots relevant to a normative-change episode?

**RQ2 — Discourse and proposition extraction**  
How accurately can a computational system identify atomic discourse units and extract the proposition being proposed, challenged, supported, qualified, or reported, including its actor, modality, action, object, scope, conditions, attribution, and rationale?

**RQ3 — Normative-change classification and traceability**  
How accurately can the system classify the effect of a revision on a normative proposition and link that effect to source-supported discussion and revision evidence?

**RQ4 — Robustness across episodes**  
How does performance vary across different types of normative change, document sections, discussion patterns, and episodes not used for system development?

These are exploratory research questions, not pre-registered causal hypotheses. Specific hypotheses may be added after the literature review and corpus census, before final evaluation.

## 3. Scope and corpus boundaries

### 3.1 Primary corpus

The primary corpus is the public `httpwg/http-core` repository and its associated public issue and pull-request records. The initial pilot concerns `draft-ietf-httpbis-semantics-latest.xml`, but candidate discovery should inventory the repository's relevant specification XML files rather than assume that this one file is the entire corpus.

Use the repository's XML specification sources as primary text artifacts. HTML renderings and generated files may be retained as reference material but should not be counted as independent normative revisions when they are mechanically generated from XML.

The repository's HTTP Core page identifies the repository as the working area for HTTP protocol documents, directs contributors to make PRs against XML rather than HTML, and notes that contributions fall under the IETF NOTE WELL terms. These details inform source selection and later data-release review.

### 3.2 Pilot and evaluation separation

- **Development/pilot:** HTTP-EPISODE-001 (#202/#258; PR #250/#300). This case has already informed manual interpretation, annotation design, and pipeline development.
- **Evaluation candidates:** additional episodes discovered through a documented corpus-wide census. These must be held out by episode from prompt/system development when used as test cases.
- **External generalization:** a second standards repository is optional and is not required for the minimum viable paper. Add one only if the HTTP Core study is sound and a comparable source history can be collected without changing the research question.

### 3.3 Planning target

Initially aim to identify approximately **8–12 eligible episodes** across HTTP Core, including the pilot as a development case and at least two editorial-only or otherwise non-normative control cases where available. This is a planning target, not a quota. The final sample size must follow the corpus census and the availability of traceable evidence. If the repository cannot support this number, report the actual candidate universe and narrow the claims rather than manufacture a sample.

### 3.4 Episode inclusion criteria

An episode is eligible for the normative-change set when:

1. A version-controlled specification text contains a candidate change to a requirement, recommendation, permission, prohibition, or other normative proposition.
2. A before-and-after document state can be identified by immutable commit or version identifiers.
3. At least one public discussion or review record is explicitly linked to the change, or the link can be supported by direct documentary evidence such as a PR's commit ancestry and file changes.
4. The episode can be bounded with a documented start/end rule and its source coverage can be audited.

Editorial-only or no-normative-change examples may be included as negative controls if their before/after text can be compared and the absence of a normative change is supported by human review.

### 3.5 Exclusion and special handling

Exclude generated HTML-only changes, formatting-only artifacts caused by build processes, merge noise that does not alter the target specification, and records with no recoverable source provenance. Do not exclude a difficult case merely because its discussion is contentious or its trace link is incomplete; classify it as incomplete/ambiguous when it is useful for evaluating the system's limits.

## 4. Core analytical concepts

### 4.1 Episode

A bounded set of related source records and specification revisions concerning a particular candidate change. An episode can span one or more issues, pull requests, review threads, commits, and document versions. It is not defined solely by a GitHub issue number.

### 4.2 Source record

An immutable source artifact such as an issue, issue comment, timeline event, PR description, PR comment, review, review comment, commit, patch, meeting record, or specification snapshot. Each record retains a stable ID, timestamp (including timezone where available), source URL or Git object ID, and collection provenance.

### 4.3 Atomic discourse unit

The smallest contiguous source span that expresses one annotatable discourse act or one separable proposition. A source comment may contain several units; several sentences may form one unit when they express a single act. Segmentation is annotated separately from categorical labels.

### 4.4 Normative proposition

A statement about required, recommended, permitted, discouraged, or prohibited behaviour. Represent the proposition, where applicable, as:

- actor;
- modal or deontic force;
- action/predicate;
- object/target;
- scope and applicability;
- conditions and exceptions;
- exact supporting source span.

Do not infer a requirement solely from the presence of a modal-looking word. Conversely, do not assume that all normative text uses an RFC 2119/8174 keyword.

### 4.5 Exact wording and BCP 14 modal interpretation

Preserve the exact source wording and capitalization. RFC 8174 clarifies that RFC 2119/BCP 14 keywords have their defined special meanings when written in all capitals; lowercase words retain their ordinary English meanings. It also notes that normative text does not necessarily need to use those keywords. Therefore, maintain separate fields for `modal_surface_form`, `modal_canonical`, and `is_bcp14_keyword`/`normative_keyword_status`. Do not normalize `SHOULD not` into `SHOULD NOT` without recording that the source did not use the canonical all-uppercase form.

### 4.6 Normative effect of a specification revision

Classify a before/after change by semantic effect, not only by textual difference:

- `introduction` — a normative proposition appears where none existed;
- `removal` — an existing proposition disappears;
- `strengthening` — the requirement becomes more demanding or restrictive;
- `weakening` — the requirement becomes less demanding or restrictive;
- `scope_change` — covered actors, targets, situations, or applicability change;
- `condition_or_exception_change` — conditions or exceptions change;
- `replacement` — one proposition is replaced by another materially different proposition;
- `reformulation_same_effect` — wording changes but the normative effect is judged equivalent;
- `editorial_only` — no normative effect is identified;
- `mixed_or_unclear` — evidence does not support a single classification.

A change in modal keyword does not automatically imply a change in force unless the proposition, actor, scope, and conditions are compared. A change in the action or target may materially alter the proposition even if the modal remains the same.

### 4.7 Discourse function and stance

Keep these dimensions separate:

- `discourse_function`: proposal, objection, support, qualification, clarification, technical rationale, evidence/experience, decision/report, procedural, or other;
- `stance`: the speaker's position toward the explicitly identified focal proposition or proposal (supports, opposes, conditional/mixed, descriptive/no position, unclear);
- `stance_target`: what the stance is directed toward (a technical proposition, another participant's argument, a PR/process decision, or another identified target);
- `attributed_to`: the person whose view is being reported when different from the source author.

Do not equate an objection to the inclusion of a change in a particular PR with opposition to the technical proposition itself.

### 4.8 Consensus and decision evidence

Do not infer working-group consensus from PR approval, issue closure, an individual participant's comment, or a merged commit. Store the type of evidence actually present, for example:

- individual proposal or opinion;
- participant-reported meeting sentiment;
- meeting minutes;
- explicit chair statement or consensus call;
- PR review approval;
- PR merge;
- issue closure;
- published specification text.

These are different procedural facts. IETF working-group decisions use rough consensus; the IETF guidance places responsibility for determining consensus with the chair (and sometimes the responsible Area Director). A participant's report that a room had a particular sentiment is evidence of that participant's report, not by itself a formal consensus record.

## 5. Data collection and provenance

### 5.1 Required source types

For each selected episode, collect where publicly available:

1. Git repository identity, snapshot HEAD, branches/tags as relevant, and tracked specification XML paths;
2. commit metadata: full SHA, author/committer timestamps, parents, message, changed paths, and diffs;
3. pull-request metadata, descriptions, comments, reviews, review comments, commit lists, changed-file lists, merge metadata, and API pagination status;
4. issue descriptions, comments, timeline events, labels/state, and cross-references;
5. before/after specification snapshots or the exact Git blobs needed to reconstruct them;
6. relevant meeting minutes or mailing-list records when directly referenced or necessary to substantiate a claimed decision, with their own provenance.

Do not assume an API request returning successfully means a source collection is complete. Record pagination, rate limits, permission failures, deleted/unavailable records, retries, and collection time.

### 5.2 Git merge handling

Retain all parent SHAs for merge commits. Do not use one generic first-parent patch as the only representation of every merge. Record first-parent and relevant second-parent/PR-branch comparisons, merge base, PR association, and the rationale for selecting the patch used to represent the PR contribution. Upstream synchronization merges and PR integration merges must be distinguished. Preserve raw Git objects and generated patches separately.

### 5.3 Provenance requirements

Every derived record must be traceable to one or more source records. Preserve immutable IDs, URLs, full commit SHAs, source timestamps, collection timestamps, repository snapshot SHA, and hashes for collected files. Keep raw responses immutable; transformations create new versioned outputs.

### 5.4 Data protection and release

Use public project records only. Do not collect unnecessary personal information such as email addresses or profile details. Retain author handles only where needed for accurate attribution and source traceability. Before public release, review the GitHub/API terms and IETF NOTE WELL/copyright and contribution terms applying to the records and documents. Prefer releasing scripts, schemas, derived metadata, and short source-linked evidence spans where permitted; do not assume all raw discussion text or specification content can automatically be redistributed.

## 6. Annotation and reference data design

### 6.1 Current pilot status

The first pilot collection contains 127 normalized records, including 56 text-bearing records and 58 issue timeline events. Eighteen text-bearing records have already been discussed in an AI-assisted collaborative calibration process (12 selected calibration records plus six supplementary records). A second human annotator has independently submitted labels for the 12 calibration records. These materials are useful for codebook development, but the AI-assisted collaborative labels are not a fully independent human reference set.

Preserve all original submissions unchanged. Keep calibration, supplementary, independent, and adjudicated annotations in separate files/versions.

### 6.2 Fresh independent sample

There are currently 38 text-bearing records not yet used in the collaborative annotation discussions, subject to a final check against the actual source inventory. Select a stratified random sample of approximately 20–24 records from these 38 for a fresh independent exercise. Record the random seed, strata, candidate list, and selected IDs.

Both human annotators should label this sample independently using the frozen codebook, without seeing each other's annotations or model-generated suggestions. Neither annotator should discuss the cases until both submissions are frozen. If the second annotator can annotate all 38, that is preferable, but the minimum planned exercise is the fresh 20–24-record subset.

### 6.3 Agreement and adjudication

- First align atomic units using source spans and a documented matching rule. Do not compare row numbers or assume one-to-one segmentation.
- Evaluate segmentation separately using span overlap/exact-match and precision/recall/F1 as appropriate.
- For aligned categorical fields with suitable categories and adequate observations, report raw agreement and Cohen's kappa with confidence intervals and category distributions. Interpret kappa cautiously when prevalence is highly imbalanced or the sample is small.
- For multi-label rationales, evaluate each label as a binary decision or use an appropriate multi-label agreement measure; do not treat a semicolon-separated set as one nominal category.
- For free-text propositions, use a documented qualitative rubric and adjudication rather than pretending they are identical strings.
- Adjudication happens only after independent labels are locked. Preserve both original labels and the adjudicated result with a reason for each resolution.

The 12-record calibration exercise is a codebook/usability pilot, not the primary human-human reliability estimate.

## 7. Computational method to be developed

The intended system is a modular hybrid pipeline with auditable intermediate outputs:

1. **Episode candidate discovery:** enumerate relevant XML changes and candidate issue/PR/commit references across the repository; use both explicit links and content-based signals. Keyword-only discovery is insufficient.
2. **Evidence retrieval:** retrieve candidate comments, reviews, commits, diffs, and document snapshots for each episode.
3. **Atomic-unit segmentation:** identify source spans expressing distinct discourse acts or propositions.
4. **Structured extraction:** extract author, attributed speaker, discourse function, stance and stance target, target method/section, normative proposition slots, exact modality, rationale, conditions, and exceptions.
5. **Specification comparison:** compare before/after text and classify the normative effect using proposition-level semantic fields.
6. **Evidence linking:** connect discussion units to propositions, proposals, revisions and resulting text only where the source supports the link. Distinguish explicit references from inferred candidate links.
7. **Event chronology and graph export:** produce a chronology and evidence graph with typed nodes and edges, timestamps, confidence/uncertainty, and source pointers.

The system must be able to abstain or return `unclear/insufficient evidence`; it must not fabricate missing discussions, rationales, or consensus.

## 8. Baselines and experimental evaluation

Minimum planned comparisons:

- **Retrieval:** explicit GitHub references and simple keyword/regex retrieval; BM25 lexical retrieval; hybrid retrieval where justified.
- **Segmentation/extraction:** simple sentence or rule-based baselines; LLM extraction from the full record; evidence-retrieval plus constrained LLM extraction.
- **Normative-effect classification:** diff/modal-keyword heuristics; contextual LLM comparison of before/after propositions; hybrid rule-plus-LLM approach.
- **Evidence linking:** explicit source links/PR ancestry baseline; lexical similarity baseline; evidence-constrained relation extraction.

Do not add baselines merely to make the experiment table longer. Each baseline must represent a meaningful alternative and be implemented reproducibly.

### 8.1 Metrics

- Retrieval: precision, recall, F1, Precision@k and Recall@k where a ranked list is produced.
- Segmentation: exact or overlap-based span precision/recall/F1 and unit-count error.
- Categorical extraction: per-class precision/recall/F1, macro-F1, confusion matrices, and agreement statistics on the human-coded subset.
- Multi-label rationales: per-label and micro/macro precision/recall/F1.
- Normative-effect classification: macro-F1 and confusion matrix, with special reporting for `editorial_only` and `reformulation_same_effect`.
- Evidence links: edge precision/recall/F1 and unsupported-link rate.
- Grounding: proportion of generated claims supported by the cited source span; invalid or irrelevant citations; correct abstention where evidence is absent.
- Chronology: temporal ordering accuracy and errors involving author date, committer date, merge date, and publication date.

Report results by episode and change type, not only as one aggregate score. Include error analysis with representative false positives and false negatives.

### 8.2 Data splitting and leakage control

Split by episode, not by individual comments. Records from the same episode must not be split across development and test sets. Use the pilot episode for development only. Hold out entire episodes for evaluation; if the number of episodes is small, use leave-one-episode-out evaluation or clearly label results as exploratory. Do not tune prompts or extraction rules on held-out episode annotations.

### 8.3 Reproducibility of LLM experiments

Record provider, exact model/version identifier, access date, system and task prompts, prompt hashes, temperature and other generation settings, structured-output schema, retries/repair steps, tool/retrieval context, token/cost data where available, and every model failure. Preserve raw model outputs separately from parsed/normalized outputs.

## 9. Candidate hypotheses (only after the literature review)

Do not lock directional hypotheses yet. After reviewing prior requirements-traceability, mining-software-repositories, NLP information extraction, and LLM grounding work, decide whether to test hypotheses such as:

- evidence-retrieval plus constrained extraction reduces unsupported claims relative to unconstrained LLM extraction;
- hybrid retrieval improves recall over explicit-reference or keyword-only retrieval;
- contextual proposition comparison better distinguishes semantic normative changes from editorial-only changes than modal-keyword/diff heuristics.

These remain candidate hypotheses, not current findings.

## 10. Threats to validity to address

- **Construct validity:** normative force may be expressed without BCP 14 keywords; exact modal casing does not alone establish the discourse function.
- **Internal validity:** multiple commits, rebases, merges, and concurrent edits complicate attribution of a textual change to a particular discussion.
- **Selection validity:** linked/public GitHub episodes may overrepresent well-documented or contentious changes.
- **Annotation validity:** segmentation and stance are interpretive; the pilot includes AI-assisted annotations and must not be misrepresented as fully independent human coding.
- **External validity:** HTTP Core is one technical standards community; generalization beyond it requires additional corpora.
- **Temporal validity:** author, committer, review, merge, meeting, and publication dates are different event times.
- **Platform validity:** GitHub records may not include mailing-list, meeting, or informal discussion that influenced a decision.
- **Model validity:** models may be sensitive to prompt wording, context length, source ordering, provider/version changes, and evidence omissions.

## 11. Phase gates and deliverables

| Phase | Deliverable | Exit condition |
|---|---|---|
| 0. Protocol | This protocol, decision log, literature matrix | Research question, scope, definitions, sampling and evaluation plan reviewed and locked |
| 1. Corpus discovery | Full XML/commit/issue/PR candidate inventory | Candidate universe and selection rationale audited |
| 2. Data collection | Versioned episode corpus and manifest | Pagination, source coverage, merge ancestry, hashes and failures audited |
| 3. Annotation | Frozen codebook, independent labels, adjudication and reliability report | Unit alignment and agreement analysis documented; reference set versioned |
| 4. Pipeline | Tested modular system and configs | Reproducible end-to-end run on development episodes |
| 5. Evaluation | Baseline and system results | Held-out episode evaluation, metrics and error analysis complete |
| 6. Robustness | Cross-episode/optional external validation | Limits and transfer evidence documented |
| 7. Release and writing | Manuscript, figures, software and permitted dataset | Claims match evidence; reproduction instructions pass |

## 12. Literature review plan

The related-work review should cover at least four intersecting areas:

1. Requirements engineering and requirements traceability/link recovery.
2. Mining software repositories and issue/commit/PR linkage.
3. NLP and structured extraction of requirements, argumentation, discourse relations, and normative language.
4. LLM-based information extraction, retrieval grounding, evidence attribution, and evaluation.

The initial bibliography below is a starting point, not a completed systematic review. Search databases and venues systematically, record search strings and dates, screen titles/abstracts/full texts with inclusion criteria, and add seminal references identified by backward/forward citation chasing.

## 13. Initial authoritative and research references

- RFC 2119, *Key words for use in RFCs to Indicate Requirement Levels*: https://datatracker.ietf.org/doc/html/rfc2119
- RFC 8174, *Ambiguity of Uppercase vs Lowercase in RFC 2119 Key Words*: https://datatracker.ietf.org/doc/html/rfc8174
- RFC 7282, *On Consensus and Humming in the IETF*: https://datatracker.ietf.org/doc/html/rfc7282
- IETF, *Guide to IETF Working Groups*: https://www.ietf.org/process/wgs/
- HTTP Core working area and contribution guidance: https://httpwg.org/http-core/
- Wang et al. (2024), *An empirical study on the state-of-the-art methods for requirement-to-code traceability link recovery*, Journal of King Saud University – Computer and Information Sciences, 36(6), 102118. https://doi.org/10.1016/j.jksuci.2024.102118
- *On the effectiveness of automated tracing from model changes to project issues* (2023), Information and Software Technology, 160, 107226. https://doi.org/10.1016/j.infsof.2023.107226
- *FRLink: Improving the recovery of missing issue-commit links by revisiting file relevance* (2017), Information and Software Technology, 84, 33–47. https://doi.org/10.1016/j.infsof.2016.11.010
- *Structured information extraction from scientific text with large language models* (2024), Nature Communications, 15, 1418. https://doi.org/10.1038/s41467-024-45563-x

## 14. Decisions still provisional

The following cannot be responsibly frozen until the relevant phase:

- final number of selected episodes (after census);
- exact distribution across normative-change categories (after screening);
- whether an external second corpus is feasible (after primary-corpus audit);
- final model/provider choice (after a small reproducibility and cost test);
- final hypotheses and novelty claim (after the literature review);
- final public data-release format (after license/terms review).

**Protocol discipline:** Any substantive revision must be recorded in the decision log and issued as v1.1, v1.2, etc. Do not silently overwrite this version.
