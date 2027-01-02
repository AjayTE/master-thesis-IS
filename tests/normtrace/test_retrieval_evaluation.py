import math

import pytest

from normtrace.retrieval_evaluation import binary_ranking_metrics


def test_binary_ranking_metrics_multi_positive():
    result = binary_ranking_metrics(
        ["a", "x", "b", "c"], {"b", "c"}, k_values=(1, 2, 4)
    )
    assert result["reciprocal_rank"] == pytest.approx(1 / 3)
    assert result["recall@2"] == 0
    assert result["recall@4"] == 1
    assert result["precision@4"] == pytest.approx(0.5)
    assert result["ndcg@4"] == pytest.approx(
        (1 / math.log2(4) + 1 / math.log2(5)) / (1 + 1 / math.log2(3))
    )


def test_binary_ranking_metrics_no_hit():
    result = binary_ranking_metrics(["a", "b"], {"z"})
    assert result["reciprocal_rank"] == 0
    assert result["recall@10"] == 0


def test_binary_ranking_metrics_rejects_bad_inputs():
    with pytest.raises(ValueError):
        binary_ranking_metrics(["a", "a"], {"a"})
    with pytest.raises(ValueError):
        binary_ranking_metrics(["a"], set())
