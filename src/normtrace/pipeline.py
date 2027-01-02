"""Deterministic baseline pipeline for one standards-development episode.

This composes source normalization, evidence-locator linkage, BCP 14 candidate
extraction, BM25 candidate retrieval, and an auditable provenance graph. It
creates no LLM predictions and makes no semantic support or consensus inference.
"""
from __future__ import annotations

import hashlib
import json
import os
import platform
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Mapping, Sequence

from .github_ingest import normalize_github_records
from .git_history import load_git_history, summarise_git_history
from .io import read_jsonl
from .normative import extract_candidate_sentences
from .provenance import link_evidence_to_sources, summarise_source_links
from .retrieval import BM25
from .evidence_graph import validate_episode_bundle, summarise_validation, build_evidence_graph

PIPELINE_VERSION = "0.1.1"


def _sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def _sha256_file(path: Path) -> str:
    return _sha256_bytes(path.read_bytes())


def _write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )


def _write_jsonl(path: Path, records: Sequence[Mapping[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as handle:
        for record in records:
            handle.write(json.dumps(record, ensure_ascii=False, sort_keys=True) + "\n")


def _source_record_candidate_rows(source_records: Sequence[Mapping[str, Any]]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for source in source_records:
        text = str(source.get("text") or "")
        sentences = extract_candidate_sentences(text)
        for sentence_index, sentence in enumerate(sentences, start=1):
            rows.append({
                "candidate_id": f"{source['source_record_id']}-N{sentence_index:03d}",
                "episode_id": source.get("episode_id"),
                "source_record_id": source["source_record_id"],
                "source_type": source.get("record_type"),
                "created_at": source.get("created_at"),
                "record_author": source.get("record_author"),
                "canonical_url": source.get("canonical_url"),
                "sentence_index": sentence_index,
                "sentence": sentence,
                "requires_contextual_review": True,
                "interpretation_note": (
                    "Lexical candidate only. Uppercase BCP 14 form, or lowercase/mixed-case "
                    "candidate, is not by itself a normative judgement."
                ),
            })
    return rows


def _retrieval_rows(
    claims: Sequence[Mapping[str, Any]],
    source_records: Sequence[Mapping[str, Any]],
    *,
    top_k: int,
) -> list[dict[str, Any]]:
    documents = [
        {"id": str(source["source_record_id"]), "text": str(source.get("text") or "")}
        for source in source_records
    ]
    retriever = BM25(documents)
    results: list[dict[str, Any]] = []
    for claim in claims:
        query = str(claim.get("text") or "")
        hits = retriever.search(query, top_k=top_k) if query.strip() else []
        results.append({
            "episode_id": claim.get("episode_id"),
            "query_id": claim.get("claim_id"),
            "query_type": "historical_claim_text",
            "query": query,
            "retriever": "bm25",
            "top_k": top_k,
            "hits": [
                {"rank": rank, "source_record_id": hit.doc_id, "score": hit.score, "text": hit.text}
                for rank, hit in enumerate(hits, start=1)
            ],
            "relevance_note": (
                "Ranked candidates only. No relevance or evidential-support label is inferred "
                "from lexical similarity."
            ),
        })
    return results


def _build_provenance_graph(
    episode: Mapping[str, Any],
    claims: Sequence[Mapping[str, Any]],
    evidence: Sequence[Mapping[str, Any]],
    changes: Sequence[Mapping[str, Any]],
    source_records: Sequence[Mapping[str, Any]],
    source_links: Sequence[Mapping[str, Any]],
    git_history_records: Sequence[Mapping[str, Any]] = (),
) -> dict[str, Any]:
    graph = build_evidence_graph(episode, claims, evidence, changes)
    nodes = graph["nodes"]
    edges = graph["edges"]
    for source in source_records:
        source_id = str(source["source_record_id"])
        nodes.append({
            "id": source_id,
            "type": "source_record",
            "label": source.get("title") or source.get("subject") or source.get("record_type") or source_id,
            "source_type": source.get("source_type"),
            "record_type": source.get("record_type"),
            "canonical_url": source.get("canonical_url"),
        })
        edges.append({"source": episode["episode_id"], "target": source_id, "type": "contains"})
    commit_nodes: dict[str, str] = {}
    for commit in git_history_records:
        commit_sha = str(commit["commit_sha"])
        commit_id = str(commit["source_record_id"])
        commit_nodes[commit_sha] = commit_id
        nodes.append({
            "id": commit_id,
            "type": "document_change_commit",
            "label": commit.get("subject") or commit.get("short_sha") or commit_sha[:8],
            "commit_sha": commit_sha,
            "commit_type": commit.get("commit_type"),
            "authored_at": commit.get("authored_at"),
            "has_normative_surface_delta": commit.get("has_normative_surface_delta"),
        })
        edges.append({"source": episode["episode_id"], "target": commit_id, "type": "contains"})
        matched_source = next((
            source for source in source_records
            if source.get("record_type") == "pr_commit"
            and str(source.get("record_id") or "").lower() == commit_sha.lower()
        ), None)
        if matched_source:
            edges.append({
                "source": commit_id,
                "target": matched_source["source_record_id"],
                "type": "same_commit_as_source_record",
            })
    for commit in git_history_records:
        child_id = str(commit["source_record_id"])
        for parent_sha in commit.get("parent_shas", []):
            parent_id = commit_nodes.get(str(parent_sha).lower())
            if parent_id:
                edges.append({"source": parent_id, "target": child_id, "type": "git_parent_of"})
    unresolved: list[str] = []
    for link in source_links:
        evidence_id = str(link["evidence_id"])
        source_id = link.get("source_record_id")
        if link.get("match_status") == "matched" and source_id:
            edges.append({
                "source": evidence_id,
                "target": source_id,
                "type": "located_in_source",
                "match_method": link.get("match_method"),
            })
        else:
            unresolved.append(evidence_id)
    graph["unresolved_evidence_ids"] = sorted(unresolved)
    graph["nodes"] = sorted(nodes, key=lambda item: (item.get("type", ""), item.get("id", "")))
    graph["edges"] = sorted(
        edges,
        key=lambda item: (
            item.get("source", ""),
            item.get("target", ""),
            item.get("type", ""),
            item.get("match_method", ""),
        ),
    )
    return graph


def run_baseline_pipeline(
    *,
    episode_dir: str | Path,
    source_jsonl: str | Path,
    output_dir: str | Path,
    repository: str = "httpwg/http-core",
    collection_id: str | None = None,
    top_k: int = 10,
    git_inventory_json: str | Path | None = None,
    git_patches_dir: str | Path | None = None,
    git_revision: str | None = None,
) -> dict[str, Any]:
    """Run the deterministic episode baseline and write immutable run outputs."""
    if top_k < 1:
        raise ValueError("top_k must be >= 1")
    if git_patches_dir is not None and git_inventory_json is None:
        raise ValueError("git_inventory_json is required when git_patches_dir is supplied.")

    episode_root = Path(episode_dir)
    source_path = Path(source_jsonl)
    output_root = Path(output_dir)
    if output_root.exists() and any(output_root.iterdir()):
        raise FileExistsError(
            f"Output directory is not empty: {output_root}. "
            "Choose a new run directory; existing run artefacts are never overwritten."
        )
    output_root.mkdir(parents=True, exist_ok=True)
    required = {
        "episode": episode_root / "episode.json",
        "claims": episode_root / "claims.json",
        "evidence": episode_root / "evidence.jsonl",
        "changes": episode_root / "changes.json",
    }
    missing = [str(path) for path in required.values() if not path.is_file()]
    if not source_path.is_file():
        missing.append(str(source_path))
    if missing:
        raise FileNotFoundError("Required pipeline inputs are missing: " + ", ".join(missing))

    episode = json.loads(required["episode"].read_text(encoding="utf-8"))
    claims = json.loads(required["claims"].read_text(encoding="utf-8"))
    evidence = read_jsonl(required["evidence"])
    changes = json.loads(required["changes"].read_text(encoding="utf-8"))
    raw_records = read_jsonl(source_path)
    collection_manifest_path = source_path.parent / "collection_manifest.json"
    collection_metadata = None
    if collection_manifest_path.is_file():
        collection_metadata = json.loads(collection_manifest_path.read_text(encoding="utf-8"))
        declared_count = collection_metadata.get("discussion_record_count")
        if declared_count is not None and declared_count != len(raw_records):
            raise ValueError(
                f"Collection manifest declares {declared_count} discussion records; "
                f"the JSONL contains {len(raw_records)}."
            )
        declared_repository = collection_metadata.get("repository")
        if declared_repository and declared_repository != repository:
            raise ValueError(
                f"Collection manifest repository {declared_repository!r} "
                f"does not match requested repository {repository!r}."
            )
        declared_collection_id = collection_metadata.get("collection_id")
        if collection_id and declared_collection_id and declared_collection_id != collection_id:
            raise ValueError(
                f"Collection manifest ID {declared_collection_id!r} "
                f"does not match requested ID {collection_id!r}."
            )
    episode_id = str(episode["episode_id"])

    git_history_records: list[dict[str, Any]] = []
    git_history_inventory_path = Path(git_inventory_json) if git_inventory_json is not None else None
    git_history_patch_dir = Path(git_patches_dir) if git_patches_dir is not None else None
    if git_history_inventory_path is not None:
        git_history_records = load_git_history(
            git_history_inventory_path,
            git_history_patch_dir,
            episode_id=episode_id,
            repository=repository,
        )
    git_history_summary = summarise_git_history(git_history_records)

    source_records = normalize_github_records(
        raw_records,
        episode_id=episode_id,
        repository=repository,
        collection_id=collection_id,
    )
    source_links = link_evidence_to_sources(evidence, source_records)
    normative_candidates = _source_record_candidate_rows(source_records)
    retrieval_results = _retrieval_rows(claims, source_records, top_k=top_k)
    graph = _build_provenance_graph(
        episode, claims, evidence, changes, source_records, source_links, git_history_records
    )
    validation = summarise_validation(
        validate_episode_bundle(episode, claims, evidence, changes)
    )
    link_summary = summarise_source_links(source_links)

    outputs = {
        "source_records.jsonl": source_records,
        "evidence_source_links.jsonl": source_links,
        "normative_candidates.jsonl": normative_candidates,
        "retrieval_results.jsonl": retrieval_results,
        "git_document_changes.jsonl": git_history_records,
    }
    for filename, rows in outputs.items():
        _write_jsonl(output_root / filename, rows)
    _write_json(output_root / "evidence_graph.json", graph)
    _write_json(output_root / "structural_validation.json", validation)

    summary = {
        "pipeline_version": PIPELINE_VERSION,
        "episode_id": episode_id,
        "source_record_count": len(source_records),
        "curated_evidence_count": len(evidence),
        "claim_count": len(claims),
        "change_count": len(changes),
        "git_document_change_count": len(git_history_records),
        "git_history": git_history_summary,
        "normative_candidate_sentence_count": len(normative_candidates),
        "retrieval_query_count": len(retrieval_results),
        "retrieval_hit_count": sum(len(row["hits"]) for row in retrieval_results),
        "evidence_source_linkage": link_summary,
        "graph_node_count": len(graph["nodes"]),
        "graph_edge_count": len(graph["edges"]),
        "unresolved_evidence_ids": graph["unresolved_evidence_ids"],
        "structural_validation": {
            "valid": validation["valid"],
            "counts": validation["counts"],
            "by_code": validation["by_code"],
        },
    }
    _write_json(output_root / "run_summary.json", summary)

    input_files = {**required, "source_collection": source_path}
    if git_history_inventory_path is not None:
        input_files["git_history_inventory"] = git_history_inventory_path
        if git_history_patch_dir is not None:
            for commit in git_history_records:
                patch_input = git_history_patch_dir / str(commit["patch_file"])
                if patch_input.is_file():
                    input_files[f"git_patch_{commit['commit_sha']}"] = patch_input
    if collection_manifest_path.is_file():
        input_files["source_collection_manifest"] = collection_manifest_path
    input_paths = {name: str(path) for name, path in input_files.items()}
    input_hashes = {name: _sha256_file(path) for name, path in input_files.items()}
    output_hashes = {
        filename: _sha256_file(output_root / filename)
        for filename in (
            "source_records.jsonl",
            "evidence_source_links.jsonl",
            "normative_candidates.jsonl",
            "retrieval_results.jsonl",
            "git_document_changes.jsonl",
            "evidence_graph.json",
            "structural_validation.json",
            "run_summary.json",
        )
    }
    config = {
        "repository": repository,
        "collection_id": collection_id,
        "top_k": top_k,
        "retriever": "bm25",
        "normative_candidate_extractor": "bcp14_surface_and_case_variant_v1",
        "git_history_ingested": bool(git_history_records),
        "llm_inference": False,
    }
    resolved_git_revision = git_revision or os.environ.get("GITHUB_SHA")
    run_identity = json.dumps(
        {"episode_id": episode_id, "inputs": input_hashes, "config": config,
         "pipeline_version": PIPELINE_VERSION, "git_revision": resolved_git_revision},
        sort_keys=True,
        separators=(",", ":"),
    )
    run_manifest = {
        "run_id": "NORMTRACE-" + _sha256_bytes(run_identity.encode("utf-8"))[:16],
        "pipeline_name": "normtrace_deterministic_baseline",
        "pipeline_version": PIPELINE_VERSION,
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "episode_id": episode_id,
        "repository": repository,
        "source_collection_metadata": collection_metadata,
        "git_revision": resolved_git_revision,
        "python_version": platform.python_version(),
        "configuration": config,
        "inputs": [
            {"name": name, "path": input_paths[name], "sha256": input_hashes[name]}
            for name in sorted(input_paths)
        ],
        "outputs": [
            {"name": name, "path": name, "sha256": output_hashes[name]}
            for name in sorted(output_hashes)
        ],
        "summary": summary,
        "research_scope_note": (
            "Deterministic baseline only: source normalization, locator linkage, lexical "
            "normative candidate extraction, BM25 retrieval, structural validation, graph "
            "construction and optional selected Git patch-history extraction. No LLM inference "
            "or semantic entailment judgement is performed."
        ),
    }
    _write_json(output_root / "run_manifest.json", run_manifest)
    return run_manifest
