# HTTP Core corpus discovery — Phase 1 report

- Repository: `C:\Users\ajayv\Desktop\promov apps\thesis\data\raw\github\http-core\repo`
- HEAD: `bde37f634681bd5462568b73aa722af9c9a3ef5e`
- Generated at UTC: `2026-12-30T14:47:11.961085+00:00`
- Discovery script version: `1.1.0`

## Inventory summary

- Commits affecting any XML file: **5227**
- Commits affecting likely HTTPbis specification XML (`draft-ietf-httpbis-*.xml`): **3025**
- XML paths observed historically: **856**
- PR integration merge candidates: **433**
- PR candidates with net specification-XML changes: **433**
- Specification commits with a possible BCP 14 keyword-change signal: **852**
- Issue-linked commit references requiring review: **773**

## Specification commit types (heuristic)

- `content_change`: 2131
- `documentation_change`: 60
- `draft_snapshot`: 15
- `other_merge`: 1
- `pr_integration_merge`: 433
- `upstream_sync_merge`: 385

## Interpretation cautions

1. This is a local Git-history census, not a complete record of standards deliberation.
2. The `draft-ietf-httpbis-*.xml` filename rule is a discovery heuristic. Review `xml_file_inventory.csv` for other potentially relevant XML source files.
3. PR merge candidates are identified from merge subjects/URLs and first-parent tree differences. Non-merge and squash-merge PRs may require separate discovery from commit references and GitHub metadata.
4. Issue numbers extracted from generic `#N` patterns are candidate references, not verified issue links.
5. BCP 14 keyword-change signals are identified with Git's native -G search. They are retrieval signals only and do not determine whether normative meaning changed.
6. Full textual patches are deliberately not generated during this broad census. They are deferred until an episode is shortlisted, avoiding expensive full diffs for large merge commits.
7. A merge's first-parent file list captures the net tree change at integration, not every intermediate proposal or review decision.
8. Do not equate PR approval/merge, issue closure, a participant's report of meeting sentiment, or formal working-group consensus.

## Output files

- `xml_commit_inventory.csv` — commits that changed XML files, including likely specification XML.
- `xml_file_inventory.csv` — XML paths and history coverage.
- `pr_episode_candidates.csv` — PR integration merge candidates and issue-reference hints.
- `issue_linked_commit_candidates.csv` — commits with issue-number references in messages.
- `corpus_discovery.json` — machine-readable summary and source inventory.
- `phase1_discovery_report.md` — this report.

## Review guidance

Start with `pr_episode_candidates.csv`, prioritizing rows with non-empty `changed_spec_files_net_merge`. Then inspect issue references and diffs before declaring an eligible episode. The script does not automatically select the final evaluation sample.
