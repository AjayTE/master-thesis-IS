"""Pydantic schema for evidence-grounded standards issue episodes.

Python >= 3.10, Pydantic >= 2.6
"""
from __future__ import annotations
from datetime import date
from enum import Enum
from pydantic import BaseModel, ConfigDict, Field, model_validator

class StrictModel(BaseModel):
    model_config = ConfigDict(extra="forbid", use_enum_values=True)

class SourceType(str, Enum):
    GITHUB_ISSUE = "github_issue"
    GITHUB_ISSUE_COMMENT = "github_issue_comment"
    GITHUB_PULL_REQUEST = "github_pull_request"
    GITHUB_REVIEW_COMMENT = "github_review_comment"
    GITHUB_COMMIT = "github_commit"
    WORKING_GROUP_MINUTES = "working_group_minutes"
    MAILING_LIST_MESSAGE = "mailing_list_message"
    INTERNET_DRAFT = "internet_draft"
    RFC = "rfc"

class AcquisitionStatus(str, Enum):
    NOT_ACQUIRED = "not_acquired"
    METADATA_ONLY = "metadata_only"
    CONTENT_ACQUIRED = "content_acquired"
    CONTENT_VERIFIED = "content_verified"

class EvidenceKind(str, Enum):
    VERBATIM_EXCERPT = "verbatim_excerpt"
    STRUCTURED_METADATA = "structured_metadata"
    DOCUMENT_DIFF = "document_diff"
    HUMAN_SUMMARY = "human_summary"

class VerificationStatus(str, Enum):
    SOURCE_IDENTIFIED = "source_identified"
    CONTENT_INSPECTED = "content_inspected"
    INDEPENDENTLY_VERIFIED = "independently_verified"

class RelationshipBasis(str, Enum):
    EXPLICIT = "explicit"
    DOCUMENTED = "documented"
    INFERRED = "inferred"
    UNKNOWN = "unknown"

class RelationshipType(str, Enum):
    SPLIT_FROM = "split_from"
    MERGED_INTO = "merged_into"
    FIXES = "fixes"
    ADDRESSES = "addresses"
    MODIFIES = "modifies"
    RESPONDS_TO = "responds_to"
    SUPPORTS = "supports"
    CONTRADICTS = "contradicts"
    DERIVED_FROM = "derived_from"
    PUBLISHED_AS = "published_as"
    RELATED_TO = "related_to"

class ArgumentRole(str, Enum):
    CONCERN = "concern"
    SUPPORTING_ARGUMENT = "supporting_argument"
    OBJECTION = "objection"
    COUNTERARGUMENT = "counterargument"
    PROPOSAL = "proposal"
    RESPONSE = "response"
    CLARIFICATION = "clarification"
    DECISION = "decision"

class DispositionLabel(str, Enum):
    DOCUMENTED_CHANGE_INCORPORATED = "documented_change_incorporated"
    PARTIALLY_ADDRESSED = "partially_addressed"
    EXPLICITLY_REJECTED = "explicitly_rejected"
    DEFERRED = "deferred"
    EXPLICITLY_UNRESOLVED = "explicitly_unresolved"
    UNCLEAR = "unclear"
    NOT_TRACEABLE = "not_traceable"

class Confidence(str, Enum):
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"
    NOT_ASSESSED = "not_assessed"

class SourceRecord(StrictModel):
    source_id: str = Field(pattern=r"^[A-Z0-9][A-Z0-9_-]+$")
    source_type: SourceType
    title: str
    canonical_url: str | None = None
    source_date: date | None = None
    acquisition_status: AcquisitionStatus = AcquisitionStatus.NOT_ACQUIRED
    content_sha256: str | None = None
    notes: str | None = None

class EvidenceItem(StrictModel):
    evidence_id: str
    source_id: str
    locator: str = Field(description="Page, section, comment ID, commit SHA, JSON path, or other precise location.")
    evidence_kind: EvidenceKind
    excerpt: str | None = None
    verification_status: VerificationStatus = VerificationStatus.SOURCE_IDENTIFIED
    notes: str | None = None

    @model_validator(mode="after")
    def check_excerpt(self):
        if self.evidence_kind == EvidenceKind.VERBATIM_EXCERPT and not self.excerpt:
            raise ValueError("A verbatim_excerpt must include the exact excerpt text.")
        return self

class ScopeEvent(StrictModel):
    event_id: str
    occurred_on: date | None = None
    scope: list[str]
    description: str
    evidence_ids: list[str] = Field(default_factory=list)

class IssueRecord(StrictModel):
    issue_id: str
    title: str
    role: str = Field(description="For example: original_issue or split_issue.")
    opened_on: date | None = None
    parent_issue_id: str | None = None
    initial_scope: list[str] = Field(default_factory=list)
    scope_history: list[ScopeEvent] = Field(default_factory=list)
    evidence_ids: list[str] = Field(default_factory=list)

