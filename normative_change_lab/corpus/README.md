# Corpus status

This directory contains nine structured HTTP Core episode dossiers and a broader candidate sampling frame.

- `episodes/HTTP-001` through `HTTP-009`: structured case bundles. These have passed a referential-integrity check; they are not all yet fully validated causal reconstructions.
- `register/candidate_episodes.csv`: inherited 14-PR shortlist.
- `register/additional_issue_leads.csv`: 15 issue leads, including potential controls and unresolved cases.
- `register/sampling_frame_v1.csv`: combined 48-record screening frame with provisional deduplication keys.

The screening frame is not the final corpus. Issue/PR references can overlap, and candidates with missing titles or unverified links must not be counted as independent episodes until resolved.

Run `python scripts/audit_corpus.py` for structural/referential checks and `python scripts/export_corpus.py` to compile the structured bundles into flat tables. Neither script evaluates whether a primary source semantically entails a claim.
