# HTTP-EPISODE-001 — Annotation v2 packet

This packet introduces atomic-discourse-unit annotation for the first HTTP Core case study.

## Files

- `annotation_template_v2.xlsx`: workbook with instructions, 56 starter rows, dropdowns and codebook.
- `annotation_template_v2.csv`: portable CSV version of the same starter rows.
- `calibration_sample_v2.csv`: the 12 selected calibration records with selection rationale.
- `annotation_codebook_v2.md`: full annotation rules and label definitions.

## How to use

1. Keep the original `annotation_template.csv` and original source collection unchanged.
2. Open `annotation_template_v2.xlsx`.
3. Start with rows marked `Yes` in `calibration_sample`.
4. Each starter row is one placeholder unit. If a source contains multiple distinct discourse acts, duplicate the row and increment `unit_id` (for example `D001-U02`).
5. Fill `source_span_text` with the exact source excerpt. Do not edit the prefilled source metadata or `source_text`.
6. Use the dropdown labels where available. For multiple rationale labels, separate them with semicolons.
7. Leave unsupported fields blank. Do not infer consensus from issue closure, PR merge, or a participant's report alone.

## Important

The 12-record calibration subset is purposive and designed to test the codebook across difficult cases. It is not a representative sample and should not be used to estimate prevalence.