class ArgumentRecord(StrictModel):
    argument_id: str
    issue_id: str
    role: ArgumentRole
    summary: str
    message_source_ids: list[str] = Field(default_factory=list)
    evidence_ids: list[str] = Field(default_factory=list)

class EpisodeEvent(StrictModel):
    event_id: str
    occurred_on: date | None = None
    event_type: str
    description: str
    related_entity_ids: list[str] = Field(default_factory=list)
    evidence_ids: list[str] = Field(default_factory=list)

class RelationshipRecord(StrictModel):
    relationship_id: str
    source_entity_id: str
    relationship_type: RelationshipType
    target_entity_id: str
    basis: RelationshipBasis
    confidence: Confidence = Confidence.NOT_ASSESSED
    evidence_ids: list[str] = Field(default_factory=list)
    rationale: str | None = None

class DocumentChange(StrictModel):
    change_id: str
    document_source_id: str
    version: str | None = None
    section: str | None = None
    summary: str
    related_issue_ids: list[str] = Field(default_factory=list)
    evidence_ids: list[str] = Field(default_factory=list)

class IssueDisposition(StrictModel):
    issue_id: str
    label: DispositionLabel
    rationale: str
    confidence: Confidence = Confidence.NOT_ASSESSED
    evidence_ids: list[str] = Field(default_factory=list)

class TraceabilityEpisode(StrictModel):
    schema_version: str = "0.1.0"
    episode_id: str
    title: str
    start_date: date | None = None
    end_date: date | None = None
    issues: list[IssueRecord]
    arguments: list[ArgumentRecord] = Field(default_factory=list)
    events: list[EpisodeEvent] = Field(default_factory=list)
    relationships: list[RelationshipRecord] = Field(default_factory=list)
    document_changes: list[DocumentChange] = Field(default_factory=list)
    dispositions: list[IssueDisposition] = Field(default_factory=list)
    sources: list[SourceRecord]
    evidence: list[EvidenceItem] = Field(default_factory=list)
    uncertainties: list[str] = Field(default_factory=list)
    record_status: str = "draft"

    @model_validator(mode="after")
    def validate_references(self):
        source_ids = {s.source_id for s in self.sources}
        evidence_ids = {e.evidence_id for e in self.evidence}
        issue_ids = {i.issue_id for i in self.issues}
        change_ids = {c.change_id for c in self.document_changes}
        known_entity_ids = issue_ids | source_ids | change_ids
        for ev in self.evidence:
            if ev.source_id not in source_ids:
                raise ValueError(f"Evidence {ev.evidence_id} references unknown source {ev.source_id}.")
        def check_evidence(owner: str, ids: list[str]):
            missing = set(ids) - evidence_ids
            if missing:
                raise ValueError(f"{owner} references unknown evidence IDs: {sorted(missing)}")
        for issue in self.issues:
            check_evidence(issue.issue_id, issue.evidence_ids)
            if issue.parent_issue_id and issue.parent_issue_id not in issue_ids:
                raise ValueError(f"Issue {issue.issue_id} has unknown parent {issue.parent_issue_id}.")
            for item in issue.scope_history:
                check_evidence(item.event_id, item.evidence_ids)
        for arg in self.arguments:
            if arg.issue_id not in issue_ids:
                raise ValueError(f"Argument {arg.argument_id} references unknown issue {arg.issue_id}.")
            check_evidence(arg.argument_id, arg.evidence_ids)
        for event in self.events:
            check_evidence(event.event_id, event.evidence_ids)
        for rel in self.relationships:
            if rel.source_entity_id not in known_entity_ids:
                raise ValueError(f"Relationship {rel.relationship_id} has unknown source entity {rel.source_entity_id}.")
            if rel.target_entity_id not in known_entity_ids:
                raise ValueError(f"Relationship {rel.relationship_id} has unknown target entity {rel.target_entity_id}.")
            check_evidence(rel.relationship_id, rel.evidence_ids)
            if rel.basis == RelationshipBasis.EXPLICIT and not rel.evidence_ids:
                raise ValueError(f"Explicit relationship {rel.relationship_id} requires evidence.")
        for change in self.document_changes:
            if change.document_source_id not in source_ids:
                raise ValueError(f"Document change {change.change_id} references unknown source {change.document_source_id}.")
            if set(change.related_issue_ids) - issue_ids:
                raise ValueError(f"Document change {change.change_id} references an unknown issue.")
            check_evidence(change.change_id, change.evidence_ids)
        for disposition in self.dispositions:
            if disposition.issue_id not in issue_ids:
                raise ValueError(f"Disposition references unknown issue {disposition.issue_id}.")
            check_evidence(f"disposition:{disposition.issue_id}", disposition.evidence_ids)
        return self
