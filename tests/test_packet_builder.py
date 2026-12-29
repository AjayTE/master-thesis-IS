import pytest
from src.experiments.build_packets import build_packets, load_packet
from pathlib import Path

def valid_packet():
    return {"episode_id":"E1","sources":[{"source_id":"S1","content_status":"content_acquired","content_text":"Fixes #202 and see https://github.com/httpwg/http-core/issues/202"}],"gold_relationships":[{"source":"S1","target":"S2"}]}

def test_build_packets_masks_relationship_shortcuts():
    rich, masked = build_packets(valid_packet())
    assert rich["condition"] == "A_EVIDENCE_RICH"
    assert "#202" in rich["sources"][0]["content_text"]
    assert "#202" not in masked["sources"][0]["content_text"]
    assert "gold_relationships" not in rich
    assert "canonical_url" not in masked["sources"][0]

def test_packet_builder_rejects_missing_original_content(tmp_path: Path):
    p = tmp_path / "packet.json"
    p.write_text('{"sources":[{"source_id":"S1","content_status":"not_acquired","content_text":null}]}', encoding="utf-8")
    with pytest.raises(ValueError):
        load_packet(p)
