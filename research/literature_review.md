# Literature Review Working Notes

This file records the papers reviewed so far. Summaries are preliminary working notes; verify full bibliographic details, page numbers and claims against the source PDFs before thesis submission.

## 1. IETF dialogue analysis

### Karan et al. (2023) — LEDA

Karan, V. M., Khare, P., Shekhar, R., McQuistin, S., Castro, I., Tyson, G., Perkins, C., Healey, P. G. T., & Purver, M. (2023). LEDA: A Large-Organization Email-Based Decision-Dialogue-Act Analysis Dataset. *Findings of ACL 2023*, 6080–6089. https://doi.org/10.18653/v1/2023.findings-acl.378

- Setting: IETF mailing-list discussions.
- Contribution: annotated dialogue-act dataset and analysis.
- Reported corpus: 8,230 annotated segments, 2,196 messages, 363 authors, four selected Internet-Drafts.
- Methods: segment-level annotation and BERT/BiLSTM classification.
- Relevance: email segmentation, quote handling, thread context and annotation.
- Difference from our project: dialogue-act classification rather than issue-to-document evolution traceability.
- Links: https://aclanthology.org/2023.findings-acl.378/ ; https://github.com/

## 2. Issue-based requirements traceability

### Lyu et al. (2023)

Lyu et al. (2023). A Systematic Literature Review of Issue-Based Requirement Traceability. *IEEE Access*, 11, 13334–13348. https://doi.org/10.1109/ACCESS.2023.3242294

- Review of issue-based traceability research.
- Relevant tasks: link generation, recovery, maintenance and aid.
- The review reports issue-report-to-commit links as the most frequently studied artefact pair in its corpus.
- Relevance: establishes trace-link recovery as an existing research field and informs baselines.
- Difference: software issue trackers and development artefacts are not identical to heterogeneous standards discussions and normative document histories.

### Mucha, Kaufmann and Riehle (2024)

Mucha, Kaufmann & Riehle (2024). A systematic literature review of pre-requirements specification traceability. https://doi.org/10.1007/s00766-023-00412-z

- Reviews traceability from informal source material into requirements.
- Relevance: discussions and informal records as origins of formalised technical artefacts.
- Difference: our setting includes iterative issue evolution and versioned standards documents.

## 3. LLM-based traceability

### Hey et al. (2025)

Hey et al. (2025). Requirements Traceability Link Recovery via Retrieval-Augmented Generation. https://doi.org/10.1007/978-3-031-88531-0_27

- RAG pipeline retrieves candidate requirement pairs and uses an LLM to assess trace links.
- Relevance: motivates independent retrieval evaluation and LLM link classification.
- Note: reported F1 values are not directly comparable with LinkAnchor metrics because datasets and measures differ.

### Akhavan et al. (2026) — LinkAnchor

Akhavan et al. (2026). LinkAnchor: An Autonomous LLM-Based Agent for Issue-to-Commit Link Recovery. Published in the 2026 ACM PACMSE/FSE volume; exact final bibliographic details and DOI to verify.

- Iterative agent retrieves issue descriptions/comments, commit histories, code and other repository context.
- Relevance: multi-step retrieval, multiple resolving commits, error analysis and repository tools.
- Implication: multi-step retrieval and many-to-many links alone cannot be claimed as novel.

## 4. Evidence-grounded protocol analysis

### Rotman et al. (2025) — RFSeek

Rotman et al. (2025). *RFSeek and Ye Shall Find*. Full venue and DOI details to verify from the paper.

- Extracts protocol state-machine information from RFCs.
- Uses retrieval and source passages to support extracted transitions.
- Relevance: provenance and evidence-grounded analysis of long technical documents.
- Difference: extracts protocol behaviour from published RFCs rather than tracing development discussions into later versions.

## 5. IETF / IRTF standards-data research

### Analysing Internet Standards Data (2026)

Perkins, Castro, Yanagida and McQuistin (2026). *Analysing Internet Standards Data*. Internet-Draft, draft-irtf-rasprg-analysing-ietf-data-01. https://datatracker.ietf.org/doc/draft-irtf-rasprg-analysing-ietf-data/

- Research draft on data collection and analysis for standards-development processes.
- Relevance: provenance, data completeness, sources and limitations of participation metrics.
- Status: research draft, not an adopted standard.

## 6. Research-gap working assessment

Our potential contribution is not simply applying an LLM to IETF data, recovering issue-to-commit links, constructing a graph or extracting protocol facts. These directions already have relevant precedents.

The candidate contribution is an evaluated, evidence-grounded representation of **technical issue episodes** across heterogeneous standards-development records, with explicit temporal ordering, issue splitting/merging, many-to-many links to document changes and calibrated uncertainty about documentary disposition.

This should be tested against a systematic search for prior work on standards issue lifecycle reconstruction, requirements traceability, change-impact analysis, design rationale capture and provenance-aware document linking.
