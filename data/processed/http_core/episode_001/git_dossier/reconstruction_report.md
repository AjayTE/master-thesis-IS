# HTTP-EPISODE-001 — Local Git reconstruction dossier

- Repository: `C:\Users\ajayv\Desktop\promov apps\thesis\data\raw\github\http-core\repo`
- HEAD: `bde37f634681bd5462568b73aa722af9c9a3ef5e`
- Target file: `draft-ietf-httpbis-semantics-latest.xml`
- Date window: 2019-09-01 to before 2020-02-11
- Commits touching target file in window: 250
- Selected commits: 16

> This report is generated from the local Git repository. It does not include GitHub issue comments, PR review comments, or mailing-list messages.
> Commit dates are repository metadata; they should not be conflated with issue creation dates or PR merge timestamps.

## Selected commit chronology

| Author date | Commit | Author | Subject | Target XML patch |
|---|---|---|---|---|
| 2019-09-03T17:50:44+10:00 | `11a5c88a` | Mark Nottingham | Senders SHOULD NOT generate a GET body | 11a5c88a2eff_Senders_SHOULD_NOT_generate_a_GET_body.patch |
| 2019-09-03T17:52:40+10:00 | `b88a2bdd` | Mark Nottingham | Modify DELETE body language | b88a2bdd15b1_Modify_DELETE_body_language.patch |
| 2019-09-03T17:54:34+10:00 | `e5fbb43d` | Mark Nottingham | Add change notes, fixes #202 | e5fbb43d40de_Add_change_notes_fixes_202.patch |
| 2019-09-04T14:22:28+10:00 | `2ec16df9` | Mark Nottingham | Tweak GET language; update DELETE to match it. | 2ec16df930c2_Tweak_GET_language_update_DELETE_to_match_it.patch |
| 2019-09-04T14:24:33+10:00 | `306b2965` | Mark Nottingham | Merge branch 'master' of github.com:httpwg/http-core into mnot-202 | 306b2965b32a_Merge_branch_master_of_github.com_httpwg_http-core_into_mnot-202.patch |
| 2019-09-30T12:20:35+01:00 | `e7184b0e` | Julian Reschke | Merge branch 'master' into mnot-202 | e7184b0e1d84_Merge_branch_master_into_mnot-202.patch |
| 2019-09-30T12:22:48+01:00 | `b537743e` | Julian Reschke | Remove changes for DELETE (#202) | b537743e01b7_Remove_changes_for_DELETE_202.patch |
| 2019-09-30T16:04:20+10:00 | `3685a0bd` | Mark Nottingham | Add change note from 7231. | 3685a0bd5ddc_Add_change_note_from_7231.patch |
| 2019-11-02T16:12:53-07:00 | `95875488` | Roy T. Fielding | Merge branch 'master' into mnot-202 | 95875488cb81_Merge_branch_master_into_mnot-202.patch |
| 2019-11-02T16:53:32-07:00 | `e8efc4d5` | Roy T. Fielding | mention caches and a few other things instead of adding that senders of a payload on a GET request shall be piked and roasted over a blast furnace | e8efc4d5cc44_mention_caches_and_a_few_other_things_instead_of_adding_that_send.patch |
| 2019-11-02T18:03:22-07:00 | `1ebd64fe` | Roy T. Fielding | Merge branch 'master' into mnot-202 | 1ebd64fee99b_Merge_branch_master_into_mnot-202.patch |
| 2019-11-02T18:08:21-07:00 | `f34f6774` | Roy T. Fielding | Merge pull request #250 from httpwg/mnot-202 | f34f6774ea79_Merge_pull_request_250_from_httpwg_mnot-202.patch |
| 2019-11-04T13:56:41+01:00 | `e44eea2d` | Julian Reschke | draft 06 | e44eea2d563c_draft_06.patch |
| 2020-02-03T17:22:05+01:00 | `bfc79b8d` | Mark Nottingham | Clarify that request bodies on DELETE are not interoperable | bfc79b8d80a6_Clarify_that_request_bodies_on_DELETE_are_not_interoperable.patch |
| 2020-02-03T17:25:56+01:00 | `09a5aae2` | Mark Nottingham | Separate "sameness" text from requirement for GET body | 09a5aae2b4d4_Separate_sameness_text_from_requirement_for_GET_body.patch |
| 2020-02-04T11:14:38+01:00 | `45a9f59a` | Mark Nottingham | Merge pull request #300 from httpwg/mnot-258 | 45a9f59a83c8_Merge_pull_request_300_from_httpwg_mnot-258.patch |

## Known commit checks

- `11a5c88a` — Initial GET SHOULD NOT proposal: FOUND — `11a5c88a2effa67737fe766e97b5c7d3ce32ea38`
- `b88a2bdd` — Initial DELETE Content-Type proposal: FOUND — `b88a2bdd15b115c6a8501059932744daf9750c41`
- `e5fbb43d` — Change notes and issue reference: FOUND — `e5fbb43d40de0a615002172c8d712af116c4e949`
- `2ec16df9` — GET wording revised; DELETE wording aligned: FOUND — `2ec16df930c25d1529f30f0ac855acccb87947c7`
- `3685a0bd` — Change note added during PR development: FOUND — `3685a0bd5ddccd32bcca88e1ad7d8b039cd4ae5c`
- `b537743e` — DELETE recommendation removed from PR #250: FOUND — `b537743e01b763288176050d9f4d0fa9fa3d4828`
- `e8efc4d5` — Further GET wording refinement: FOUND — `e8efc4d5cc44ddbf820afda1136d795bde58067a`
- `f34f6774` — Merge PR #250 (GET branch): FOUND — `f34f6774ea79b04ece75fdaeb8f5246371ad0729`
- `bfc79b8d` — Substantive DELETE change for issue #258: FOUND — `bfc79b8d80a641c053cfa478d7e0266c1091b4a3`
- `45a9f59a` — Merge PR #300 (DELETE branch): FOUND — `45a9f59a83c85490e913e07793524c1cd7f9c266`

## Missing known commit prefixes

None

## Interpretation cautions

1. A commit message that mentions an issue is explicit documentary evidence of a reference, but not a complete account of the technical discussion.
2. A textual diff shows what changed, not necessarily why the change was accepted.
3. Issue closure, PR merge and publication are distinct events.
4. The full episode still requires issue comments, PR reviews, meeting minutes and draft snapshots to be joined and checked.

## Output files

- `commit_inventory.json`: structured commit metadata and repository details.
- `commit_inventory.csv`: spreadsheet-friendly chronology.
- `patches/`: target-file diffs for selected commits.
- `reconstruction_report.md`: this human-readable report.
