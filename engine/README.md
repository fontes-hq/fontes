# Fontes engine

The Python engine: gathers sources, drafts posts, runs the checks, revises from feedback and publishes approved posts. Runs as run-and-exit Fargate tasks.

## Layout

```
src/fontes/
  cli.py          `fontes` command: job entry point for Fargate tasks
  config.py       settings from environment variables
  models.py       core data types
  plugins/        public plugin interfaces and the entry-point registry
  pipeline/       intake, draft, check, revise, publish steps
  checks/         verification checks (internal)
  notify/         digests and notices (internal)
  store/          DynamoDB (tenant-scoped keys) and S3 artifacts
  providers/      model providers (Anthropic first)
  sources/        built-in source packs (example, for docs and tests)
  publish/        built-in publish packs (git, the default)
```

## Plugins

Pluggable parts are discovered through Python entry points:

| Group | Interface | Built in |
|---|---|---|
| `fontes.providers` | `ModelProvider` | `anthropic` |
| `fontes.source_packs` | `SourcePack` | `example` |
| `fontes.publish_packs` | `PublishPack` | `git` (default) |

Checks and notifications are internal interfaces for now.

A pack in its own package registers like this:

```toml
[project.entry-points."fontes.source_packs"]
my-pack = "fontes_pack_mine:Pack"
```

## Git publish pack

On approval, writes the post as Markdown with frontmatter to the tenant's site repo, commits and pushes. The site's own CI builds and deploys.

| Config key | Default |
|---|---|
| `repo_url` | required |
| `branch` | `main` |
| `path_template` | `content/blog/{slug}.md` |
| `mode` | `commit` (`pr` planned) |
| `author_name` / `author_email` | `Fontes` / `fontes@localhost` |
| `message` | `Publish: {title}` |

## Development

```bash
cd engine
python3 -m venv .venv && . .venv/bin/activate
pip install -e ".[dev]"
pytest
```
