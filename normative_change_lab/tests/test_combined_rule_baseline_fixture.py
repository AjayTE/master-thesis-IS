from __future__ import annotations

from pathlib import Path

from normtrace.io import read_jsonl
from normtrace.rule_based import extract_rule_based_propositions


PROJECT_ROOT = Path(__file__).resolve().parents[1]
PILOT_DIR = PROJECT_ROOT / "corpus" / "experiments" / "rule_based_combined_pilot_v1"


def test_combined_rule_baseline_matches_committed_replay_fixture() -> None:
    inputs = read_jsonl(PILOT_DIR / "inputs.jsonl")
    expected = read_jsonl(PILOT_DIR / "propositions.jsonl")
    actual = extract_rule_based_propositions(inputs)

    assert actual == expected
    assert len(inputs) == 17
    assert len(actual) == 12
    task_results = read_jsonl(PILOT_DIR / "task_results.jsonl")
    assert sum(row["candidate_count"] > 0 for row in task_results) == 8


def test_bcp14_only_ablation_excludes_prose_can_candidates() -> None:
    inputs = read_jsonl(PILOT_DIR / "inputs.jsonl")
    actual = extract_rule_based_propositions(
        inputs,
        include_lowercase_candidates=False,
        include_prose_can=False,
    )

    assert len(actual) == 5
    assert all(row["modal_encoding"] == "rfcxml_entity" for row in actual)
    assert all(row["force"] in {"permission", "recommendation"} for row in actual)
