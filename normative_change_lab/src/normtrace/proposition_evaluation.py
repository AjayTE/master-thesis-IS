"""Shared, version-aware evaluation for normative proposition extraction methods."""
from __future__ import annotations

import re
from typing import Any

EVALUATION_CONTRACT_VERSION = "1.1.0"
FIELDS = ("actor", "action", "object", "scope", "condition", "polarity", "exception")
UNKNOWN_VALUES = {"", "unclear", "unknown", "unspecified", "n/a", "none", "null"}


def normalize_surface(text: str) -> str:
    """Strip XML wrapper tags and collapse whitespace, preserving entity tokens."""
    return re.sub(r"\\s+", " ", re.sub(r"</?[A-Za-z][^>]*>", " ", text)).strip()


def normalize_value(value: Any) -> str | None:
    """Normalize scalar annotation values for strict, case-insensitive comparison."""
    if value is None:
        return None
    normalized = re.sub(r"\\s+", " ", str(value)).strip().casefold()
    return normalized or None


def informative(value: Any) -> bool:
    normalized = normalize_value(value)
    return normalized is not None and normalized not in UNKNOWN_VALUES


def _ratio(numerator: int, denominator: int) -> float | None:
    return numerator / denominator if denominator else None


def _field_scores(matches: list[tuple[dict[str, Any], dict[str, Any]]]) -> dict[str, Any]:
    results: dict[str, Any] = {}
    for field in FIELDS:
        tp = fp = fn = tn = 0
        gold_non_null = raw_non_null = usable_predicted = covered = 0
        for gold, pred in matches:
            g, p = gold.get(field), pred.get(field)
            g_known, p_known = informative(g), informative(p)
            raw_non_null += p is not None and str(p).strip() != ""
            usable_predicted += p_known
            gold_non_null += g_known
            if g_known and p_known:
                covered += 1
                if normalize_value(g) == normalize_value(p):
                    tp += 1
                else:
                    fp += 1
                    fn += 1
            elif g_known:
                fn += 1
            elif p_known:
                fp += 1
            else:
                tn += 1
        precision = _ratio(tp, tp + fp)
        recall = _ratio(tp, tp + fn)
        f1 = (2 * precision * recall / (precision + recall)) if precision is not None and recall is not None and precision + recall else None
        results[field] = {
            "gold_informative": gold_non_null,
            "predicted_raw_non_null": raw_non_null,
            "predicted_informative": usable_predicted,
            "covered_gold": covered,
            "coverage": _ratio(covered, gold_non_null),
            "exact_value_matches": tp,
            "false_positive": fp,
            "false_negative": fn,
            "true_negative": tn,
            "precision": precision,
            "recall": recall,
            "f1": f1,
            "exact_accuracy_on_gold_informative": _ratio(tp, gold_non_null),
        }
    return results


def _categorical_score(matches: list[tuple[dict[str, Any], dict[str, Any]]], field: str) -> dict[str, Any]:
    confusion: dict[str, dict[str, int]] = {}
    correct = 0
    total = 0
    for gold, pred in matches:
        expected = normalize_value(gold.get(field))
        actual = normalize_value(pred.get(field))
        if expected is None:
            continue
        label = actual if actual is not None else "<missing>"
        confusion.setdefault(expected, {})
        confusion[expected][label] = confusion[expected].get(label, 0) + 1
        total += 1
        correct += expected == actual
    return {
        "n": total,
        "correct": correct,
        "accuracy": _ratio(correct, total),
        "confusion": confusion,
    }


