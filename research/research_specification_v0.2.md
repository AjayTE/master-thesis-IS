# Research Specification v0.2

**Project:** From Discussion to Draft  
**Working title:** *Reconstructing Technical Issue Evolution in Internet Standards Development: An Evidence-Grounded LLM Framework*  
**Research domain:** Computational Social Science, Natural Language Processing and Internet Governance  
**Empirical setting:** Internet Engineering Task Force (IETF)  
**Status:** Preliminary research specification, December 2026

## 1. Research motivation

Internet standards are developed through distributed collaboration involving engineers, researchers, organisations and other participants. Much of this process takes place through working-group mailing lists, technical discussions and successive revisions of Internet-Drafts.

Participants raise technical concerns, challenge proposed solutions, suggest alternatives and negotiate requirements. Discussions may extend across multiple messages and evolve over time. Their outcomes may subsequently be reflected in one or more revisions of a technical specification.

Reconstructing this process computationally is challenging. Relevant information is distributed across unstructured email conversations, issue-tracking systems, pull requests, commits and multiple document versions. A technical concern may be described differently by different participants, discussed alongside related issues, or addressed through modifications distributed across successive revisions.

Large language models (LLMs) offer opportunities to extract and structure information from these sources. However, identifying a semantically plausible relationship between two passages does not establish that they refer to the same issue or that a later document change addresses the original concern.

This research investigates computational methods for reconstructing the evolution of technical issues throughout Internet standards development. It focuses on representing discussions as structured issue episodes and connecting them to candidate changes in subsequent versions of technical specifications.

## 2. Problem statement

Existing research has investigated dialogue acts in standards-development discussions, traceability between software-development artefacts, and LLM-based extraction and retrieval. However, technical issues can span multiple messages, argumentative exchanges, issue records, pull requests and successive document versions.

The central problem is to reconstruct these multi-stage relationships while preserving chronology, source provenance and uncertainty. The research will investigate whether an evidence-grounded framework can identify technical issue episodes, connect constituent discussions to subsequent document changes and determine what the available evidence establishes about their disposition.

Documentary traceability must be distinguished from causation. A later modification that corresponds to a previously discussed concern does not automatically demonstrate that the discussion caused the change.

## 3. Research aim and objectives

### 3.1 Aim

To develop and evaluate an evidence-grounded LLM framework for reconstructing the evolution of technical issue episodes across Internet standards-development discussions and successive versions of technical specifications.

### 3.2 Objectives

- **O1 — Dataset construction:** Construct a structured dataset connecting IETF discussions, issue records and successive Internet-Draft versions.
- **O2 — Issue episode extraction:** Identify technical concerns, arguments, objections and proposed responses across related messages.
- **O3 — Document traceability:** Retrieve and connect relevant changes in subsequent document versions to identified issue episodes.
- **O4 — Evidence-grounded relationships:** Represent links between issue episodes and document changes with supporting evidence and uncertainty.
- **O5 — Issue evolution:** Investigate how technical issues develop and classify their documented outcomes.
- **O6 — Experimental evaluation:** Compare the framework with conventional retrieval, NLP and alternative LLM approaches using manually annotated reference data.

## 4. Research questions

**RQ1 — Issue episode reconstruction:** How effectively can LLM-based methods identify and structure technical issue episodes from multi-message standards-development discussions?

**RQ2 — Multi-stage document traceability:** How effectively can computational methods trace technical issue episodes across successive versions of technical specifications, including relationships involving multiple discussion messages and document changes?

**RQ3 — Evidence-grounded issue evolution:** How reliably can the documented evolution and disposition of technical issue episodes be reconstructed using evidence-grounded computational methods?

## 5. Initial hypotheses

These hypotheses are provisional and subject to refinement after literature review and pilot experiments.

- **H1 — Discussion context:** Providing complete discussion-thread context will improve issue extraction compared with processing individual messages independently.
- **H2 — Hybrid retrieval:** Combining lexical and semantic retrieval will improve recall of relevant document changes compared with using either approach independently.
- **H3 — Episode-level representation:** Representing issues as multi-message episodes will improve traceability compared with treating individual messages and document changes as isolated pairs.
- **H4 — Evidence constraints:** Requiring explicit supporting passages will reduce unsupported traceability links compared with unconstrained LLM classification, potentially at the expense of coverage.

## 6. Research scope

### 6.1 Empirical setting

The initial setting is the Internet Engineering Task Force (IETF), which maintains public records of technical discussions, Internet-Draft revisions and published standards.

### 6.2 Candidate case studies

HTTP Core is the primary pilot candidate. Issues #202 and #258, pull requests #250 and #300, and HTTP Semantics drafts -05, -06 and -07 provide a promising issue-splitting example.

TLS 1.3 is a potential secondary case. The development of 0-RTT anti-replay protections provides a candidate case involving security-review records, mailing-list discussions and draft revisions.

Final case selection depends on data completeness and suitability.

### 6.3 Unit of analysis: technical issue episode

A technical issue episode represents a concern and its documented evolution across related discussions and subsequent document revisions. It may contain:

- one or more initial statements of a concern;
- related discussion messages and replies;
- supporting arguments and objections;
- proposed technical solutions;
- explicit decisions or conclusions;
- one or more candidate changes in later document versions;
- supporting evidence and uncertainty.

