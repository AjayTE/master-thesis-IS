# Reading Notes — LEDA (Karan et al., 2023)

**Reference:** Karan, V. M., Khare, P., Shekhar, R., McQuistin, S., Castro, I., Tyson, G., Perkins, C., Healey, P. G. T., & Purver, M. (2023). LEDA: A Large-Organization Email-Based Decision-Dialogue-Act Analysis Dataset. *Findings of ACL 2023*, 6080–6089. https://doi.org/10.18653/v1/2023.findings-acl.378

## Objective

Develop a dialogue-act taxonomy and annotated IETF email dataset for studying communication and decision-making in a large distributed organisation.

## Dataset

The paper reports 8,230 annotated text segments, 2,196 messages and 363 authors across four selected Internet-Draft discussion histories. Seven annotators with linguistic backgrounds participated. Messages were segmented into normal text, quoted content and signatures.

## Annotation

The final taxonomy includes Information Providing, Information Seeking and Social categories, with eleven more specific dialogue-act labels. Several labels show substantially different agreement levels, illustrating the difficulty of annotating technical conversation.

## Model

The authors use BERT representations followed by a bidirectional LSTM for sequence-aware classification, comparing standard and domain-adapted BERT.

## Relevance

LEDA informs email segmentation, quote handling, discussion-thread reconstruction and annotation design.

## Difference from our research

Our primary unit is a technical issue episode, not an individual dialogue-act segment. Our task is to connect discussions with subsequent document changes.

## Caution

Verify the exact taxonomy, metrics, agreement statistics and model configuration directly from the paper before quoting these details in the final thesis.
