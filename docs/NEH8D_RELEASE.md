# NEH-8D v2.0.0 — companion benchmark release

The full NEH-8D JSONL corpus and executed analysis outputs are distributed in the companion package archive.

| Asset | Count |
|---|---:|
| Longitudinal histories | 1,200 |
| Proposition families | 4,800 |
| Discussion threads | 19,200 |
| Discussion messages | 83,200 |
| Revision events | 19,200 |
| Proposition-version records | 19,200 |
| Ground-truth discussion-to-revision links | 19,200 |
| Domains | 8 |
| Semantic transition classes | 12 |

Each proposition family has four sequential transitions. The corpus includes explicit, implicit and ambiguous histories and records ground truth when each event is generated.

## Executed baseline snapshot

| Method | Accuracy | Macro-F1 |
|---|---:|---:|
| Document only | 0.728 | 0.711 |
| Discussion only | 0.721 | 0.769 |
| Early fusion | 0.867 | 0.868 |
| Uncertainty-gated fusion | 0.852 | 0.891 |

The release also contains difficulty-stratified metrics, leave-one-domain-out transfer, within-history and corpus-wide retrieval, field checks, graph statistics and a corpus integrity audit.

These scores describe performance on the controlled NEH-8D benchmark. They are not performance estimates on real IETF standards or the real HTTP Core seed corpus.

## LLM status

The companion package includes the reconstruction prompt, JSON Schema, input-bundle builder, quote/source validator and a configurable OpenAI-compatible runner. The reported numerical results are from executed sparse-NLP baselines. No external LLM inference run is included in those scores.

## Reproducibility

The companion data archive contains a manifest with per-file byte counts and SHA-256 digests. Use the README and `pyproject.toml` inside the companion code archive for install and commands.