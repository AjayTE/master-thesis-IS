# Project map: where everything goes

This file is the quick guide to the repository. You do not need to decide where downloaded files belong; the scripts use the paths below by default.

| Folder / file | What belongs here | Who/what creates it |
|---|---|---|
| `research/` | Research specification, literature review, decisions, research log, phase summaries | Written collaboratively during the project |
| `configs/` | Case-study and experiment configuration | Maintained by us |
| `data/raw/` | Original, unmodified API responses, mailing-list exports and draft files | Ingestion scripts; do not edit manually |
| `data/interim/` | Parsed intermediate records, thread reconstruction, normalised text | Preprocessing scripts |
| `data/processed/` | Clean corpus, document diffs, prepared model inputs | Preprocessing and packet-building scripts |
| `data/pilot/` | Pilot source manifest and packet templates | Maintained by us |
| `data/annotations/` | Annotation guidelines and annotator work files | Human annotation |
| `data/reference/` | Manually verified reference episode records | Researcher-maintained; keep separate from model outputs |
| `data/benchmark/` | Frozen benchmark splits and annotation exports | Created after annotation is complete |
| `prompts/` | Versioned model prompts | Maintained by us |
| `src/ingestion/` | API clients and raw data download scripts | Python source code |
| `src/preprocessing/` | Email parsing, cleaning, thread reconstruction and document diffs | Python source code |
| `src/schemas/` | Pydantic data models and validation rules | Python source code |
| `src/experiments/` | Experiment packet construction and run orchestration | Python source code |
| `src/retrieval/` | BM25, embedding and hybrid retrieval implementations | Python source code |
| `src/traceability/` | Episode reconstruction and relationship linking | Python source code |
| `src/evaluation/` | Metrics, error analysis and evaluation utilities | Python source code |
| `tests/` | Automated tests | pytest |
| `experiments/runs/` | Per-run metadata, model outputs and logs | Experiment runner; do not mix with reference annotations |
| `results/tables/` | Exported result tables | Evaluation scripts |
| `results/figures/` | Charts and figures for analysis/thesis | Analysis scripts |
| `notebooks/` | Exploratory analysis only; reusable logic belongs in `src/` | Researcher |
| `thesis/` | LaTeX source, BibTeX and compiled thesis files | Researcher / Overleaf |
| `scripts/` | Small command-line utilities, e.g. validation | Python source code |

## Important data distinction

- **Raw:** exactly what the source returned or what the source document contained.
- **Interim/processed:** transformed versions created by our code.
- **Reference:** manually checked interpretation, with exact evidence locations.
- **Model output:** generated predictions. Never overwrite reference data with model output.

## How to merge this package into an existing repository

The ZIP contains a complete folder named `from_discussion_to_draft_full/`. Extract it, then copy the *contents* of that folder into the root of your existing Git repository. Windows may ask whether to merge folders: choose merge. If asked to replace a file, keep your newer file if it contains work you have added; otherwise use the supplied version. Your existing Overleaf template should be kept in `thesis/` and not replaced.
