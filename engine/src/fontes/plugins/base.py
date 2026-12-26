"""Interfaces every plugin implements. Keep these small and stable."""

from __future__ import annotations

from typing import Any, Protocol, runtime_checkable

from fontes.models import Citation, Draft, Finding, Resolution, SourceDocument, SourceRef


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
class Checker(Protocol):
    """One verification layer run against a draft."""

    name: str

    def check(self, draft: Draft, sources: list[SourceDocument]) -> list[Finding]: ...


@runtime_checkable
class Publisher(Protocol):
    """Delivers an approved post to a tenant's site."""

    name: str

    def publish(self, draft: Draft, config: dict[str, Any]) -> str: ...


@runtime_checkable
class Notifier(Protocol):
    """Sends digests and notices to a tenant's users."""

    name: str

    def send(self, to: list[str], subject: str, body: str) -> None: ...
