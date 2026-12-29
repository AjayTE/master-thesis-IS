# Phase 1 — Literature Review and Research Foundation

**Project:** From Discussion to Draft  
**Status:** Initial literature review completed provisionally

## 1. Overview

Phase 1 examined Internet standards development, dialogue analysis, requirements traceability, LLM-based information extraction, retrieval-augmented generation and computational analysis of evolving technical documents. The research idea was refined from general analysis of standards discussions to reconstruction of technical issue episodes across discussions and successive document versions.

## 2. Main literature findings

### LEDA (Karan et al., 2023)

LEDA provides an annotated IETF email dataset for dialogue-act analysis. It contributes useful approaches to email segmentation, quoted-text handling, discussion context and annotation. Its primary task is dialogue-act classification, not tracing technical issues through subsequent document changes.

### Issue-based requirements traceability (Lyu et al., 2023)

This review surveys methods for recovering and maintaining traceability relationships between software-development artefacts. It establishes that issue-to-artefact link recovery is an established research problem. The most common studied pair in its reviewed corpus was issue reports and code commits.

### Pre-requirements traceability (Mucha et al., 2024)

This review examines traceability from informal source material into requirements. It highlights difficulties arising from unstructured, heterogeneous source information and the need to preserve links to their origins.

### RAG-based requirements traceability (Hey et al., 2025)

This work combines retrieval and LLM assessment of candidate trace links. It motivates independent evaluation of retrieval and classification stages, rather than reporting only an end-to-end score.

### LinkAnchor (Akhavan et al., 2026)

LinkAnchor uses an iterative LLM agent to recover issue-to-commit links by navigating repository artefacts. It demonstrates that multi-step retrieval and multiple resolving commits are already studied. Our contribution cannot simply be the use of an agent or multi-artefact linking.

### RFSeek (Rotman et al., 2025)

RFSeek extracts structured protocol knowledge from RFCs while retaining supporting source passages. It provides a precedent for evidence-grounded extraction from long technical documents. It does not, as far as the reviewed description establishes, reconstruct the prior development history of those specifications.

### IETF / IRTF standards-data research draft (2026)

The draft provides current methodological context for analysing standards-development records, including source completeness, provenance and limits of participation metrics. It is a research draft, not an adopted IETF standard.

## 3. Refined research direction

The primary unit of analysis is a **technical issue episode**: a concern and its documented evolution across multiple discussions, arguments, proposals and document revisions.

The system must support many-to-many relationships, issue splitting and merging, temporal constraints and evidence provenance.

## 4. Preliminary research gap

Existing research has developed computational methods for dialogue-act analysis in standards discussions, traceability between software artefacts, LLM-based link recovery and evidence-grounded extraction from published specifications.

An opportunity remains to investigate how these capabilities can be integrated to reconstruct the documented evolution of technical issues across heterogeneous standards-development records, including discussions, issue-tracking records, review activity, pull requests and successive normative-document revisions.

This is a candidate research gap, not a proven novelty claim. A more systematic search is required before making a definitive claim.

## 5. Transition to Phase 2

HTTP Core and TLS 1.3 were selected as candidate empirical cases. Phase 2 examines whether their records are sufficiently complete and traceable to support a reproducible dataset and benchmark.
