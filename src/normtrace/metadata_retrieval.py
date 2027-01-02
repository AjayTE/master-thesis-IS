"""Fielded BM25 retrieval with explicit metadata boosts.

The retriever keeps title/body/metadata fields separate so weights are inspectable
and ablatable. It is lexical retrieval, not a dense semantic model.
"""
from __future__ import annotations

import math
from collections import Counter
from typing import Any, Mapping, Sequence

from .retrieval import SearchHit, tokenize


class FieldedBM25:
    """BM25 with independently scored text fields and fixed field weights."""

    def __init__(
        self,
        documents: Sequence[Mapping[str, Any]],
        *,
        field_weights: Mapping[str, float] | None = None,
        k1: float = 1.5,
        b: float = 0.75,
    ) -> None:
        if k1 <= 0 or not 0 <= b <= 1:
            raise ValueError("Require k1 > 0 and b in [0, 1].")
        self.documents = [dict(row) for row in documents]
        self.k1 = float(k1)
        self.b = float(b)
        self.field_weights = dict(field_weights or {"title": 2.0, "body": 1.0, "metadata": 0.5})
        if not self.field_weights:
            raise ValueError("At least one field weight is required.")
        for field, weight in self.field_weights.items():
            if not isinstance(field, str) or not field:
                raise ValueError("Field names must be non-empty strings.")
            if isinstance(weight, bool) or not isinstance(weight, (int, float)) or not math.isfinite(float(weight)) or weight < 0:
                raise ValueError(f"Invalid field weight for {field!r}.")
        if not any(weight > 0 for weight in self.field_weights.values()):
            raise ValueError("At least one field weight must be positive.")

        self.n = len(self.documents)
        self._tokens: dict[str, list[list[str]]] = {}
        self._lengths: dict[str, list[int]] = {}
        self._avgdl: dict[str, float] = {}
        self._tfs: dict[str, list[Counter[str]]] = {}
        self._dfs: dict[str, Counter[str]] = {}

        for field in self.field_weights:
            rows = [tokenize(str(row.get(field, "") or "")) for row in self.documents]
            self._tokens[field] = rows
            self._lengths[field] = [len(value) for value in rows]
            self._avgdl[field] = (
                sum(self._lengths[field]) / self.n if self.n else 0.0
            )
            self._tfs[field] = [Counter(value) for value in rows]
            df: Counter[str] = Counter()
            for terms in self._tfs[field]:
                df.update(terms.keys())
            self._dfs[field] = df

    def search(self, query: str, top_k: int = 10) -> list[SearchHit]:
        if isinstance(top_k, bool) or not isinstance(top_k, int) or top_k < 1:
            raise ValueError("top_k must be an integer >= 1.")
        if not self.documents:
            return []
        query_terms = set(tokenize(query))
        if not query_terms:
            return []

        scores = [0.0] * self.n
        for field, weight in self.field_weights.items():
            if weight == 0:
                continue
            avgdl = self._avgdl[field]
            for index, frequencies in enumerate(self._tfs[field]):
                doc_length = self._lengths[field][index]
                for term in query_terms:
                    frequency = frequencies.get(term, 0)
                    if frequency == 0:
                        continue
                    document_frequency = self._dfs[field][term]
                    inverse_document_frequency = math.log(
                        1 + (self.n - document_frequency + 0.5) /
                        (document_frequency + 0.5)
                    )
                    denominator = frequency + self.k1 * (
                        1 - self.b + self.b * (doc_length / avgdl if avgdl else 0)
                    )
                    field_score = inverse_document_frequency * (
                        frequency * (self.k1 + 1)
                    ) / denominator
                    scores[index] += float(weight) * field_score

        ranked = sorted(
            range(self.n),
            key=lambda index: (
                -scores[index],
                str(self.documents[index].get("id", index)),
            ),
        )
        output: list[SearchHit] = []
        for index in ranked:
            if scores[index] <= 0:
                continue
            row = self.documents[index]
            text = str(row.get("body") or row.get("text") or "")
            output.append(SearchHit(
                doc_id=str(row.get("id", index)),
                score=scores[index],
                text=text,
            ))
            if len(output) >= top_k:
                break
        return output
