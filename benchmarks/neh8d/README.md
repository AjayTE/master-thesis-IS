# NEH-8D benchmark — integrated source package

This is the benchmark subproject used by NormTrace-Evo. Its source package is stored as a compact XZ archive split into ordered binary parts in `release/`; the unpack script verifies the SHA-256 digest before extraction.

## Restore source

From the repository root:

```bash
python scripts/unpack_neh8d_source.py
cd benchmarks/neh8d/package
python -m pip install -e ".[dev]"
PYTHONPATH=src pytest -q
```

The unpack script joins `source_bundle.tar.xz.part00` through `part07`, checks that the reconstructed archive is exactly 36,356 bytes with SHA-256 `aa0a2ee4b4948df387a46320784c4bf5158fb93b46199eb972e85621cf4008bd`, then safely extracts the source, tests, docs, prompt, schema, examples and paper draft under `benchmarks/neh8d/package/`.

## Rebuild or audit the data

The complete NEH-8D v2.0.0 dataset is supplied as a companion data release. Its ZIP is 6,122,968 bytes with SHA-256 `4e175794cf69b0ea79cd7be8c451011a5f18f9af1a9e0fb573f2efb4c4062605`.

The dataset can also be regenerated deterministically from the included generator:

```bash
cd benchmarks/neh8d/package
PYTHONPATH=src python -m normative_evolution.generate \
  --episodes 1200 --seed 20270102 --out ./rebuild
```

Use a new output directory; do not overwrite the frozen v2.0.0 release.

After restoring the dataset under the package root (or after generation), run:

```bash
python -m normative_evolution.audit --root .
python -m normative_evolution.graph --root .
python -m normative_evolution.experiment --root .
python -m normative_evolution.retrieval_global --root .
```

## Current benchmark inventory

- 1,200 histories
- 4,800 proposition families
- 19,200 discussion threads
- 83,200 messages
- 19,200 revision events
- 19,200 proposition-version records
- 19,200 ground-truth discussion-to-revision links
- eight domains and twelve semantic transition classes

The package includes the generator, NLP baselines, global and within-history retrieval, graph construction, audit, LLM reconstruction contract and provider runner, tests, result CSV/JSON files, figures and working-paper draft.

## Model execution status

The provider-compatible LLM runner is implemented and dry-run tested. The current published numbers in the package are from executed NLP baselines. No live external LLM inference result is included.

See [the fixed research plan](../../docs/RESEARCH_PLAN_v1.md) for the frozen sequence of experiments.