def evaluate_propositions(
    gold: list[dict[str, Any]],
    provenance: list[dict[str, Any]],
    candidates: list[dict[str, Any]],
    task_results: list[dict[str, Any]],
) -> dict[str, Any]:
    """Score one method's run against adjudicated, versioned proposition records.

    Span matching is one-to-one and requires the same source input, immutable
    document version, and XML-tag-stripped/whitespace-normalized exact surface.
    Semantic-field scores are conditional on an exact span match.
    """
    gold_ids = [row["proposition_id"] for row in gold]
    prov_ids = [row["proposition_id"] for row in provenance]
    candidate_ids = [row["proposition_id"] for row in candidates]
    task_ids = [row["input_id"] for row in task_results]
    if len(set(gold_ids)) != len(gold_ids):
        raise ValueError("Duplicate adjudicated proposition_id")
    if len(set(prov_ids)) != len(prov_ids):
        raise ValueError("Duplicate proposition provenance")
    if len(set(candidate_ids)) != len(candidate_ids):
        raise ValueError("Duplicate candidate proposition_id")
    if len(set(task_ids)) != len(task_ids):
        raise ValueError("Duplicate task input_id")

    input_by_gold = {row["proposition_id"]: row["input_id"] for row in provenance}
    candidate_by_id = {row["proposition_id"]: row for row in candidates}
    task_by_input = {row["input_id"]: row.get("candidate_proposition_ids", []) for row in task_results}
    if set(gold_ids) - set(input_by_gold):
        missing = sorted(set(gold_ids) - set(input_by_gold))
        raise ValueError(f"Missing provenance for adjudicated propositions: {missing}")
    for target in gold:
        input_id = input_by_gold[target["proposition_id"]]
        if input_id not in task_by_input:
            raise ValueError(f"Missing task result for gold source input {input_id}")
    for task in task_results:
        for candidate_id in task_by_input[task["input_id"]]:
            if candidate_id not in candidate_by_id:
                raise ValueError(f"Task references unknown candidate {candidate_id}")

    remaining = set(candidate_ids)
    matches: list[tuple[dict[str, Any], dict[str, Any]]] = []
    matched_pairs: list[dict[str, str]] = []
    missed: list[str] = []
    for target in gold:
        input_id = input_by_gold[target["proposition_id"]]
        found = None
        for candidate_id in task_by_input[input_id]:
            candidate = candidate_by_id[candidate_id]
            if (
                candidate_id in remaining
                and candidate.get("version_id") == target.get("version_id")
                and normalize_surface(candidate["surface_text"]) == normalize_surface(target["surface_text"])
            ):
                found = candidate
                break
        if found is None:
            missed.append(target["proposition_id"])
        else:
            remaining.remove(found["proposition_id"])
            matches.append((target, found))
            matched_pairs.append({
                "gold_proposition_id": target["proposition_id"],
                "candidate_proposition_id": found["proposition_id"],
                "input_id": input_id,
            })

    tp, fp, fn = len(matches), len(remaining), len(missed)
    precision = _ratio(tp, tp + fp)
    recall = _ratio(tp, tp + fn)
    f1 = (2 * precision * recall / (precision + recall)) if precision is not None and recall is not None and precision + recall else None
    by_episode: dict[str, dict[str, int]] = {}
    gold_episode = {row["proposition_id"]: row.get("episode_id", "unknown") for row in gold}
    cand_episode = {row["proposition_id"]: row.get("episode_id", "unknown") for row in candidates}
    for episode in sorted(set(gold_episode.values()) | set(cand_episode.values())):
        episode_tp = sum(gold_episode[g["proposition_id"]] == episode for g, _ in matches)
        episode_fn = sum(gold_episode[gid] == episode for gid in missed)
        episode_fp = sum(cand_episode[cid] == episode for cid in remaining)
        ep_precision = _ratio(episode_tp, episode_tp + episode_fp)
        ep_recall = _ratio(episode_tp, episode_tp + episode_fn)
        ep_f1 = (2 * ep_precision * ep_recall / (ep_precision + ep_recall)) if ep_precision is not None and ep_recall is not None and ep_precision + ep_recall else None
        by_episode[episode] = {
            "gold": sum(value == episode for value in gold_episode.values()),
            "candidates": sum(value == episode for value in cand_episode.values()),
            "tp": episode_tp, "fp": episode_fp, "fn": episode_fn,
            "precision": ep_precision, "recall": ep_recall, "f1": ep_f1,
        }

    modal_surface = sum(normalize_value(g.get("modal_surface")) == normalize_value(p.get("modal_surface")) for g, p in matches)
    modal_encoding = sum(g.get("modal_encoding") == p.get("modal_encoding") for g, p in matches)
    contextual_gold = sum(row.get("context_dependency") is not None for row in gold)
    force = _categorical_score(matches, "force")
    return {
        "evaluation_contract_version": EVALUATION_CONTRACT_VERSION,
        "evaluation_unit": "versioned_proposition_exact_surface_match",
        "matching": "same source input + immutable version_id + one-to-one XML-tag-stripped, whitespace-normalized exact surface",
        "semantic_field_scores_are_conditional_on_exact_span_match": True,
        "gold_propositions": len(gold),
        "system_candidates": len(candidates),
        "tp": tp, "fp": fp, "fn": fn,
        "precision": precision, "recall": recall, "f1": f1,
        "exact_span_match_rate": _ratio(tp, len(gold)),
        "modal_surface_exact": {"correct": modal_surface, "n": tp, "accuracy": _ratio(modal_surface, tp)},
        "modal_encoding_exact": {"correct": modal_encoding, "n": tp, "accuracy": _ratio(modal_encoding, tp)},
        "force": force,
        "field_scores": _field_scores(matches),
        "contextual_gold_propositions": contextual_gold,
        "by_episode": by_episode,
        "matched_pairs": matched_pairs,
        "false_positive_candidate_ids": sorted(remaining),
        "false_negative_gold_ids": missed,
    }
