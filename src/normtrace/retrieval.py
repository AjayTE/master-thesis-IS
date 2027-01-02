"""Small, deterministic BM25 retriever for source-record discovery."""
from __future__ import annotations

import math
import re
from collections import Counter
from dataclasses import dataclass
from typing import Iterable, Mapping, Sequence

TOKEN_RE = re.compile(r"[A-Za-z0-9]+(?:['’-][A-Za-z0-9]+)?")


def tokenize(text: str) -> list[str]:
    return [t.lower().replace("’", "'") for t in TOKEN_RE.findall(text)]


@dataclass
class SearchHit:
    doc_id: str
    score: float
    text: str


class BM25:
    def __init__(self, documents: Sequence[Mapping[str, str]], k1: float = 1.5, b: float = 0.75):
        if k1 <= 0 or not 0 <= b <= 1:
            raise ValueError("Require k1 > 0 and b in [0, 1].")
        self.documents = list(documents)
        self.k1 = k1
        self.b = b
        self.tokens = [tokenize(str(d.get("text", ""))) for d in self.documents]
        self.lengths = [len(t) for t in self.tokens]
        self.avgdl = sum(self.lengths) / len(self.lengths) if self.lengths else 0.0
        self.term_freqs = [Counter(t) for t in self.tokens]
        self.doc_freqs: Counter[str] = Counter()
        for terms in self.term_freqs:
            self.doc_freqs.update(terms.keys())
        self.n = len(self.documents)

    def search(self, query: str, top_k: int = 10) -> list[SearchHit]:
        if top_k < 1:
            raise ValueError("top_k must be >= 1")
        qterms = set(tokenize(query))
        scores: list[float] = []
        for idx, tf in enumerate(self.term_freqs):
            score = 0.0
            dl = self.lengths[idx]
            for term in qterms:
                freq = tf.get(term, 0)
                if freq == 0:
                    continue
                df = self.doc_freqs[term]
                idf = math.log(1 + (self.n - df + 0.5) / (df + 0.5))
                denom = freq + self.k1 * (1 - self.b + self.b * (dl / self.avgdl if self.avgdl else 0))
                score += idf * (freq * (self.k1 + 1)) / denom
            scores.append(score)
        ranked = sorted(range(self.n), key=lambda i: (-scores[i], str(self.documents[i].get("id", i))))
        hits = []
        for idx in ranked[:top_k]:
            if scores[idx] <= 0:
                continue
            doc = self.documents[idx]
            hits.append(SearchHit(str(doc.get("id", idx)), scores[idx], str(doc.get("text", ""))))
        return hits
