# Annotation workflow

1. Freeze a packet version and source excerpts before annotators begin.
2. Give both annotators identical source context and codebook version, but separate copies of the annotation CSV.
3. Annotators work independently; no discussion or model-provided suggested labels during this phase.
4. Return both completed CSVs together.
5. The analysis compares unitisation separately from label agreement. Once units are matched, compute field-level agreement and confusion matrices.
6. Preserve original labels and create separate adjudicated fields; never overwrite annotator decisions.

The 50-unit packet will be prepared as a single batch after multi-episode cases are source-verified. The current CSV is the schema/template only, not a fabricated annotation set.
