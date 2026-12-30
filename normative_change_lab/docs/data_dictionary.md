# Data dictionary

## Episode record

| Field | Type | Meaning |
|---|---|---|
| episode_id | string | Stable identifier, e.g. `HTTP-001` |
| repo | string | Source repository |
| candidate_pr | string/int | Candidate pull request identifier, if applicable |
| related_issue_ids | list | Issue identifiers associated with the episode |
| title | string | Short topic label |
| topic | string | Technical area |
| candidate_stratum | enum | `modal_delta`, `semantic_nonmodal`, `boundary`, `control`, `unresolved`, `unknown` |
| screening_status | enum | `provisional`, `source_verified`, `included`, `excluded`, `needs_split` |
| evidence_coverage | enum | `discussion_and_diff`, `discussion_only`, `diff_only`, `partial`, `unknown` |
| final_class | enum | `normative_change`, `clarification`, `editorial`, `no_change`, `unresolved`, `unknown` |
| confidence | float | Analyst confidence in classification, not probability unless calibrated |
| provenance | enum | `web_primary_source`, `local_primary_source`, `inherited_prior_session`, `analyst_inference` |

## Evidence record (JSONL)

`evidence_id`, `episode_id`, `source_type`, `source_id`, `url`, `date`, `author`, `attributed_actor`, `text`, `evidence_status`, `claim_supported`, `notes`.

`evidence_status` must be one of `primary_source_viewed`, `inherited_prior_session`, `secondary_source`, `not_yet_verified`.

## Annotation unit

`annotation_id`, `episode_id`, `source_evidence_id`, `span_start`, `span_end`, `text`, `discourse_function`, `stance_target`, `stance`, `actor`, `actor_role`, `is_normative_candidate`, `modal_surface`, `modal_normalized`, `action`, `object`, `scope`, `condition`, `polarity`, `change_dimension`, `temporal_status`, `rationale_type`, `confidence`, `annotator_id`, `adjudicated_label`, `adjudication_note`.

## Prediction evaluation JSON

```json
{
  "classification": {
    "gold": ["proposal", "objection"],
    "predicted": ["proposal", "support"]
  },
  "evidence_links": {
    "gold": ["E001", "E004"],
    "predicted": ["E001", "E005"]
  }
}
```
