"""Verification checks. Internal for now; may become a plugin type later."""

from __future__ import annotations

from typing import Protocol

from fontes.models import Draft, Finding, SourceDocument


class Checker(Protocol):
    """One verification layer run against a draft."""

    name: str

    def check(self, draft: Draft, sources: list[SourceDocument]) -> list[Finding]: ...
