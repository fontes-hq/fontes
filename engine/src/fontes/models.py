"""Core data types shared by the pipeline and plugins."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from enum import StrEnum
from typing import Any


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
    """A pointer to a source a pack can fetch. `kind` is defined by the pack."""

    pack: str
    kind: str
    id: str


@dataclass
class SourceDocument:
    ref: SourceRef
    title: str
    url: str
    text: str
    fetched_at: datetime
    paragraphs: list[str] = field(default_factory=list)
    # Pack-specific fields (for example an issuing body or a publication date).
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class Citation:
    """A citation found in text, before resolution."""

    raw: str
    kind: str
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


@dataclass(frozen=True)
class ApprovedPost:
    """An approved version of a post, ready for a publish pack."""

    tenant_id: str
    post_id: str
    version: int
    slug: str
    title: str
    body_markdown: str
    approved_by: str
    approved_at: datetime
    # Extra frontmatter fields (for example a byline or a category).
    fields: dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class PublishResult:
    location: str  # where the post landed, e.g. a file path or URL
    revision: str  # e.g. a commit SHA or pull request URL
