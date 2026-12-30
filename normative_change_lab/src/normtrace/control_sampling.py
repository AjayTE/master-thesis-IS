"""Deterministic, source-verified RFCXML passage sampling."""
from __future__ import annotations

import hashlib
import json
import re
from collections import Counter
from typing import Any, Mapping, Sequence

SAMPLING_SEED = "normtrace-control-sampling-v1"
STRATA = ("descriptive_control", "ambiguous_modal", "implicit_normative_boundary")
QUOTAS = {"descriptive_control": 2, "ambiguous_modal": 2, "implicit_normative_boundary": 1}
SOURCES = {
    "HTTP-003": {
        "commit": "5c377a6f720fef7e485ae59282399e0770d119ea",
        "date": "2020-11-12T05:36:14Z",
        "file": "draft-ietf-httpbis-cache-latest.xml",
        "title": "HTTP Caching",
        "sha256": "41d7bec0de7b88628c4680fa1bf1d3ca4ea09aa21ee1130fb616f4a6e3a5dc1a",
        "exclude": ("validation.response", "intro.requirements"),
    },
    "HTTP-004": {
        "commit": "efb66fc82a3fc8402eed7521d6cf0b198d989448",
        "date": "2019-09-04T04:48:23Z",
        "file": "draft-ietf-httpbis-semantics-latest.xml",
        "title": "HTTP Semantics",
        "sha256": "68c35c3483caea0c60dd32b021f42a56d87d034bac9e9c0ee4936da95679a7c3",
        "exclude": ("uri", "http.uri", "https.uri", "intro.requirements"),
    },
}
TOKEN = re.compile(r"<!--[\\s\\S]*?-->|<\\?[\\s\\S]*?\\?>|</?section\\b[^>]*>|</?t\\b[^>]*>", re.I)
ATTR = re.compile(r"""([A-Za-z_:][\\w:.-]*)\\s*=\\s*(?:"([^"]*)"|'([^']*)')""")
BCP14 = re.compile(r"&(?:MUST|MUST-NOT|MAY|SHOULD|SHOULD-NOT|RECOMMENDED|NOT-RECOMMENDED|OPTIONAL|REQUIRED|SHALL|SHALL-NOT);")
MODAL = re.compile(r"\\b(?:can|could|may|might|should|must|need to|needs to|ought to|able to)\\b")
BOUNDARY = re.compile(r"\\b(?:required|requirement|necessary|prohibited|permitted|at least|only if|only when|not permitted|expected to)\\b", re.I)
START = re.compile(r"""^[A-Z0-9“"’'(]""")
END = re.compile(r"""[.!?]["'’”)]?$""")


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def canonical_json(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def render_jsonl(rows: Sequence[Mapping[str, Any]]) -> str:
    return "".join(canonical_json(row) + "\\n" for row in rows)


def _doctype_end(text: str) -> int:
    start = text.find("<!DOCTYPE")
    if start < 0:
        return 0
    depth, quote = 0, None
    for i in range(start, len(text)):
        c = text[i]
        if quote:
            if c == quote:
                quote = None
        elif c in {"'", '"'}:
            quote = c
        elif c == "[":
            depth += 1
        elif c == "]":
            depth = max(0, depth - 1)
        elif c == ">" and depth == 0:
            return i + 1
    raise ValueError("Unterminated XML DOCTYPE.")


def _attrs(tag: str) -> dict[str, str]:
    return {m.group(1): (m.group(2) if m.group(2) is not None else m.group(3))
            for m in ATTR.finditer(tag)}


def _plain(fragment: str) -> str:
    text = re.sub(r"<!--[\\s\\S]*?-->", " ", fragment)
    text = re.sub(r"<[^>]+>", " ", text)
    for old, new in (("&amp;", "&"), ("&lt;", "<"), ("&gt;", ">"),
                     ("&quot;", '"'), ("&apos;", "'")):
        text = text.replace(old, new)
    text = re.sub(r"&([A-Z][A-Z-]*);", r" \\1 ", text)
    text = re.sub(r"&#(?:x[0-9A-Fa-f]+|[0-9]+);", " ", text)
    return re.sub(r"\\s+", " ", text).strip()


def parse_rfcxml_paragraphs(xml: str) -> list[dict[str, Any]]:
    """Extract exact <t> contents, nearest anchored section and source lines."""
    if not isinstance(xml, str) or not xml:
        raise ValueError("XML source must be a non-empty string.")
    offset = _doctype_end(xml)
    source = xml[offset:]
    stack: list[dict[str, str]] = []
    opened: dict[str, Any] | None = None
    output = []
    for m in TOKEN.finditer(source):
        tag = m.group()
        if tag.startswith("<!--") or tag.startswith("<?"):
            continue
        if re.match(r"<section\\b", tag, re.I):
            a = _attrs(tag)
            stack.append({"anchor": a.get("anchor", ""), "title": a.get("title", "")})
        elif re.fullmatch(r"</section\\s*>", tag, re.I):
            if not stack:
                raise ValueError("Unbalanced section close tag.")
            stack.pop()
        elif re.match(r"<t\\b", tag, re.I):
            if opened is not None:
                raise ValueError("Nested RFCXML t elements are unsupported.")
            section = next((s for s in reversed(stack) if s["anchor"]), {"anchor": "", "title": ""})
            opened = {"start": m.end(), "section": dict(section)}
        elif re.fullmatch(r"</t\\s*>", tag, re.I):
            if opened is None:
                raise ValueError("Closing t tag without opening t tag.")
            raw = source[opened["start"]:m.start()]
            lead = len(raw) - len(raw.lstrip())
            trail = len(raw) - len(raw.rstrip())
            absolute_start = offset + opened["start"] + lead
            absolute_end = offset + m.start() - trail
            line_start = xml.count("\\n", 0, absolute_start) + 1
            line_end = xml.count("\\n", 0, max(absolute_start, absolute_end - 1)) + 1
            output.append({
                "source_text": raw,
                "section_anchor": opened["section"]["anchor"],
                "section_title": opened["section"]["title"],
                "line_start": line_start,
                "line_end": line_end,
            })
            opened = None
    if opened is not None:
        raise ValueError("Unclosed RFCXML t element.")
    return output


def classify_sampling_stratum(fragment: str) -> str | None:
    """Assign a lexical sampling stratum, not normative status or a gold label."""
    if BCP14.search(fragment):
        return None
    text = _plain(fragment)
    if MODAL.search(text):
        return "ambiguous_modal"
    if BOUNDARY.search(text):
        return "implicit_normative_boundary"
    return "descriptive_control"


def is_eligible_passage(
    item: Mapping[str, Any], *, excluded_sections: Sequence[str] = (),
) -> bool:
    anchor = item.get("section_anchor")
    raw = item.get("source_text")
    if not isinstance(anchor, str) or not anchor or anchor in set(excluded_sections):
        return False
    if not isinstance(raw, str) or not raw.strip():
        return False
    text = _plain(raw)
    words = text.split()
    return (
        15 <= len(words) <= 50
        and bool(START.search(text))
        and bool(END.search(text))
    )


def _rank(episode: str, commit: str, section: str, line: int) -> str:
    return sha256_text(f"{SAMPLING_SEED}\\0{episode}\\0{commit}\\0{section}\\0{line}")


def select_ranked_passages(
    paragraphs: Sequence[Mapping[str, Any]], *, episode: str, commit: str,
    excluded_sections: Sequence[str] = (), quotas: Mapping[str, int] = QUOTAS,
) -> tuple[list[dict[str, Any]], dict[str, int]]:
    pools = {name: [] for name in STRATA}
    for item in paragraphs:
        if not is_eligible_passage(item, excluded_sections=excluded_sections):
            continue
        stratum = classify_sampling_stratum(str(item["source_text"]))
        if stratum is None:
            continue
        row = dict(item)
        row["sampling_stratum"] = stratum
        row["word_count"] = len(_plain(str(item["source_text"])).split())
        row["rank_sha256"] = _rank(episode, commit, str(item["section_anchor"]), int(item["line_start"]))
        pools[stratum].append(row)
    counts = {name: len(pools[name]) for name in STRATA}
    selected = []
    for name in STRATA:
        ranked = sorted(pools[name], key=lambda x: (x["rank_sha256"], x["line_start"]))
        selected.extend(ranked[:quotas.get(name, 0)])
    return selected, counts


def build_independent_passage_controls(
    source_documents: Mapping[str, str],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Create shared-extractor inputs and a separate, researcher-facing manifest."""
    if set(source_documents) != set(SOURCES):
        raise ValueError("Exactly HTTP-003 and HTTP-004 source files are required.")
    rows, selected_manifest, source_manifest = [], [], {}
    stratum_counts, episode_counts, word_counts = Counter(), Counter(), Counter()
    for episode in ("HTTP-003", "HTTP-004"):
        spec = SOURCES[episode]
        xml = source_documents[episode]
        digest = sha256_text(xml)
        if digest != spec["sha256"]:
            raise ValueError(f"Full source SHA-256 mismatch for {episode}: {digest}")
        selected, pool_counts = select_ranked_passages(
            parse_rfcxml_paragraphs(xml), episode=episode, commit=spec["commit"],
            excluded_sections=spec["exclude"],
        )
        if len(selected) != sum(QUOTAS.values()):
            raise ValueError(f"Unexpected selected count for {episode}: {len(selected)}")
        blob = f"https://github.com/httpwg/http-core/blob/{spec['commit']}/{spec['file']}"
        raw_url = f"https://raw.githubusercontent.com/httpwg/http-core/{spec['commit']}/{spec['file']}"
        source_manifest[episode] = {
            "document_title": spec["title"], "document_id": spec["file"],
            "commit_sha": spec["commit"], "version_date": spec["date"],
            "source_xml_sha256": digest, "source_xml_char_count": len(xml),
            "source_url": raw_url, "document_uri": blob,
            "excluded_section_anchors": list(spec["exclude"]),
            "eligible_pool_counts": pool_counts,
        }
        for item in selected:
            n = sum(1 for row in rows if row["episode_id"] == episode) + 1
            input_id = f"{episode}-PASSAGE-{n:03d}"
            text = item["source_text"]
            row = {
                "input_id": input_id, "episode_id": episode,
                "document_id": spec["file"], "version_id": spec["commit"],
                "version_order": 0, "document_uri": blob,
                "document_locator": f"{item['section_anchor']}#L{item['line_start']}-L{item['line_end']}",
                "source_text": text, "source_text_sha256": sha256_text(text),
                "source_record_ids": [], "evidence_ids": [],
                "commit_sha": spec["commit"], "version_date": spec["date"],
                "section": item["section_anchor"],
            }
            rows.append(row)
            stratum_counts[item["sampling_stratum"]] += 1
            episode_counts[episode] += 1
            word_counts[episode] += item["word_count"]
            selected_manifest.append({
                "input_id": input_id, "sampling_stratum": item["sampling_stratum"],
                "rank_sha256": item["rank_sha256"], "section_anchor": item["section_anchor"],
                "line_start": item["line_start"], "line_end": item["line_end"],
                "word_count": item["word_count"], "source_text_sha256": row["source_text_sha256"],
            })
    manifest = {
        "schema_version": "1.0.0",
        "dataset_id": "normtrace-independent-passage-controls-v1",
        "dataset_status": "independently_sampled_development_control_pilot_not_benchmark",
        "sampling_seed": SAMPLING_SEED,
        "sampling_unit": "complete_rfcxml_t_paragraph",
        "source_document_count": len(source_manifest),
        "input_record_count": len(rows),
        "episode_counts": dict(sorted(episode_counts.items())),
        "sampling_stratum_counts": {name: stratum_counts.get(name, 0) for name in STRATA},
        "stratum_quotas_per_source_document": dict(QUOTAS),
        "word_count_by_source_document": dict(sorted(word_counts.items())),
        "source_documents": source_manifest,
        "selected_passages": selected_manifest,
        "input_jsonl_sha256": sha256_text(render_jsonl(rows)),
        "human_gold_label_count": 0, "gold_negative_count": 0,
        "model_inference_performed": False,
        "interpretation_note": (
            "Passages were selected independently of the seven existing proposition seed "
            "records at the passage-selection stage, from pinned source documents after "
            "excluding known seed-positive sections. Lexical strata are sampling aids, not "
            "semantic labels. Some boundary or modal passages may themselves express "
            "normative requirements. No passage is labelled positive or negative; there "
            "are no human gold labels. This stratified pilot from two purposively selected "
            "HTTP Core documents is not population-representative and is not a benchmark."
        ),
    }
    return rows, manifest
