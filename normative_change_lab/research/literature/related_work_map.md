# Related-work map and positioning notes

**Version:** 0.1-working; source-checked 2026-12-30

This is a focused mapping, not yet a systematic literature review. A full paper literature review should extend the search across ACL Anthology, IEEE/ACM, Requirements Engineering, CSCW/ICWSM, legal NLP and argument mining, and record search strings, dates and inclusion decisions.

## 1. IETF and standards-development data science

### Khare et al. (2022), *The Web We Weave: Untangling the Social Graph of the IETF*

This ICWSM study uses public email discussions and co-authorship relationships to model the social graph of IETF participants and examine centrality, affiliation and draft adoption. It is directly relevant because it demonstrates that IETF deliberation records support computational social-science research. Its analytical focus is the participant network and adoption dynamics, rather than reconstructing the evolution of individual normative propositions through discussion, review and text revisions.

- DOI: https://doi.org/10.1609/icwsm.v16i1.19310
- Publisher page: https://ojs.aaai.org/index.php/ICWSM/article/view/19310
- Author/project page: https://csperkins.org/publications/2022/06/khare2022weave/

### McQuistin et al. (2021), *Characterising the IETF Through the Lens of RFC Deployment*

This IMC study analyses a large dataset (reported as 2.4 million emails, 8,711 RFCs and 4,512 authors) to study collaboration, standards production, and deployment. It establishes an important large-scale empirical tradition for studying IETF activity. The proposed project is complementary: its unit is a normative-change episode and its target is traceability from deliberative claims to requirement revisions, rather than aggregate RFC production/deployment patterns.

- DOI: https://doi.org/10.1145/3487552.3487821
- Author/project page: https://csperkins.org/publications/2021/11/mcquistin2021characterising/

### ten Oever et al. (2022), RFC 9307, *Report from the IAB Workshop on Analyzing IETF Data (AID) 2021*

This report records an IAB workshop devoted to analysing IETF data and identifying research opportunities. It provides field context and helps position computational analysis of standards-development records as an established research concern, not a contrived use of public data.

- RFC: https://www.rfc-editor.org/rfc/rfc9307.html
- Datatracker: https://datatracker.ietf.org/doc/html/rfc9307

## 2. Requirements traceability and requirements engineering

### Mucha, Kaufmann & Riehle (2024), *A systematic literature review of pre-requirements specification traceability*

The review defines pre-requirements traceability as linking requirements to their origins, such as stakeholder interviews, meeting protocols or legacy systems. Based on 77 articles, it reports that pre-specification traceability has received less attention than post-specification traceability. This is conceptually close to the proposed evidence-chain problem: recover the origin and deliberative history of normative statements, not only link requirements to downstream code or tests.

- DOI: https://doi.org/10.1007/s00766-023-00412-z
- Publisher: https://link.springer.com/article/10.1007/s00766-023-00412-z

### *Requirements traceability technologies and technology transfer decision support: A systematic review* (2018)

This review synthesises requirements-traceability techniques and challenges. It is useful for grounding IR/traceability baselines and explaining why trace-link recovery is a mature but difficult problem. The proposed task extends the typical artifact-to-artifact link by representing the evolution of a requirement through discourse moves, rationale and versioned normative text.

- DOI: https://doi.org/10.1016/j.jss.2018.09.001
- Publisher: https://www.sciencedirect.com/science/article/pii/S0164121218301754

## 3. Evidence extraction and grounded generation

### Mani, Liang & Lipton (2024), *Fast Evidence Extraction for Grounded Language Model Outputs*

This FEVER 2024 paper frames evidence extraction for generated summary lines as an extractive QA problem and evaluates span-level source evidence. It supports the design choice to evaluate evidence links separately from generation quality. In this project, the unit should be a claim about a historical event or normative proposition, linked to the exact source span that supports it.

- ACL Anthology: https://aclanthology.org/2024.fever-1.24/
- DOI: https://doi.org/10.18653/v1/2024.fever-1.24

