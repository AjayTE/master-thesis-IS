"""Conservative detection of BCP 14 surface forms and candidate normative sentences.

This module deliberately does not equate keyword presence with a normative label.
It returns evidence-bearing spans for human/model review.
"""
from __future__ import annotations

import re
from dataclasses import asdict, dataclass

# Longest-first prevents matching component words inside multi-word terms.
# The list covers the BCP 14 key words defined by RFC 2119/RFC 8174.
_BCP14_TERMS = (
    "NOT RECOMMENDED",
    "MUST NOT",
    "SHOULD NOT",
    "SHALL NOT",
    "RECOMMENDED",
    "REQUIRED",
    "MUST",
    "SHOULD",
    "SHALL",
    "MAY",
    "OPTIONAL",
)
_BCP14_ALTERNATION = "|".join(re.escape(term) for term in _BCP14_TERMS)
# RFCXML encodes multi-word BCP 14 terms as hyphenated entities.
# Match entities before plain text so &SHOULD-NOT; cannot degrade to SHOULD.
XML_ENTITY_TO_TERM = {
    "&NOT-RECOMMENDED;": "NOT RECOMMENDED",
    "&MUST-NOT;": "MUST NOT",
    "&SHOULD-NOT;": "SHOULD NOT",
    "&SHALL-NOT;": "SHALL NOT",
    "&RECOMMENDED;": "RECOMMENDED",
    "&REQUIRED;": "REQUIRED",
    "&MUST;": "MUST",
    "&SHOULD;": "SHOULD",
    "&SHALL;": "SHALL",
    "&MAY;": "MAY",
    "&OPTIONAL;": "OPTIONAL",
}
_XML_ENTITY_PATTERN = re.compile(
    "|".join(re.escape(term) for term in sorted(XML_ENTITY_TO_TERM, key=len, reverse=True))
)
BCP14_PATTERN = re.compile(
    rf"(?<![A-Za-z])(?:{_BCP14_ALTERNATION})(?![A-Za-z])"
)
LOWERCASE_CANDIDATE_PATTERN = re.compile(
    rf"(?i)(?<![A-Za-z])(?:{_BCP14_ALTERNATION})(?![A-Za-z])"
)
SENTENCE_SPLIT = re.compile(r"(?<=[.!?])\s+(?=[A-Z0-9\"'])")


@dataclass(frozen=True)
class NormativeMention:
    text: str
    start: int
    end: int
    surface: str
    normalized_force: str
    case_status: str
    is_bcp14_surface: bool

    def to_dict(self) -> dict:
        return asdict(self)


def normalize_force(surface: str) -> str:
    """Map a textual or RFCXML BCP 14 surface form to a coarse force class."""
    surface = XML_ENTITY_TO_TERM.get(surface, surface)
    mapping = {
        "MUST": "obligation",
        "REQUIRED": "obligation",
        "SHALL": "obligation",
        "MUST NOT": "prohibition",
        "SHALL NOT": "prohibition",
        "SHOULD": "recommendation",
        "RECOMMENDED": "recommendation",
        "SHOULD NOT": "recommendation_against",
        "NOT RECOMMENDED": "recommendation_against",
        "MAY": "permission",
        "OPTIONAL": "permission_or_option",
    }
    return mapping.get(surface, "unclear")


def sentence_spans(text: str) -> list[tuple[int, int, str]]:
    """Split text conservatively, retaining character offsets."""
    spans: list[tuple[int, int, str]] = []
    start = 0
    for match in SENTENCE_SPLIT.finditer(text):
        end = match.start()
        chunk = text[start:end].strip()
        if chunk:
            left = text.find(chunk, start, end)
            spans.append((left, left + len(chunk), chunk))
        start = match.end()
    tail = text[start:].strip()
    if tail:
        left = text.find(tail, start)
        spans.append((left, left + len(tail), tail))
    return spans


def extract_mentions(text: str, include_lowercase_candidates: bool = True) -> list[NormativeMention]:
    """Extract uppercase BCP 14 surface terms and optionally case variants.

    Offsets always refer to the original input. Overlapping matches are deduplicated.
    Uppercase matches are identified as BCP 14 surfaces. Lowercase/mixed-case
    matches are candidates only: their appearance in prose does not establish
    normative force.
    """
    found: dict[tuple[int, int], NormativeMention] = {}
    entity_spans: list[tuple[int, int]] = []
    for match in _XML_ENTITY_PATTERN.finditer(text):
        surface = match.group(0)
        entity_spans.append((match.start(), match.end()))
        found[(match.start(), match.end())] = NormativeMention(
            text=surface,
            start=match.start(),
            end=match.end(),
            surface=surface,
            normalized_force=normalize_force(surface),
            case_status="xml_entity",
            is_bcp14_surface=True,
        )
    for match in BCP14_PATTERN.finditer(text):
        if any(start < match.end() and match.start() < end for start, end in entity_spans):
            continue
        surface = match.group(0)
        found[(match.start(), match.end())] = NormativeMention(
            text=text[match.start():match.end()],
            start=match.start(),
            end=match.end(),
            surface=surface,
            normalized_force=normalize_force(surface),
            case_status="uppercase",
            is_bcp14_surface=True,
        )
    if include_lowercase_candidates:
        for match in LOWERCASE_CANDIDATE_PATTERN.finditer(text):
            if any(start < match.end() and match.start() < end for start, end in entity_spans):
                continue
            key = (match.start(), match.end())
            if key in found:
                continue
            surface = match.group(0)
            found[key] = NormativeMention(
                text=surface,
                start=match.start(),
                end=match.end(),
                surface=surface,
                # Lowercase/mixed-case text can be ordinary prose. Preserve it
                # as a candidate, but do not assign BCP 14 force automatically.
                normalized_force="unclear",
                case_status="lowercase_or_mixed",
                is_bcp14_surface=False,
            )
    return [found[key] for key in sorted(found)]


def extract_candidate_sentences(text: str) -> list[dict]:
    """Return sentences containing uppercase BCP 14 terms or case variants."""
    results = []
    mentions = extract_mentions(text)
    for start, end, sentence in sentence_spans(text):
        local = [m for m in mentions if start <= m.start and m.end <= end]
        if not local:
            continue
        results.append({
            "start": start,
            "end": end,
            "text": sentence,
            "mentions": [m.to_dict() for m in local],
            "requires_contextual_review": True,
        })
    return results
