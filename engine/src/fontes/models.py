"""Core data types shared by the pipeline and plugins."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date, datetime
from enum import StrEnum


class SourceKind(StrEnum):
    OPINION = "opinion"
    STATUTE = "statute"
    REGULATION = "regulation"


class Verdict(StrEnum):
    GREEN = "green"
    YELLOW = "yellow"
    RED = "red"


class PostState(StrEnum):
    PITCHED = "pitched"
    DRAFTING = "drafting"
    CHECKING = "checking"
    REVISING = "revising"
    HELD_BACK = "held_back"
    IN_REVIEW = "in_review"
    APPROVED = "approved"
    PUBLISHED = "published"
    ARCHIVED = "archived"


@dataclass(frozen=True)
class SourceRef:
    """A pointer to a source a pack can fetch."""

    pack: str
    kind: SourceKind
    id: str


@dataclass
class SourceDocument:
    ref: SourceRef
    title: str
    url: str
    text: str
    fetched_at: datetime
    paragraphs: list[str] = field(default_factory=list)
    court: str | None = None
    case_number: str | None = None
    decided: date | None = None
    published: bool | None = None
    reporter_cite: str | None = None


@dataclass(frozen=True)
class Citation:
    """A citation found in text, before resolution."""

    raw: str
    kind: SourceKind
    span: tuple[int, int]


@dataclass(frozen=True)
class Resolution:
    citation: Citation
    found: bool
    ref: SourceRef | None = None
    note: str = ""


@dataclass
class Claim:
    text: str
    source_tag: str  # e.g. "s1#12": source id and paragraph
    verdict: Verdict | None = None
    notes: list[str] = field(default_factory=list)


@dataclass
class Draft:
    tenant_id: str
    post_id: str
    version: int
    markdown: str
    claims: list[Claim] = field(default_factory=list)


@dataclass(frozen=True)
class Finding:
    checker: str
    verdict: Verdict
    message: str
    claim_index: int | None = None
