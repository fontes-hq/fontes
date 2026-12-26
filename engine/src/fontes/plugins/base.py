"""Public plugin interfaces. Keep these small and stable."""

from __future__ import annotations

from typing import Any, Protocol, runtime_checkable

from fontes.models import (
    ApprovedPost,
    Citation,
    PublishResult,
    Resolution,
    SourceDocument,
    SourceRef,
)


@runtime_checkable
class ModelProvider(Protocol):
    """A language-model backend (Anthropic API, Amazon Bedrock, ...)."""

    name: str

    def complete(
        self,
        *,
        system: str,
        messages: list[dict[str, Any]],
        model: str | None = None,
        max_tokens: int = 4096,
    ) -> str: ...


@runtime_checkable
class SourcePack(Protocol):
    """Where a domain's sources live and how its citations are found and verified."""

    code: str  # e.g. "my-pack"
    name: str

    def find_sources(self, query: str) -> list[SourceRef]: ...

    def fetch(self, ref: SourceRef) -> SourceDocument: ...

    def extract_citations(self, text: str) -> list[Citation]: ...

    def resolve(self, citation: Citation) -> Resolution: ...


@runtime_checkable
class PublishPack(Protocol):
    """Delivers an approved post to a tenant's site. `config` is the tenant's settings."""

    name: str

    def publish(self, post: ApprovedPost, config: dict[str, Any]) -> PublishResult: ...
