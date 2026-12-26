"""Render an approved post as Markdown with YAML frontmatter.

Strings are emitted JSON-quoted, which is valid YAML, so no YAML library is needed.
"""

from __future__ import annotations

import json
from typing import Any

from fontes.models import ApprovedPost


def _value(v: Any) -> str:
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, int | float):
        return str(v)
    if isinstance(v, list | tuple):
        return "[" + ", ".join(_value(x) for x in v) + "]"
    return json.dumps(str(v), ensure_ascii=False)


def frontmatter(post: ApprovedPost) -> dict[str, Any]:
    data: dict[str, Any] = {
        "title": post.title,
        "slug": post.slug,
        "date": post.approved_at.date().isoformat(),
    }
    data.update(post.fields)
    return data


def render_markdown(post: ApprovedPost) -> str:
    lines = ["---"]
    lines += [f"{key}: {_value(val)}" for key, val in frontmatter(post).items()]
    lines += ["---", "", post.body_markdown.rstrip(), ""]
    return "\n".join(lines)
