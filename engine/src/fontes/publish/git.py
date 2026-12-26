"""Git publish pack: commits an approved post as a Markdown file to the tenant's site repo.

The site's own CI builds and deploys. Fontes never deploys the site.

Config keys (per tenant):
    repo_url        clone URL (credentials come from the environment, e.g. an SSH deploy key)
    branch          target branch, default "main"
    path_template   file path inside the repo, default "content/blog/{slug}.md"
    mode            "commit" (push to branch) or "pr" (not implemented yet)
    author_name     commit author, default "Fontes"
    author_email    commit author email, default "fontes@localhost"
    message         commit message template, default "Publish: {title}"
"""

from __future__ import annotations

import re
import subprocess
import tempfile
from pathlib import Path
from typing import Any

from fontes.models import ApprovedPost, PublishResult
from fontes.publish.render import render_markdown

_SLUG = re.compile(r"^[a-z0-9][a-z0-9-]*$")


class GitPublishPack:
    name = "git"

    def publish(self, post: ApprovedPost, config: dict[str, Any]) -> PublishResult:
        mode = config.get("mode", "commit")
        if mode != "commit":
            raise NotImplementedError(f"git publish mode {mode!r} is not implemented yet")
        if not _SLUG.match(post.slug):
            raise ValueError(f"invalid slug: {post.slug!r}")

        branch = config.get("branch", "main")
        rel_path = config.get("path_template", "content/blog/{slug}.md").format(slug=post.slug)
        message = config.get("message", "Publish: {title}").format(title=post.title)
        author = [
            "-c", f"user.name={config.get('author_name', 'Fontes')}",
            "-c", f"user.email={config.get('author_email', 'fontes@localhost')}",
        ]  # fmt: skip

        with tempfile.TemporaryDirectory(prefix="fontes-git-") as tmp:
            repo = Path(tmp) / "repo"
            _git("clone", "--depth", "1", "--branch", branch, config["repo_url"], str(repo))

            target = (repo / rel_path).resolve()
            if not target.is_relative_to(repo.resolve()):
                raise ValueError(f"path escapes the repository: {rel_path!r}")
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(render_markdown(post), encoding="utf-8")

            _git("add", rel_path, cwd=repo)
            if _git("status", "--porcelain", cwd=repo).strip() == "":
                sha = _git("rev-parse", "HEAD", cwd=repo).strip()
                return PublishResult(location=rel_path, revision=sha)

            _git(*author, "commit", "-m", message, cwd=repo)
            _git("push", "origin", f"HEAD:{branch}", cwd=repo)
            sha = _git("rev-parse", "HEAD", cwd=repo).strip()
            return PublishResult(location=rel_path, revision=sha)


def _git(*args: str, cwd: Path | None = None) -> str:
    result = subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True, text=True)
    return result.stdout
