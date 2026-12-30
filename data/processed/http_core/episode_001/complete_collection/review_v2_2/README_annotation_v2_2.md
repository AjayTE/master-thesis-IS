# HTTP-EPISODE-001 — Annotation v2.2 package

This package freezes the next pilot annotation rules after reviewing the collaborative calibration and the second annotator's independent submission.

## Files

- `annotation_codebook_v2_2.md` — revised annotation definitions and protocol.
- `annotation_template_v2_2.csv` — blank annotation template with one starter row per text-bearing source record; duplicate rows when a source contains multiple atomic units.
- `adjudication_log_template_v2_2.csv` — template for recording unit alignment and disagreements after independent submissions.
- `research_status_and_writing_plan.md` — current project position and recommended next stages.

## Important handling rule

Do not overwrite or edit the original v2/v2.1 calibration files or the second annotator's submitted CSV. Preserve those as immutable pilot artifacts. New annotations under v2.2 should be stored separately and labelled with annotator ID and annotation mode.

## Recommended next exercise

1. Review and freeze codebook v2.2.
2. Select a fresh sample from the 44 text-bearing records not included in the 12-record calibration set.
3. Have two human annotators independently annotate that same fresh sample, without seeing each other's output or LLM suggestions for those records.
4. Preserve both submissions, align units, compare labels, and adjudicate only after both submissions are frozen.
5. Calculate agreement statistics only for aligned units and suitable categorical variables; report the small sample limitation.

The current 12-record comparison is useful for codebook development. Because the first set was co-developed with LLM assistance, it is not a clean two-human independent reliability sample.
