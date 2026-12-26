"""Discovers plugins through Python entry points."""

from __future__ import annotations

from importlib.metadata import entry_points
from typing import Any

GROUPS = {
    "providers": "fontes.providers",
    "source_packs": "fontes.source_packs",
    "publish_packs": "fontes.publish_packs",
}


def available(kind: str) -> list[str]:
    """Names registered for a plugin kind, e.g. available("source_packs")."""
    return sorted(ep.name for ep in entry_points(group=GROUPS[kind]))


def load(kind: str, name: str, **kwargs: Any) -> Any:
    """Load and instantiate the plugin `name` of the given kind."""
    matches = [ep for ep in entry_points(group=GROUPS[kind]) if ep.name == name]
    if not matches:
        raise LookupError(f"No {kind} plugin named {name!r}. Available: {available(kind)}")
    return matches[0].load()(**kwargs)
