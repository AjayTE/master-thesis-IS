# From Discussion to Draft

**Working title:** *Reconstructing Technical Issue Evolution in Internet Standards Development: An Evidence-Grounded LLM Framework*

This repository contains the research documentation, data-acquisition code, schemas, prompts, experiment scaffolding and thesis workspace for the project.

## Start here

1. Read [`PROJECT_MAP.md`](PROJECT_MAP.md) to understand where everything belongs.
2. Read [`research/research_specification_v0.2.md`](research/research_specification_v0.2.md) for the current research design.
3. Read [`research/phase1_summary.md`](research/phase1_summary.md) for the literature-review synthesis.
4. Read [`research/phase2_dataset_inventory.md`](research/phase2_dataset_inventory.md) for the candidate data sources.
5. Follow [`research/phase2_next_steps.md`](research/phase2_next_steps.md) before running downloads.

## Current status

- Phase 0: preliminary research specification drafted (v0.2).
- Phase 1: initial literature review and research-gap assessment completed provisionally.
- Phase 2: source inventory and preliminary HTTP Core issue episode reconstructed from previously inspected public records.
- Raw source acquisition: **not yet completed**. The `data/raw/` folders contain only README placeholders.
- LLM inference: **not yet run**. Prompts and packet-building scaffolding are present, but no model outputs or benchmark scores are included.

Do not treat the preliminary manual reconstruction as a gold-standard benchmark. It must be checked against complete raw source records and precise evidence excerpts before evaluation.

## Environment setup

Python 3.10 or later is recommended.

### Windows PowerShell

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pytest -q
```

### Windows Command Prompt

```cmd
py -m venv .venv
.venv\Scripts\activate.bat
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pytest -q
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pytest -q
```

## Data acquisition

From the repository root:

```bash
python -m src.ingestion.github_http_core
python -m src.ingestion.ietf_documents
python -m src.ingestion.hash_manifest data/raw
```

The GitHub downloader supports an optional `GITHUB_TOKEN` environment variable. A token increases the API rate limit. Never put a token in source code or commit it to Git.

Windows PowerShell example:

```powershell
$env:GITHUB_TOKEN = "YOUR_TOKEN"
python -m src.ingestion.github_http_core
```

The GitHub downloader has bounded retries for HTTP 429 and rate-limit 403 responses. If GitHub asks the client to wait longer than the configured maximum, it stops with a clear message rather than retrying aggressively. You can rerun after the indicated wait; already downloaded files are not guaranteed to be skipped, so inspect the output directory before repeating a full collection.

## Validation and experimental packets

Validate an episode JSON file:

```bash
python scripts/validate_output.py data/reference/episode_001_reference_template.json
```

The reference template is deliberately incomplete and may not validate until source and evidence records have been populated.

Build the two experiment packets only after the source packet contains the acquired original text and is marked `content_acquired` or `content_verified`:

```bash
python -m src.experiments.build_packets data/pilot/acquired_source_packet.json --out data/processed/experiment_packets
```

The packet builder refuses summary-only inputs. Review the masked packet manually before model inference because automatic masking can accidentally remove relevant context or miss unusual references.

## Research principles

- Keep raw source files unchanged.
- Separate source records, processed data, human annotations, model inputs and model outputs.
- Preserve source URLs, identifiers, timestamps and checksums.
- Never use researcher-written summaries as verbatim source evidence.
- Do not equate issue closure or PR merge with consensus or causation.
- Record model/provider/version, prompt version, input hash, output hash and run configuration.
- Treat a single issue episode as a pipeline demonstration, not a statistically meaningful evaluation.

## Licence and source terms

This research code is provided for personal research use unless a licence is added by the project owner. Third-party source data remains subject to its own terms, licences and attribution requirements. Public availability does not automatically grant unrestricted reuse of every record or attachment.
