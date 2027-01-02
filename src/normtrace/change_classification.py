"""Conservative, inspectable baseline for classifying proposition changes.

This module classifies observed changes in populated proposition dimensions.
It does not infer that a null dimension is absent, nor does it infer the
direction of scope/condition/exception changes from free text alone.
"""
from __future__ import annotations

import hashlib
import re
import unicodedata
from typing import Any, Mapping

from .propositions import (
    compare_proposition_dimensions,
    validate_proposition_record,
)

# Coarse ordering for an explicitly limited baseline. Categories at the same
# level are intentionally not ordered relative to one another.
_FORCE_STRENGTH = {
    "permission": 1,
    "permission_or_option": 1,
    "recommendation": 2,
    "recommendation_against": 2,
    "obligation": 3,
    "prohibition": 3,
}


def _normalise_surface(value: str) -> str:
    value = unicodedata.normalize("NFKC", value).casefold()
    return re.sub(r"\s+", " ", value).strip()


def _force_effect(before_force: str, after_force: str) -> str:
    before_level = _FORCE_STRENGTH.get(before_force)
    after_level = _FORCE_STRENGTH.get(after_force)
    if before_level is None or after_level is None or before_level == after_level:
        return "unresolved"
    return "strengthening" if after_level > before_level else "weakening"


def classify_proposition_change(
    before: Mapping[str, Any],
    after: Mapping[str, Any],
) -> dict[str, Any]:
    """Classify a before/after pair without treating missing fields as absence.

    Both records must use the canonical proposition schema, concern the same
    episode (potentially across documents), and be ordered in time. The result is a deterministic
    baseline prediction, not a probability or a substitute for contextual
    semantic interpretation.
    """
    validate_proposition_record(before)
    validate_proposition_record(after)

    if before["episode_id"] != after["episode_id"]:
        raise ValueError("Propositions must belong to the same episode.")
    if before["proposition_id"] == after["proposition_id"]:
        raise ValueError("Before and after proposition IDs must differ.")
    if before["version_order"] >= after["version_order"]:
        raise ValueError("The after proposition must have a later version_order.")

    comparison = compare_proposition_dimensions(before, after)
    changed = comparison["changed_dimensions"]
    unassessed = comparison["unassessed_dimensions"]
    coverage_complete = not unassessed

    effects: list[dict[str, str]] = []
    if "force" in changed:
        effects.append({
            "dimension": "force",
            "effect": _force_effect(before["force"], after["force"]),
            "before": before["force"],
            "after": after["force"],
        })

    if not changed:
        if coverage_complete:
            dimensional_status = "dimensionally_stable"
            change_class = "dimensionally_stable"
            direction = "no_change_detected"
            classification_status = "deterministic"
        else:
            dimensional_status = "underdetermined"
            change_class = "insufficient_dimension_coverage"
            direction = "unresolved"
            classification_status = "underdetermined"
    elif len(changed) == 1 and changed[0] == "force":
        force_effect = effects[0]["effect"]
        dimensional_status = "dimensionally_changed"
        if force_effect in {"strengthening", "weakening"}:
            change_class = f"force_{force_effect}"
            direction = force_effect
            classification_status = "deterministic_direction"
        else:
            change_class = "force_change_direction_unresolved"
            direction = "unresolved"
            classification_status = "partially_classified"
    elif len(changed) == 1:
        dimensional_status = "dimensionally_changed"
        change_class = f"{changed[0]}_change"
        direction = "unresolved"
        classification_status = "partially_classified"
    else:
        dimensional_status = "dimensionally_changed"
        change_class = "multi_dimension_change"
        direction = "unresolved"
        classification_status = "partially_classified"

    digest = hashlib.sha256(
        f"{before['proposition_id']}\\n{after['proposition_id']}\\ndimension_delta_force_hierarchy_v1".encode("utf-8")
    ).hexdigest()[:20]

    return {
        "schema_version": "1.0.0",
        "classification_id": f"CHANGE-{digest}",
        "episode_id": before["episode_id"],
        "before_document_id": before["document_id"],
        "after_document_id": after["document_id"],
        "before_requirement_family_id": before["requirement_family_id"],
        "after_requirement_family_id": after["requirement_family_id"],
        "before_version_id": before["version_id"],
        "after_version_id": after["version_id"],
        "before_proposition_id": before["proposition_id"],
        "after_proposition_id": after["proposition_id"],
        "before_version_order": before["version_order"],
        "after_version_order": after["version_order"],
        "dimensional_status": dimensional_status,
        "change_class": change_class,
        "direction": direction,
        "changed_dimensions": changed,
        "unchanged_dimensions": comparison["unchanged_dimensions"],
        "unassessed_dimensions": unassessed,
        "dimension_coverage_complete": coverage_complete,
        "surface_text_changed": (
            _normalise_surface(before["surface_text"])
            != _normalise_surface(after["surface_text"])
        ),
        "directional_effects": effects,
        "classification_status": classification_status,
        "method": "dimension_delta_force_hierarchy_v1",
        "interpretation_note": (
            "Null dimensions are unassessed, not evidence that a condition, "
            "scope or exception is absent. Only a coarse force hierarchy is "
            "used for directional inference; other dimension changes remain "
            "direction-unresolved pending contextual interpretation. "
            "This pairwise method does not infer proposition splits or merges."
        ),
    }
