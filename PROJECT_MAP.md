# NormTrace project map

This map establishes one canonical computational research package while preserving the original collection and research history.

## Canonical home

**All new reusable NLP/LLM pipeline implementation belongs in `normative_change_lab/src/normtrace/`.** Its public CLI tools belong in `normative_change_lab/scripts/`; tests belong in `normative_change_lab/tests/`; architecture/schema/operational documentation belongs in `normative_change_lab/docs/`; research protocol, implementation and experiment records belong in `normative_change_lab/research/` and `normative_change_lab/experiments/`.

Do not start a parallel implementation under root `src/retrieval`, `src/traceability`, `src/evaluation` or `src/preprocessing`. Those root directories are legacy scaffolding/prototypes. Reusable new work should go into the canonical NormTrace package.

## Directory map

| Location | Canonical purpose | Stewardship |
|---|---|---|
| `normative_change_lab/src/normtrace/` | Source adapters, provenance, episode data, retrieval, normative extraction, graphs, pipeline and evaluation | Active implementation |
| `normative_change_lab/scripts/` | Stable command-line entry points for ingestion, auditing, retrieval, extraction and pipeline runs | Active tools |
| `normative_change_lab/tests/` | Unit and integration tests for the canonical package | Active tests |
| `normative_change_lab/corpus/episodes/` | Structured episode bundles: episode metadata, claims, curated evidence and changes | Reference corpus; preserve original records |
| `normative_change_lab/corpus/prospects/` | Candidate/prospect evidence pending screening | Unvalidated candidates |
| `normative_change_lab/annotation/` | Codebooks, templates, annotation batches and adjudication protocols | Human reference workflow |
| `normative_change_lab/experiments/` | Experiment design and run log | Pre-results design until runs exist |
| `normative_change_lab/results/` | Corpus audits and derived outputs; per-run products go under `runs/` | Generated; never overwrite source/reference |
| `normative_change_lab/docs/` | Architecture, schema decisions, data contracts and methods documentation | Versioned design record |
| `normative_change_lab/research/` | Implementation roadmap, implementation log and project research notes | Active research record |
| `data/processed/http_core/` | Frozen discovery inventories, normalized discussion collections, review packets and Git patches; complete discussion+patch snapshots now exist for HTTP-001 and HTTP-002 | Preserve as source snapshots |
| `research/` | Foundational literature, research specification, Phase 1/2 records and protocol history | Preserve; cross-link to lab |
| `configs/` | Corpus and run configurations | Shared configuration |
| `prompts/` | Versioned prompts, before model execution | Active prompt library |
| `http-core.bundle` | Git history archive | Immutable input |
| `src/`, root `scripts/`, root `tests/` | First-generation collection/discovery/reconstruction tooling and compatibility tests | Legacy acquisition layer; maintain only where still required |
| `thesis/` | Thesis writing workspace | Writing after empirical core |
| `notebooks/` | Exploratory analysis only; promote reusable code into NormTrace | Exploratory |

## Canonical episode bundle

Each episode directory uses the existing additive bundle contract:

- `episode.json`: scope, sampling, episode identity and provenance summary.
- `claims.json`: historical/interpretive claims, not atomic discourse annotations.
- `evidence.jsonl`: researcher-curated source excerpts/locators and verification status.
- `changes.json`: historical/documentary or candidate requirement transitions.

New collections such as `source_records.jsonl`, `git_document_changes.jsonl` (run-level patch records), `annotations.jsonl`, `normative_propositions.jsonl`, `relationships.jsonl` and `predictions/` are separate, versioned objects. Do not overload existing claims or evidence to represent them. See `normative_change_lab/docs/schema_crosswalk_v1.md`.

## Data lifecycle

```
immutable source collections
        ↓
normalized source records
        ↓
curated evidence + explicit provenance links
        ↓
independent human annotations / adjudicated references
        ↓
normative propositions + temporal change alignment
        ↓
reproducible discussion+document-history baseline and LLM/hybrid predictions
        ↓
episode-held-out evaluation, ablations and robustness analysis
```

Human reference labels and model predictions must never share storage fields or overwrite one another. Each pipeline transformation records input/output hashes and software revision.

## Retention and deletion policy

The permission to restructure the repository is not a reason to destroy provenance. Keep original source snapshots, inherited annotation files, decision logs and prior research documents. When a file is superseded, mark it as legacy or archive it with a pointer rather than deleting it unless it is an accidental generated duplicate with a verified replacement.

