# Four-case discourse annotation cross-case analysis

**Analysis ID:** `DISCOURSE-ANNOTATION-CROSS-CASE-V1`

This experiment combines the frozen original A/B first-pass submissions for HTTP-007 (41 units), HTTP-006 (16), HTTP-004 (20) and HTTP-010 (37), for 114 paired contributions.

Files:
- `summary.json`: per-case and pooled raw agreement, Cohen's kappa, macro episode means, target-span counts, schema-invalid relation counts, and adjudicated-reference label distributions.
- `disagreement_inventory_v1.jsonl`: 98 units with at least one first-pass field or target-span disagreement. Each row retains the A/B labels and the separate researcher-approved reference labels; source text is not duplicated and can be retrieved through the episode's annotation ID/source map.
- `inputs_manifest_v1.json`: source paths and immutable Git blob SHAs for all A/B and adjudicated inputs, plus the frozen episode-specific agreement-report SHAs.

To regenerate from the repository root:

```bash
python normative_change_lab/scripts/analyze_discourse_annotation_agreement.py
```

The runner uses only the Python standard library. It does not alter source submissions. Categorical fields use nominal Cohen's kappa; confidence uses linear-weighted kappa with low < medium < high. Blank secondary-move labels remain an explicit category. The raw `clarifies` values in `relation_to_change` are retained in the primary statistic; the schema-valid paired subset is supplementary.

The adjudicated data are researcher-led, AI-assisted references, not an independent third-annotator pass or an independently produced gold standard. The sample is purposive and limited to one IETF working group. Results are descriptive and must be read with the episode-specific metrics.
