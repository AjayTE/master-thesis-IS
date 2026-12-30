# HTTP-EPISODE-001 — Collection audit

- Normalized records read: 127
- Manifest record count: 127
- Text-bearing records prepared for review: 56
- Timeline events exported: 58
- PR target-file commit rows: 9
- PR commit records in discussion collection: 13

## Record counts by type

| Record type | Count |
|---|---:|
| `issue` | 2 |
| `issue_comment` | 26 |
| `issue_timeline_event` | 58 |
| `pr_comment` | 11 |
| `pr_commit` | 13 |
| `pr_review` | 11 |
| `pr_review_comment` | 4 |
| `pull_request` | 2 |

## PR target-file commit coverage

| PR | Target-file commits |
|---|---:|
| #250 | 7 |
| #300 | 2 |

- Target-file commit SHAs absent from PR commit metadata: 0
- Patch files declared but missing on disk: 0

> **File-level audit:** all PR target-file commit SHAs are present in PR commit metadata, and all declared patch files exist. This does not prove that the API collection is semantically complete.