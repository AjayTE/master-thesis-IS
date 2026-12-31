"""Exact versioned proposition evaluation for the adjudicated pilot."""
from __future__ import annotations
import re
from typing import Any

def normalize_surface(text: str) -> str:
    """Remove XML wrapper tags and normalize whitespace; preserve entity tokens."""
    return re.sub(r"\s+", " ", re.sub(r"</?[A-Za-z][^>]*>", " ", text)).strip()

def evaluate_propositions(gold: list[dict[str, Any]], provenance: list[dict[str, Any]], candidates: list[dict[str, Any]], task_results: list[dict[str, Any]]) -> dict[str, Any]:
    prov = {r["proposition_id"]: r["input_id"] for r in provenance}
    by_id = {r["proposition_id"]: r for r in candidates}
    tasks = {r["input_id"]: r.get("candidate_proposition_ids", []) for r in task_results}
    if len(prov) != len(provenance) or len(by_id) != len(candidates) or len(tasks) != len(task_results):
        raise ValueError("Duplicate provenance, candidate, or task identifiers")
    remaining = set(by_id)
    matches, missed = [], []
    for target in gold:
        input_id = prov.get(target["proposition_id"])
        if input_id is None:
            raise ValueError(f"Missing provenance for {target['proposition_id']}")
        found = None
        for cid in tasks.get(input_id, []):
            if cid not in by_id:
                raise ValueError(f"Task references unknown candidate {cid}")
            candidate = by_id[cid]
            if cid in remaining and candidate.get("version_id") == target.get("version_id") and normalize_surface(candidate["surface_text"]) == normalize_surface(target["surface_text"]):
                found = candidate
                break
        if found is None:
            missed.append(target["proposition_id"])
        else:
            remaining.remove(found["proposition_id"])
            matches.append((target, found))
    tp, fp, fn = len(matches), len(remaining), len(missed)
    precision = tp / (tp + fp) if tp + fp else None
    recall = tp / (tp + fn) if tp + fn else None
    f1 = 2 * precision * recall / (precision + recall) if precision is not None and recall is not None and precision + recall else None
    fields = {}
    for field in ("actor", "action", "object", "scope", "condition", "polarity", "exception"):
        applicable = [(g, p) for g, p in matches if g.get(field) is not None]
        populated = sum(p.get(field) is not None for _, p in applicable)
        fields[field] = {"gold_non_null": len(applicable), "predicted_non_null": populated, "coverage": populated / len(applicable) if applicable else None}
    force_correct = sum(g.get("force") == p.get("force") for g, p in matches)
    return {"evaluation_unit":"versioned_proposition_exact_surface_match", "matching":"same source input + version + XML-tag-stripped whitespace-normalized exact surface; one-to-one", "gold_propositions":len(gold), "system_candidates":len(candidates), "tp":tp, "fp":fp, "fn":fn, "precision":precision, "recall":recall, "f1":f1, "exact_span_match_rate":tp/len(gold) if gold else None, "force_correct":force_correct, "force_accuracy_on_exact_span_matches":force_correct/tp if tp else None, "field_coverage":fields, "false_positive_candidate_ids":sorted(remaining), "false_negative_gold_ids":missed, "force_mismatches":[{"gold":g["proposition_id"],"candidate":p["proposition_id"],"expected":g.get("force"),"predicted":p.get("force")} for g,p in matches if g.get("force") != p.get("force")]}