## 4. Normative language and standards-specific interpretation

### RFC 8174 (Leiba, 2017), BCP 14

RFC 8174 clarifies that the defined special meanings of RFC 2119/BCP 14 keywords apply only when the terms appear in all capitals. It also explicitly says normative text need not use those keywords. This yields a central methodological constraint: uppercase token changes are a useful candidate-generation feature but are neither a complete detector nor a sufficient semantic label.

- RFC Editor: https://www.rfc-editor.org/rfc/rfc8174.html
- DOI: https://doi.org/10.17487/RFC8174

### RFC 7282 (Resnick, 2014), *On Consensus and Humming in the IETF*

RFC 7282 explains rough consensus and explicitly rejects a simple majority-vote model. This supports a strict distinction between observable process traces (meeting minutes, chair statements, objections addressed) and automated inference of consensus. The framework should identify evidence of decisions and unresolved objections, not claim to algorithmically determine consensus from GitHub closure or comment counts.

- RFC Editor: https://www.rfc-editor.org/rfc/rfc7282.html
- DOI: https://doi.org/10.17487/RFC7282

## 5. Positioning and research gap — cautious formulation

The literature supports three adjacent research lines:

1. **IETF computational social science** at ecosystem scale (participant networks, collaboration, adoption and deployment);
2. **requirements traceability** between requirements and origins/artifacts, including pre-specification sources;
3. **NLP/LLM evidence extraction** for linking generated claims to supporting text.

The proposed contribution lies at their intersection: an episode-level computational method and benchmark for tracing normative propositions from distributed standards-development discourse through proposal, argument, revision, and resulting specification text, with explicit actor/stance/scope/condition dimensions and auditable evidence links.

This is a *positioning hypothesis*, not a verified claim that no prior work addresses this task. The next literature review iteration must search argument mining, deliberation analysis, legal deontic NLP, requirements change impact analysis, standards engineering, and LLM-assisted traceability before asserting novelty.

## 6. Current IETF-data methodology context (2026 working draft)

### Perkins, Castro, Yanagida & McQuistin (2026), *Analysing Internet Standards Data*, draft-irtf-rasprg-analysing-ietf-data-01

This active IRTF Research Group Internet-Draft (dated 2 November 2026; expires 6 May 2027) is particularly important for positioning and data governance. It provides a taxonomy of observable components of standards development, documents the role of Datatracker records, mailing lists, meeting records and GitHub, and discusses data-processing challenges, historical incompleteness, cross-source identifier resolution, NLP contextualisation, privacy and reproducibility. It explicitly notes that GitHub exposes commits, issues and comments, while warning that no single data source or metric gives a complete view.

This should be treated as **work in progress**, not a peer-reviewed paper, RFC or IETF-approved standard. It is not endorsed by the IETF and has no formal standing in the IETF standards process. Its presence makes a broad claim such as “computational analysis of IETF data has not been studied” indefensible. The project should instead specify its narrower contribution: an implemented and empirically evaluated task formulation for episode-level normative proposition evolution, with gold annotations, document-version alignment and claim-level evidence links.

- Datatracker: https://datatracker.ietf.org/doc/draft-irtf-rasprg-analysing-ietf-data/01/
- Current version dated 2 November 2026; version metadata and status are on the Datatracker page.

### Implications for this project

The draft identifies several methodological requirements that are adopted here:

- treat GitHub issues, comments, commits and documents as separate but linkable artefact types;
- preserve stable source identifiers and source timestamps across ingestion;
- distinguish observable record from inference about informal negotiation or influence;
- document historical missingness and the limits of public archives;
- process personal information proportionately and avoid profiling named contributors;
- provide reproducible data cleaning, normalisation and entity-linking steps.

The draft also notes that email threading, quoted text and evolving technical terminology make NLP contextualisation challenging. While the current first case uses GitHub and meeting minutes, any broader IETF corpus should add mailing-list threads and record their coverage explicitly.
