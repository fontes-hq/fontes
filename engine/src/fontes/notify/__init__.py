"""Notifications (digests and notices). Internal for now; may become a plugin type later."""

from __future__ import annotations

from typing import Protocol


class Notifier(Protocol):
    name: str

    def send(self, to: list[str], subject: str, body: str) -> None: ...
