# Research questions and hypotheses

## RQ1 — Evidence retrieval
How well do lexical, metadata-aware and hybrid retrieval methods identify the source records needed to reconstruct a normative-change episode?

**H1 (exploratory):** source metadata and links among issues, PRs and commits improve recall over BM25 alone, especially when wording differs between discussion and specification text.

## RQ2 — Normative proposition extraction
How accurately can rule-based and LLM-assisted methods identify normative propositions and recover actor, modal force, action, object, scope and conditions from heterogeneous standards-development records?

**H2 (exploratory):** LLM-assisted extraction may improve recall of non-canonical and context-dependent propositions over keyword rules, but may increase unsupported inference and attribution errors.

## RQ3 — Requirement evolution reconstruction
How accurately can systems align discussion propositions with document revisions and classify changes in normative force, actor, action, object, scope and conditions?

**H3 (exploratory):** combining discussion evidence with versioned specification diffs will outperform text-diff or keyword-diff baselines on change attribution and scope/condition changes.

## RQ4 — Evidence-grounded reconstruction
To what extent can a system produce a temporally coherent reconstruction whose individual claims are supported by traceable source spans?

**H4 (exploratory):** explicit claim-to-span verification and contradiction retrieval will reduce unsupported historical claims relative to unconstrained LLM summarisation.

## RQ5 — Robustness and transfer
How stable are extraction and reconstruction results across episodes, years, technical topics and types of normative change?

**H5 (exploratory):** systems will perform less reliably on semantic changes without uppercase BCP 14 edits, broad/multi-issue episodes, and unresolved or contradictory discussions than on direct modal substitutions.

Hypotheses are preregistered as testable expectations, not claims. The baseline and evaluation protocol should be frozen before final held-out evaluation.
