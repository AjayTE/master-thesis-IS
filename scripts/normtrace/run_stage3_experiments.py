#!/usr/bin/env python3
"""Run the Stage 3 retrieval, proposition-candidate and alignment experiments.

This script deliberately separates three evaluation populations:
(1) evidence-locator positives in the nine new HTTP Core episodes;
(2) the 82-row adjudicated proposition set, used only for span-conditioned
    lexical-cue diagnostics; and
(3) 22 explicitly stored adjudicated proposition-lineage edges.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import statistics
from collections import defaultdict
from pathlib import Path
from typing import Any, Mapping, Sequence

from normtrace.alignment import propose_adjacent_alignments, summarise_alignments
from normtrace.io import read_jsonl
from normtrace.metadata_retrieval import FieldedBM25
from normtrace.proposition_evaluation import evaluate_propositions
from normtrace.retrieval import BM25
from normtrace.rule_based import run_rule_based_extraction
from normtrace.retrieval_evaluation import binary_ranking_metrics


EPISODES = [f"HTTP-{n:03d}" for n in range(11, 20)]
K_VALUES = (1, 3, 5, 10)
FIELD_WEIGHTS = {"title": 2.0, "body": 1.0, "metadata": 0.5}


def write_json(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def write_jsonl(path: Path, rows: Sequence[Mapping[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as handle:
        for row in rows:
            handle.write(json.dumps(dict(row), ensure_ascii=False, sort_keys=True) + "\n")


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def mean_or_none(values: Sequence[float]) -> float | None:
    return round(statistics.mean(values), 6) if values else None


def aggregate_query_metrics(rows: Sequence[Mapping[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {"query_count": len(rows)}
    for metric in ("reciprocal_rank", *(f"recall@{k}" for k in K_VALUES),
                   *(f"precision@{k}" for k in K_VALUES), *(f"ndcg@{k}" for k in K_VALUES)):
        result[metric] = mean_or_none([float(row[metric]) for row in rows])
    return result


def make_search_documents(records: Sequence[Mapping[str, Any]]) -> list[dict[str, str]]:
    documents: list[dict[str, str]] = []
    for record in records:
        raw = record.get("raw_record") or {}
        raw_event = raw.get("raw_event") or {}
        labels = raw_event.get("labels") or raw.get("labels") or []
        if not isinstance(labels, list):
            labels = []
        label_names = [
            str(item.get("name")) for item in labels
            if isinstance(item, Mapping) and item.get("name")
        ]
        title = str(record.get("title") or record.get("subject") or "")
        body = str(record.get("body") or record.get("text") or "")
        metadata = " ".join(filter(None, [
            str(record.get("record_type") or ""),
            str(record.get("source_type") or ""),
            str(record.get("event") or ""),
            str(record.get("path") or ""),
            " ".join(label_names),
        ]))
        documents.append({
            "id": str(record["source_record_id"]),
            "text": str(record.get("text") or body or title),
            "title": title,
            "body": body,
            "metadata": metadata,
        })
    return documents


def run_retrieval_experiment(
    repo_root: Path,
    stage2_root: Path,
    output_root: Path,
) -> dict[str, Any]:
    per_episode: dict[str, Any] = {}
    all_rows: list[dict[str, Any]] = []
    aggregate_methods: dict[str, list[dict[str, Any]]] = {
        "bm25_text_only": [], "fielded_bm25": []
    }
    source_counts: dict[str, int] = {}
    positive_link_count = 0

    for episode_id in EPISODES:
        episode_dir = repo_root / "data" / "real" / "http_core" / "episodes" / episode_id
        run_dir = stage2_root / episode_id
        records = read_jsonl(run_dir / "source_records.jsonl")
        claims = load_json(episode_dir / "claims.json")
        evidence = read_jsonl(episode_dir / "evidence.jsonl")
        links = read_jsonl(run_dir / "evidence_source_links.jsonl")
        docs = make_search_documents(records)
        if not docs:
            raise ValueError(f"No candidate source records for {episode_id}.")
        doc_ids = {row["id"] for row in docs}
        evidence_to_source = {
            row["evidence_id"]: row["source_record_id"]
            for row in links
            if row.get("match_status") == "matched" and row.get("source_record_id")
        }
        evidence_by_id = {row["evidence_id"]: row for row in evidence}
        bm25 = BM25([{"id": d["id"], "text": d["text"]} for d in docs])
        fielded = FieldedBM25(docs, field_weights=FIELD_WEIGHTS)
        episode_rows: list[dict[str, Any]] = []
        mapped_evidence = 0

        for claim in claims:
            evidence_ids = [
                str(eid) for eid in (claim.get("evidence_ids") or [])
                if str(eid) in evidence_to_source
            ]
            relevant_ids = sorted({
                evidence_to_source[eid] for eid in evidence_ids
                if evidence_to_source[eid] in doc_ids
            })
            if not relevant_ids:
                continue
            mapped_evidence += len(evidence_ids)
            positive_link_count += len(relevant_ids)
            query = str(claim.get("text") or "").strip()
            if not query:
                continue
            bm25_hits = bm25.search(query, top_k=len(docs))
            fielded_hits = fielded.search(query, top_k=len(docs))
            bm25_ranked = [hit.doc_id for hit in bm25_hits]
            fielded_ranked = [hit.doc_id for hit in fielded_hits]
            # BM25 implementations omit zero-score rows. Keep the full
            # candidate pool in the ranking so P@k denominators are correct
            # and zero-score ties are deterministic.
            bm25_seen = set(bm25_ranked)
            fielded_seen = set(fielded_ranked)
            bm25_ranked.extend(sorted(doc_id for doc_id in doc_ids if doc_id not in bm25_seen))
            fielded_ranked.extend(sorted(doc_id for doc_id in doc_ids if doc_id not in fielded_seen))
            bm25_metric = binary_ranking_metrics(
                bm25_ranked, relevant_ids, k_values=K_VALUES
            )
            fielded_metric = binary_ranking_metrics(
                fielded_ranked, relevant_ids, k_values=K_VALUES
            )
            base_row = {
                "episode_id": episode_id,
                "claim_id": claim["claim_id"],
                "query": query,
                "query_source": "AI-assisted structured claim text from episode bundle",
                "candidate_pool_size": len(docs),
                "relevant_source_record_ids": relevant_ids,
                "relevant_evidence_ids": evidence_ids,
                "bm25_ranked_source_record_ids": bm25_ranked,
                "fielded_bm25_ranked_source_record_ids": fielded_ranked,
                "bm25": bm25_metric,
                "fielded_bm25": fielded_metric,
            }
            episode_rows.append(base_row)
            all_rows.append(base_row)
            aggregate_methods["bm25_text_only"].append(bm25_metric)
            aggregate_methods["fielded_bm25"].append(fielded_metric)

        per_episode[episode_id] = {
            "candidate_pool_size": len(docs),
            "source_record_count": len(records),
            "claim_count": len(claims),
            "queries_scored": len(episode_rows),
            "mapped_evidence_id_count": mapped_evidence,
            "bm25_text_only": aggregate_query_metrics([r["bm25"] for r in episode_rows]),
            "fielded_bm25": aggregate_query_metrics([r["fielded_bm25"] for r in episode_rows]),
        }
        source_counts[episode_id] = len(records)

    result = {
        "task": "evidence_source_retrieval",
        "candidate_pool_policy": "episode-local: all captured source records in the same episode",
        "query_unit": "one structured claim per query",
        "relevance_definition": "source records exactly linked by the claim's curated evidence IDs through the Stage 2 locator map",
        "relevance_scope_note": (
            "These are positive evidence-locator links, not exhaustive positive/negative relevance judgements. "
            "Scores measure recovery of already-linked source records within an episode, not open-world discovery."
        ),
        "methods": {
            "bm25_text_only": {
                "implementation": "existing normtrace.retrieval.BM25 over normalized record text",
                "configuration": {"k1": 1.5, "b": 0.75},
                **aggregate_query_metrics(aggregate_methods["bm25_text_only"]),
            },
            "fielded_bm25": {
                "implementation": "new FieldedBM25 scoring title, body and record metadata separately",
                "field_weights": FIELD_WEIGHTS,
                "configuration": {"k1": 1.5, "b": 0.75},
                **aggregate_query_metrics(aggregate_methods["fielded_bm25"]),
            },
        },
        "query_count": len(all_rows),
        "episode_count": len(per_episode),
        "positive_evidence_link_count": positive_link_count,
        "source_record_counts": source_counts,
        "by_episode": per_episode,
    }
    write_jsonl(output_root / "retrieval_query_results.jsonl", all_rows)
    write_json(output_root / "retrieval_metrics.json", result)
    return result


def run_span_conditioned_rule_experiment(
    repo_root: Path,
    output_root: Path,
) -> dict[str, Any]:
    annotation_root = repo_root / "data" / "real" / "http_core" / "annotations"
    gold = read_jsonl(annotation_root / "adjudicated_propositions_v6.jsonl")
    provenance = read_jsonl(annotation_root / "adjudicated_proposition_span_provenance_v6.jsonl")
    provenance_by_id = {row["proposition_id"]: row for row in provenance}
    if len(gold) != 82 or len(provenance_by_id) != 82:
        raise ValueError("Expected complete 82-row v6 gold and provenance sets.")
    missing = [row["proposition_id"] for row in gold if row["proposition_id"] not in provenance_by_id]
    if missing:
        raise ValueError(f"Gold propositions missing span provenance: {missing[:5]}")

    inputs: list[dict[str, Any]] = []
    evaluation_provenance: list[dict[str, Any]] = []
    gold_copy = [dict(row) for row in gold]
    for index, proposition in enumerate(gold, start=1):
        p = provenance_by_id[proposition["proposition_id"]]
        input_id = f"STAGE3-GOLDSPAN-{index:03d}"
        source_text = str(proposition["surface_text"])
        inputs.append({
            "input_id": input_id,
            "episode_id": proposition["episode_id"],
            "document_id": proposition["document_id"],
            "version_id": proposition["version_id"],
            "version_order": proposition["version_order"],
            "document_uri": proposition["document_uri"],
            "document_locator": (
                str(proposition["document_locator"])
                + "|stage3_gold_span=" + str(proposition["proposition_id"])
            ),
            "source_text": source_text,
            "source_text_sha256": hashlib.sha256(source_text.encode("utf-8")).hexdigest(),
            "source_record_ids": list(proposition.get("source_record_ids") or []),
            "evidence_ids": list(proposition.get("evidence_ids") or []),
            "version_date": proposition.get("version_date"),
            "commit_sha": proposition.get("commit_sha"),
        })
        evaluation_provenance.append({
            "proposition_id": proposition["proposition_id"],
            "input_id": input_id,
            "source_document_uri": p.get("source_document_uri"),
            "document_locator": p.get("document_locator"),
            "source_span_sha256": (p.get("document_span") or {}).get("surface_sha256"),
        })

    conditions = {
        "bcp14_and_lowercase_candidates": {
            "include_lowercase_candidates": True, "include_prose_can": True
        },
        "uppercase_bcp14_only": {
            "include_lowercase_candidates": False, "include_prose_can": False
        },
    }
    outputs: dict[str, Any] = {}
    for name, config in conditions.items():
        run_dir = output_root / "rule_extraction" / name
        manifest = run_rule_based_extraction(
            inputs, run_dir,
            include_lowercase_candidates=config["include_lowercase_candidates"],
            include_prose_can=config["include_prose_can"],
        )
        candidates = read_jsonl(run_dir / "propositions.jsonl")
        task_results = read_jsonl(run_dir / "task_results.jsonl")
        scores = evaluate_propositions(
            gold_copy, evaluation_provenance, candidates, task_results
        )
        outputs[name] = {
            "run_manifest": manifest,
            "evaluation": scores,
        }
    write_json(output_root / "span_conditioned_rule_extraction_metrics.json", outputs)
    return {
        "gold_proposition_count": len(gold),
        "provenance_count": len(provenance),
        "source_context_policy": (
            "Each rule-based input contains exactly one researcher-ratified proposition surface, "
            "not a full surrounding document window. This is a positive-span-conditioned cue and "
            "force diagnostic; it cannot estimate full-document span precision or recall."
        ),
        "episode_counts": {
            episode: sum(row["episode_id"] == episode for row in gold)
            for episode in sorted({row["episode_id"] for row in gold})
        },
        "conditions": {
            name: {
                "candidate_count": data["run_manifest"]["candidate_proposition_count"],
                "exact_span": {
                    key: data["evaluation"][key]
                    for key in ("tp", "fp", "fn", "precision", "recall", "f1", "exact_span_match_rate")
                },
                "modal_surface_exact": data["evaluation"]["modal_surface_exact"],
                "modal_encoding_exact": data["evaluation"]["modal_encoding_exact"],
                "force": data["evaluation"]["force"],
                "field_scores": data["evaluation"]["field_scores"],
            }
            for name, data in outputs.items()
        },
    }


def run_patch_context_rule_experiment(repo_root: Path, output_root: Path) -> dict[str, Any]:
    inputs: list[dict[str, Any]] = []
    context_count = 0
    side_counts = {"before": 0, "after": 0}
    episodes = [f"HTTP-{n:03d}" for n in range(11, 20)]
    for episode_id in episodes:
        path = repo_root / "data" / "real" / "http_core" / "episodes" / episode_id / "versioned_requirement_contexts_v1.jsonl"
        if not path.is_file():
            continue
        contexts = read_jsonl(path)
        context_count += len(contexts)
        for index, row in enumerate(contexts, start=1):
            parents = row.get("parent_version_ids") or []
            parent_version = parents[0] if parents else f"{row['commit_sha']}-parent"
            base = {
                "episode_id": episode_id,
                "document_id": row["document_id"],
                "version_order": index,
                "document_locator": row["document_locator"],
                "source_record_ids": list(row.get("source_record_ids") or []),
                "evidence_ids": [],
                "version_date": row.get("version_date"),
            }
            for side, text_value, version_id in (
                ("before", str(row.get("before_text") or ""), parent_version),
                ("after", str(row.get("after_text") or ""), str(row["commit_sha"])),
            ):
                if not text_value.strip():
                    continue
                input_id = f"{episode_id}-PATCH-{index:03d}-{side.upper()}"
                inputs.append({
                    **base,
                    "input_id": input_id,
                    "version_id": version_id,
                    "document_uri": f"https://github.com/httpwg/http-core/blob/{version_id}/{row['document_id']}",
                    "source_text": text_value,
                    "source_text_sha256": hashlib.sha256(text_value.encode("utf-8")).hexdigest(),
                })
                side_counts[side] += 1
    if not inputs:
        return {"patch_context_count": context_count, "input_count": 0, "candidate_count": 0}
    run_dir = output_root / "rule_extraction" / "patch_contexts"
    manifest = run_rule_based_extraction(inputs, run_dir)
    candidates = read_jsonl(run_dir / "propositions.jsonl")
    cue_counts: dict[str, int] = defaultdict(int)
    episode_counts: dict[str, int] = defaultdict(int)
    for candidate in candidates:
        cue_counts[str(candidate.get("modal_encoding")) + ":" + str(candidate.get("force"))] += 1
        episode_counts[str(candidate["episode_id"])] += 1
    result = {
        "patch_context_count": context_count,
        "input_count": len(inputs),
        "before_input_count": side_counts["before"],
        "after_input_count": side_counts["after"],
        "candidate_count": len(candidates),
        "candidate_input_count": manifest["candidate_input_count"],
        "candidate_coverage": (
            manifest["candidate_input_count"] / len(inputs) if inputs else None
        ),
        "cue_encoding_and_force_counts": dict(sorted(cue_counts.items())),
        "candidate_counts_by_episode": dict(sorted(episode_counts.items())),
        "interpretation_note": (
            "These are lexical candidates extracted from before/after text reconstructed from selected Git patch hunks. "
            "They are not full-document extraction results and are not scored against proposition gold."
        ),
    }
    write_json(output_root / "patch_context_rule_extraction_metrics.json", result)
    return result


def run_alignment_experiment(repo_root: Path, output_root: Path) -> dict[str, Any]:
    annotation_root = repo_root / "data" / "real" / "http_core" / "annotations"
    gold = read_jsonl(annotation_root / "adjudicated_propositions_v6.jsonl")
    relations = []
    for filename in (
        "http006_proposition_relations_v1.jsonl",
        "http007_proposition_relations_v1.jsonl",
        "http010_proposition_relations_v1.jsonl",
    ):
        relations.extend(read_jsonl(annotation_root / filename))
    candidates = propose_adjacent_alignments(
        gold, min_sequence_similarity=0.25, top_k_per_before=5
    )
    candidate_pairs = {
        (row["before_proposition_id"], row["after_proposition_id"])
        for row in candidates
    }
    gold_pairs = {
        (row["source_proposition_id"], row["target_proposition_id"])
        for row in relations
    }
    hits = gold_pairs & candidate_pairs
    per_episode: dict[str, Any] = {}
    for episode_id in sorted({row["source_proposition_id"].split("-PROP-")[0] for row in relations}):
        rows = [row for row in relations if row["source_proposition_id"].startswith(episode_id + "-PROP-")]
        hit_count = sum(
            (row["source_proposition_id"], row["target_proposition_id"]) in candidate_pairs
            for row in rows
        )
        per_episode[episode_id] = {
            "gold_edges": len(rows),
            "candidate_edge_hits": hit_count,
            "edge_recall_at_5": hit_count / len(rows) if rows else None,
        }
    result = {
        "gold_proposition_count": len(gold),
        "gold_adjudicated_edge_count": len(gold_pairs),
        "candidate_alignment_count": len(candidates),
        "candidate_edges_matching_gold": len(hits),
        "edge_recall_at_5": len(hits) / len(gold_pairs) if gold_pairs else None,
        "by_episode": per_episode,
        "candidate_summary": summarise_alignments(candidates),
        "interpretation_note": (
            "This is candidate-edge recall against the 22 currently committed adjudicated relations from HTTP-006, HTTP-007 and HTTP-010. "
            "The reference subset is not exhaustive across all episodes; candidate precision is not scored because non-edge pairs are not exhaustively adjudicated. "
            "The aligner assigns no semantic change label or direction."
        ),
    }
    write_jsonl(output_root / "alignment_candidates.jsonl", candidates)
    write_json(output_root / "alignment_metrics.json", result)
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo-root", type=Path, default=Path("."))
    parser.add_argument("--stage2-output-root", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--code-revision", default=None)
    args = parser.parse_args()
    root = args.repo_root.resolve()
    output = args.output_dir.resolve()
    if output.exists() and any(output.iterdir()):
        raise FileExistsError(f"Refusing to overwrite non-empty output directory: {output}")
    output.mkdir(parents=True, exist_ok=True)

    retrieval = run_retrieval_experiment(root, args.stage2_output_root.resolve(), output)
    span_rule = run_span_conditioned_rule_experiment(root, output)
    patch_rule = run_patch_context_rule_experiment(root, output)
    alignment = run_alignment_experiment(root, output)
    summary = {
        "stage": "Stage 3 initial retrieval and extraction experiments",
        "code_revision": args.code_revision,
        "llm_inference": False,
        "paid_api_calls": 0,
        "retrieval": retrieval,
        "span_conditioned_rule_extraction": span_rule,
        "patch_context_rule_extraction": patch_rule,
        "alignment": alignment,
        "scope_note": (
            "These are initial diagnostic experiments with the current source-linked corpus and partial reference layers. "
            "They do not constitute held-out generalization results or a full end-to-end reconstruction score."
        ),
    }
    write_json(output / "stage3_summary.json", summary)
    manifest = {
        "code_revision": args.code_revision,
        "pipeline": "scripts/normtrace/run_stage3_experiments.py",
        "stage2_artifact_root": str(args.stage2_output_root),
        "output_root": str(output),
        "summary_sha256": hashlib.sha256((output / "stage3_summary.json").read_bytes()).hexdigest(),
        "retrieval_query_result_count": retrieval["query_count"],
        "gold_proposition_count": span_rule["gold_proposition_count"],
        "gold_alignment_edge_count": alignment["gold_adjudicated_edge_count"],
        "llm_inference": False,
        "paid_api_calls": 0,
    }
    write_json(output / "stage3_run_manifest.json", manifest)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
