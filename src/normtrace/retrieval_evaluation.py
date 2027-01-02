"""Ranking metrics for binary evidence-retrieval relevance."""
from __future__ import annotations

import math
from typing import Iterable, Sequence


def binary_ranking_metrics(
    ranked_ids: Sequence[str],
    relevant_ids: Iterable[str],
    *,
    k_values: Sequence[int] = (1, 3, 5, 10),
) -> dict:
    """Compute recall/precision at k, reciprocal rank and binary nDCG.

    The caller defines the candidate pool and relevance set. Metrics do not
    imply that the supplied relevance judgments are exhaustive.
    """
    relevant = set(relevant_ids)
    if not relevant:
        raise ValueError("At least one relevant document ID is required.")
    if len(set(ranked_ids)) != len(ranked_ids):
        raise ValueError("ranked_ids must not contain duplicates.")
    if any(isinstance(k, bool) or not isinstance(k, int) or k < 1 for k in k_values):
        raise ValueError("k_values must contain positive integers.")

    positions = {
        identifier: index + 1
        for index, identifier in enumerate(ranked_ids)
        if identifier in relevant
    }
    first_rank = min(positions.values()) if positions else None
    output = {
        "relevant_count": len(relevant),
        "retrieved_relevant_count": len(positions),
        "first_relevant_rank": first_rank,
        "reciprocal_rank": 1.0 / first_rank if first_rank else 0.0,
    }
    for k in k_values:
        top = list(ranked_ids[:k])
        hits = sum(identifier in relevant for identifier in top)
        recall = hits / len(relevant)
        precision = hits / min(k, len(ranked_ids)) if ranked_ids else 0.0
        dcg = sum(
            1.0 / math.log2(rank + 1)
            for rank, identifier in enumerate(top, start=1)
            if identifier in relevant
        )
        ideal_hits = min(len(relevant), len(top))
        idcg = sum(1.0 / math.log2(rank + 1) for rank in range(1, ideal_hits + 1))
        output[f"recall@{k}"] = recall
        output[f"precision@{k}"] = precision
        output[f"ndcg@{k}"] = dcg / idcg if idcg else 0.0
    return output
