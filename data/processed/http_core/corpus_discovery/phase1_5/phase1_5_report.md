# HTTP Core candidate triage — Phase 1.5

- Generated: 2026-12-30T14:59:15.330002+00:00
- Input candidates: 433
- Net first-parent diffs with uppercase BCP 14 terms changed: 165
- Candidates with ancestry-only BCP 14 signal: 60
- Human screening batch: 60
- Git/diff errors or truncations: 0

## Review priority counts

- `exploratory`: 124
- `high`: 192
- `medium`: 117

## Evidence tier counts

- `ancestry_bcp14_signal_not_visible_in_net_diff`: 60
- `net_bcp14_text_signal`: 165
- `scope_or_semantic_retrieval_signal`: 208

## How the review batch was constructed

The batch is a screening aid, not the final research sample. It combines candidates with net uppercase BCP 14 text changes, candidates whose PR ancestry has keyword signals that do not appear in the net integration diff, non-keyword scope/semantic text signals, and a deterministic stratified audit sample.

## Highest-ranked candidates (first 20)

| Candidate | Date | PR | File(s) | Score | Evidence tier | Subject |
|---|---|---:|---|---:|---|---|
| PR153-MERGE-7e08fc47 | 2018-10-16 | 153 | draft-ietf-httpbis-cache-latest.xml, draft-ietf-httpbis-semantics-latest.xml | 15.0 | net_bcp14_text_signal | Merge pull request #153 from httpwg/mnot-139 |
| PR171-MERGE-ca96fe62 | 2018-12-02 | 171 | draft-ietf-httpbis-cache-latest.xml, draft-ietf-httpbis-semantics-latest.xml | 15.0 | net_bcp14_text_signal | Merge pull request #171 from httpwg/mnot-129 |
| PR177-MERGE-a929d5c8 | 2018-12-02 | 177 | draft-ietf-httpbis-cache-latest.xml, draft-ietf-httpbis-messaging-latest.xml, draft-ietf-httpbis-semantics-latest.xml | 15.0 | net_bcp14_text_signal | Merge pull request #177 from httpwg/mnot-42 |
| PR209-MERGE-e475f367 | 2019-03-28 | 209 | draft-ietf-httpbis-cache-latest.xml, draft-ietf-httpbis-messaging-latest.xml, draft-ietf-httpbis-semantics-latest.xml | 15.0 | net_bcp14_text_signal | Merge pull request #209 from httpwg/reschke-i164 |
| PR219-MERGE-9e53de1c | 2019-10-28 | 219 | draft-ietf-httpbis-messaging-latest.xml, draft-ietf-httpbis-semantics-latest.xml | 15.0 | net_bcp14_text_signal | Merge pull request #219 from httpwg/mnot-16 |
| PR222-MERGE-85935d9f | 2019-09-05 | 222 | draft-ietf-httpbis-messaging-latest.xml, draft-ietf-httpbis-semantics-latest.xml | 15.0 | net_bcp14_text_signal | Merge pull request #222 from httpwg/mnot-27 |
| PR241-MERGE-cd4b9f59 | 2020-02-03 | 241 | draft-ietf-httpbis-cache-latest.xml, draft-ietf-httpbis-semantics-latest.xml | 15.0 | net_bcp14_text_signal | Merge pull request #241 from httpwg/mnot-120 |
| PR249-MERGE-a5539800 | 2019-11-02 | 249 | draft-ietf-httpbis-messaging-latest.xml, draft-ietf-httpbis-semantics-latest.xml | 15.0 | net_bcp14_text_signal | Merge pull request #249 from httpwg/mnot-236 |
| PR283-MERGE-05aeac02 | 2020-02-03 | 283 | draft-ietf-httpbis-cache-latest.xml, draft-ietf-httpbis-messaging-latest.xml, draft-ietf-httpbis-semantics-latest.xml | 15.0 | net_bcp14_text_signal | Merge pull request #283 from httpwg/mnot-111 |
| PR316-MERGE-6b9f795f | 2020-04-28 | 316 | draft-ietf-httpbis-cache-latest.xml, draft-ietf-httpbis-messaging-latest.xml, draft-ietf-httpbis-semantics-latest.xml | 15.0 | net_bcp14_text_signal | Merge pull request #316 from httpwg/mnot-259 |
| PR322-MERGE-f2e0cbb2 | 2020-03-03 | 322 | draft-ietf-httpbis-cache-latest.xml, draft-ietf-httpbis-messaging-latest.xml, draft-ietf-httpbis-semantics-latest.xml | 15.0 | net_bcp14_text_signal | Merge pull request #322 from httpwg/reschke-i303 |
| PR343-MERGE-75a8b1c3 | 2020-04-28 | 343 | draft-ietf-httpbis-messaging-latest.xml, draft-ietf-httpbis-semantics-latest.xml | 15.0 | net_bcp14_text_signal | Merge pull request #343 from httpwg/mnot-59 |
| PR345-MERGE-5aae65ff | 2020-04-28 | 345 | draft-ietf-httpbis-cache-latest.xml, draft-ietf-httpbis-semantics-latest.xml | 15.0 | net_bcp14_text_signal | Merge pull request #345 from httpwg/mnot-334 |
| PR376-MERGE-99a79cf7 | 2020-06-03 | 376 | draft-ietf-httpbis-messaging-latest.xml, draft-ietf-httpbis-semantics-latest.xml | 15.0 | net_bcp14_text_signal | Merge pull request #376 from httpwg/reschke-273 |
| PR437-MERGE-5d9b94a7 | 2020-08-26 | 437 | draft-ietf-httpbis-messaging-latest.xml, draft-ietf-httpbis-semantics-latest.xml | 15.0 | net_bcp14_text_signal | Merge pull request #437 from httpwg/mnot-404 |
| PR479-MERGE-cb06e74a | 2020-10-27 | 479 | draft-ietf-httpbis-cache-latest.xml, draft-ietf-httpbis-semantics-latest.xml | 15.0 | net_bcp14_text_signal | Merge pull request #479 from httpwg/mnot-473 |
| PR671-MERGE-d5a12626 | 2021-01-12 | 671 | draft-ietf-httpbis-cache-latest.xml, draft-ietf-httpbis-semantics-latest.xml | 15.0 | net_bcp14_text_signal | Merge pull request #671 from httpwg/mnot-669 |
| PR768-MERGE-9f33245b | 2021-02-16 | 768 | draft-ietf-httpbis-messaging-latest.xml, draft-ietf-httpbis-semantics-latest.xml | 15.0 | net_bcp14_text_signal | Merge pull request #768 from httpwg/mnot-749 |
| PR803-MERGE-bb3c9629 | 2021-03-24 | 803 | draft-ietf-httpbis-cache-latest.xml, draft-ietf-httpbis-messaging-latest.xml, draft-ietf-httpbis-semantics-latest.xml | 15.0 | net_bcp14_text_signal | Merge pull request #803 from httpwg/reschke-287 |
| PR963-MERGE-25351834 | 2021-08-17 | 963 | draft-ietf-httpbis-cache-latest.xml, draft-ietf-httpbis-messaging-latest.xml, draft-ietf-httpbis-semantics-latest.xml | 15.0 | net_bcp14_text_signal | Merge pull request #963 from httpwg/mnot-958 |

## Interpretation cautions

1. A BCP 14 keyword change is not automatically a normative meaning change.
2. Normative meaning can change without a BCP 14 keyword changing, for example through actor, scope, condition, exception, target or explanatory-text changes.
3. First-parent diffs describe the net result at PR integration; they do not capture every intermediate proposal or review decision.
4. Candidate issue references are hints and require source verification.
5. Scores rank inspection priority only. They are not probabilities, model predictions or final inclusion decisions.
6. Review-batch selection is designed for efficient screening and is not a statistically representative sample of all PRs.
7. Human reviewers must inspect source discussions and specification text before assigning normative-change labels.

## Output files

- `candidate_triage.csv` — all candidates with derived retrieval features and scores.
- `review_batch.csv` — deterministic human screening batch.
- `not_in_review_batch.csv` — remaining candidates, not excluded from the corpus.
- `candidate_evidence.jsonl` — bounded changed-line evidence for relevant candidates.
- `selection_manifest.json` — script version, sampling rules and counts.
- `triage_errors.csv` — candidates with Git command errors or bounded-diff truncation.
- `phase1_5_report.md` — summary report.
