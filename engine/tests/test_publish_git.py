import subprocess
from datetime import UTC, datetime

import pytest

from fontes.models import ApprovedPost
from fontes.publish.git import GitPublishPack
from fontes.publish.render import render_markdown


def git(*args, cwd=None):
    return subprocess.run(
        ["git", *args], cwd=cwd, check=True, capture_output=True, text=True
    ).stdout


@pytest.fixture
def remote(tmp_path):
    """A bare repo with one commit on main, standing in for a tenant's site repo."""
    bare = tmp_path / "site.git"
    git("init", "--bare", "-b", "main", str(bare))
    seed = tmp_path / "seed"
    git("clone", str(bare), str(seed))
    (seed / "README.md").write_text("site\n")
    git("add", "README.md", cwd=seed)
    git("-c", "user.name=t", "-c", "user.email=t@t", "commit", "-m", "init", cwd=seed)
    git("push", "origin", "HEAD:main", cwd=seed)
    return bare


def post(**overrides):
    data = {
        "tenant_id": "t1",
        "post_id": "p1",
        "version": 1,
        "slug": "sample-post",
        "title": 'A "quoted" title',
        "body_markdown": "Body text.",
        "approved_by": "reviewer-1",
        "approved_at": datetime(2026, 1, 2, tzinfo=UTC),
        "fields": {"tags": ["a", "b"]},
    }
    data.update(overrides)
    return ApprovedPost(**data)


def test_render_markdown():
    text = render_markdown(post())
    assert text.startswith('---\ntitle: "A \\"quoted\\" title"\nslug: "sample-post"\n')
    assert 'date: "2026-01-02"' in text
    assert 'tags: ["a", "b"]' in text
    assert text.endswith("---\n\nBody text.\n")


def test_commit_mode_pushes_file(remote):
    result = GitPublishPack().publish(post(), {"repo_url": str(remote)})
    assert result.location == "content/blog/sample-post.md"
    log = git("log", "--format=%H %an %s", "-1", "main", cwd=remote)
    assert log.startswith(result.revision)
    assert "Fontes Publish: A" in log
    assert "Body text." in git("show", f"main:{result.location}", cwd=remote)


def test_republishing_unchanged_post_makes_no_commit(remote):
    pack = GitPublishPack()
    first = pack.publish(post(), {"repo_url": str(remote)})
    second = pack.publish(post(), {"repo_url": str(remote)})
    assert first.revision == second.revision


@pytest.mark.parametrize("slug", ["../escape", "Bad Slug", ""])
def test_rejects_bad_slugs(remote, slug):
    with pytest.raises(ValueError):
        GitPublishPack().publish(post(slug=slug), {"repo_url": str(remote)})


def test_rejects_path_escape(remote):
    with pytest.raises(ValueError):
        GitPublishPack().publish(post(), {"repo_url": str(remote), "path_template": "../{slug}.md"})


def test_pr_mode_not_implemented(remote):
    with pytest.raises(NotImplementedError):
        GitPublishPack().publish(post(), {"repo_url": str(remote), "mode": "pr"})
