"""Anthropic API model provider. Requires the `anthropic` extra."""

from __future__ import annotations

from typing import Any

DEFAULT_MODEL = "claude-opus-5-6"


class AnthropicProvider:
    name = "anthropic"

    def __init__(self, model: str = DEFAULT_MODEL) -> None:
        self.model = model

    def complete(
        self,
        *,
        system: str,
        messages: list[dict[str, Any]],
        model: str | None = None,
        max_tokens: int = 4096,
    ) -> str:
        raise NotImplementedError("Anthropic provider is not implemented yet")
