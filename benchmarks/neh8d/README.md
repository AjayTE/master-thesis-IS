# NEH-8D benchmark — integrated source package

This is the benchmark subproject used by NormTrace-Evo. Its reproducible source package is stored as a compact XZ archive split into ordered binary parts in `release/`; the unpack script verifies the SHA-256 digest before extraction.

## Restore source

From the repository root:

```bash
python scripts/unpack_neh8d_source.py
cd benchmarks/neh8d/package
python -m pip install -e ".[dev]"
PYTHONPATH=src pytest -q
```

The unpack script joins `source_bundle.tar.xz.part00` through `part07`, checks that the reconstructed archive is exactly 36,356 bytes with SHA-256 `aa0a2ee4b4948df387a46320784c4bf5158fb93b46199eb972e85621cf4008bd`, then safely extracts the source, tests, docs, prompt, schema, examples and paper draft under `benchmarks/neh8d/package/`.

## Rebuild the benchmark

The included generator creates a fresh v2.0.0-equivalent corpus deterministically:

```bash
cd benchmarks/neh8d/package
PYTHONPATH=src python -m normative_evolution.generate \
  --episodes 1200 --seed 20270102 --out ./rebuild
python -m normative_evolution.audit --root ./rebuild
python -m normative_evolution.graph --root ./rebuild
python -m normative_evolution.experiment --root ./rebuild
python -m normative_evolution.retrieval_global --root ./rebuild
```

The command writes to `./rebuild`; it does not overwrite the frozen release.

## Use the pre-generated data release

The complete NEH-8D v2.0.0 raw-data ZIP is distributed separately. It is 6,122,968 bytes, SHA-256 `4e175794cf69b0ea79cd7be8c451011a5f18f9af1a9e0fb573f2efb4c4062605`. It expands under a top-level `normative_evolution_lab/` directory. To place the raw tables where the commands expect them:

```bash
unzip /path/to/NEH-8D_v2.0.0_data.zip -d ./data_release
cp -R ./data_release/normative_evolution_lab/data ./data
python -m normative_evolution.audit --root .
python -m normative_evolution.graph --root .
python -m normative_evolution.experiment --root .
python -m normative_evolution.retrieval_global --root .
```

The source archive contains the generator, NLP baselines, graph materialiser, audit, LLM reconstruction contract and provider runner, tests, schemas, prompts, documentation and paper draft. It does not contain the large raw JSONL tables, result artefacts or figures. Those are in the companion data and full-package archives.

## Benchmark inventory

- 1,200 histories
- 4,800 proposition families
- 19,200 discussion threads
- 83,200 messages
- 19,200 revision events
- 19,200 proposition-version records
- 19,200 ground-truth discussion-to-revision links
- eight domains and twelve semantic transition classes

## LLM status

The provider-compatible LLM runner is implemented and dry-run tested. The current published numbers in the package are from executed NLP baselines. No live external LLM inference result is included.

See [the fixed research plan](../../docs/RESEARCH_PLAN_v1.md) for the frozen sequence of experiments.