An episode is not necessarily a single email thread. Multiple threads may be connected when the documentary evidence supports the relationship.

### 6.4 Relationship structure

The research will not assume one-to-one relationships. One issue episode may correspond to multiple document modifications, and one modification may address several concerns. The data representation must support many-to-many relationships and issue splitting or merging.

### 6.5 Boundaries

The project investigates documentary traceability and issue evolution. It will not attempt to establish private motivations, determine individual influence or measure institutional power as a central objective. Knowledge graphs and participant-network analysis may be supporting representations, not primary objectives.

## 7. Proposed methodology

### 7.1 Data acquisition

Candidate sources include the IETF Datatracker API, public mailing-list archives, Internet-Draft archives, GitHub repositories and RFC Editor records. Original identifiers, timestamps and source references will be preserved.

### 7.2 Corpus construction and preprocessing

Messages will be parsed and normalised. Processing will identify timestamps, reply relationships, quoted text, signatures and duplicates. Document versions will be retrieved and normalised for comparison.

### 7.3 Issue episode identification

LLM-based extraction and structured information-processing methods will identify concerns, supporting arguments, objections, proposed solutions, responses, decisions and related messages. Ambiguous cases will be retained rather than forcibly assigned.

### 7.4 Document version analysis

Successive Internet-Draft versions will be compared to identify additions, removals and modifications. Candidate changes will be identified at section and passage level where possible.

### 7.5 Candidate retrieval

Initial strategies will include BM25 lexical retrieval, dense semantic retrieval using sentence embeddings, and hybrid retrieval. Candidate passages will be restricted to versions submitted after the relevant issue was raised.

### 7.6 Evidence-grounded traceability

LLMs will assess candidate relationships between issue episodes and document changes. Each proposed relationship will include issue and source identifiers, the candidate document version, relevant passages, relationship classification and uncertainty.

### 7.7 Issue evolution and disposition

Provisional labels include documented change incorporated, partially addressed, explicitly rejected, deferred, explicitly unresolved, unclear and not traceable. Absence of a retrieved change will not automatically be interpreted as unresolved.

### 7.8 Structured representation

Issue episodes, arguments, messages, document versions and changes will be stored in a structured dataset. A graph representation may support analysis, but will not be an independent primary objective.

## 8. Experimental design and evaluation

### 8.1 Initial benchmark

A manually annotated benchmark will be constructed from selected issue episodes. A preliminary target of 150–250 episodes will be considered after assessing feasibility and annotation effort. This is a planning target, not a fixed requirement.

### 8.2 Baselines and experimental approaches

- BM25 lexical retrieval.
- Dense semantic retrieval.
- Hybrid retrieval.
- Pairwise LLM issue-change classification.
- Episode-level LLM classification.
- Evidence-constrained LLM extraction.
- Agent-based retrieval as an optional extension if warranted by pilot results.

### 8.3 Metrics

Issue extraction: precision, recall, F1 and macro-F1.  
Candidate retrieval: Precision@k, Recall@k and Mean Reciprocal Rank.  
Traceability: precision, recall and F1 at relationship level; performance on one-to-many and many-to-one relationships.  
Evidence quality: evidence support rate and unsupported relationship rate.  
Disposition: accuracy, macro-F1 and inter-annotator agreement.  
Efficiency: processing time, inference cost and retrieval latency.

### 8.4 Experimental controls

Evaluation splits will be constructed at issue-episode level to reduce leakage between related messages. Retrieval will be restricted to document versions available after the issue arose. Where data permits, a separate standard may be used for cross-case evaluation.

### 8.5 Error analysis

Failure analysis will examine incorrect issue boundaries, merging distinct concerns, splitting one issue into unrelated episodes, missing arguments, irrelevant retrieval, incorrect interpretation of document changes, unsupported resolution claims and ambiguous evidence.

## 9. Expected contributions

- **C1 — Structured dataset:** A documented dataset of technical issue episodes connecting standards discussions to successive document versions.
- **C2 — Computational methodology:** An evaluated framework combining LLM issue extraction, information retrieval, document-version analysis and evidence-grounded relationship identification.
- **C3 — Empirical findings:** An investigation of documented issue evolution and the limitations of automated reconstruction.

These are intended contributions. Their novelty and significance will be evaluated against the literature and experiments.

## 10. Technical environment and reproducibility

The main implementation language is Python. Candidate tools include Requests, Pandas, NumPy, SQL/PostgreSQL, spaCy, scikit-learn, Transformers, Hugging Face, hosted LLM APIs, Pydantic, BM25, Sentence Transformers, NetworkX, SciPy, Statsmodels, Matplotlib, Git, pytest and LaTeX.

Software architecture and model selection will be determined incrementally.

## 11. Project milestones

0. Research specification.
1. Literature review and research-gap validation.
2. Dataset exploration and feasibility.
3. Data acquisition and preprocessing.
4. Benchmark construction and annotation.
5. Computational system development.
6. Experimental evaluation.
7. Empirical analysis.
8. Thesis writing.

Progression between phases depends on the preceding findings. Research questions, hypotheses and methodological choices may be revised as necessary.

## 12. Guiding principle

The research will remain focused on a specific scientific question while developing computational methods that are reproducible and transferable to other empirical research settings. The objective is not to create a general-purpose AI system, but to investigate a well-defined problem through rigorous computational and empirical methods.
