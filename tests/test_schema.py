import pytest
from pydantic import ValidationError
from src.schemas.traceability import EvidenceItem, EvidenceKind, TraceabilityEpisode

def minimal_episode():
    return {
        "episode_id": "TEST-EPISODE-001",
        "title": "Test episode",
        "issues": [{"issue_id": "ISSUE-1", "title": "Test issue", "role": "original_issue", "opened_on": "2020-01-01"}],
        "sources": [{"source_id": "SRC-1", "source_type": "github_issue", "title": "Test source", "acquisition_status": "content_acquired"}],
        "evidence": [{"evidence_id": "EV-1", "source_id": "SRC-1", "locator": "body", "evidence_kind": "verbatim_excerpt", "excerpt": "Exact source text"}]
    }

def test_minimal_episode_validates():
    model = TraceabilityEpisode.model_validate(minimal_episode())
    assert model.episode_id == "TEST-EPISODE-001"

def test_unknown_evidence_reference_rejected():
    data = minimal_episode()
    data["issues"][0]["evidence_ids"] = ["DOES-NOT-EXIST"]
    with pytest.raises(ValidationError):
        TraceabilityEpisode.model_validate(data)

def test_explicit_relationship_requires_evidence():
    data = minimal_episode()
    data["relationships"] = [{"relationship_id":"REL-1","source_entity_id":"ISSUE-1","relationship_type":"related_to","target_entity_id":"SRC-1","basis":"explicit","evidence_ids":[]}]
    with pytest.raises(ValidationError):
        TraceabilityEpisode.model_validate(data)

def test_verbatim_excerpt_cannot_be_empty():
    with pytest.raises(ValidationError):
        EvidenceItem(evidence_id="EV-2", source_id="SRC-1", locator="body", evidence_kind=EvidenceKind.VERBATIM_EXCERPT)
