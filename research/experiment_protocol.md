# Experiment Protocol — HTTP Core Pilot

## Objective

Prepare a controlled comparison between evidence-rich extraction and relationship-masked reconstruction of technical issue episodes.

## Conditions

- **A: Evidence-rich.** Original source content and explicit cross-record relationship metadata are available. This is an information-rich baseline, not the primary inference condition.
- **B: Relationship-masked.** Original content and chronology remain, while direct issue/PR cross-references, parent-child fields and identifier-bearing URLs are removed or neutralised.

## Critical data requirement

Both conditions must use acquired original source text, structured API fields and document contents. Researcher-written summaries must not be substituted for source content. The packet builder refuses to run while source content is missing or not marked acquired.

## Reference annotations

Human reference records must be stored separately from model inputs and outputs. Every reference relationship must cite a source ID and precise locator. Verbatim excerpts must be copied exactly. Reference annotations must distinguish explicit, documented and inferred relationships.

## Leakage controls

- Do not provide the model with the reference relationship table.
- Mask direct issue/PR references in Condition B, including references in prose and URLs.
- Preserve neutral source IDs, chronology and substantive content.
- Do not split messages from the same episode across train/test partitions.
- Restrict candidate revisions to documents available after the issue arose.
- Keep explicit-link metadata for reference construction but do not expose it to Condition B.
- Check whether masking removes substantive text; maintain a masking audit.

## Required run metadata

Record provider, exact model ID/version, run date, temperature, token limits, prompt version/hash, input packet hash, output hash, errors, retries, cost and wall-clock time where available.

## Interpretation

Condition A measures performance with explicit documentary links available. Condition B measures reconstruction when direct link shortcuts are withheld. Scores from the two conditions must be reported separately. A single episode is a pipeline demonstration, not a statistically meaningful benchmark.
