# Fontes engine

The Python engine: gathers sources, drafts posts, runs the checks, revises from feedback and publishes approved posts. Runs as run-and-exit Fargate tasks.

## Layout

```
src/fontes/
  cli.py          `fontes` command: job entry point for Fargate tasks
  config.py       settings from environment variables
  models.py       core data types
  plugins/        plugin interfaces and the entry-point registry
  pipeline/       intake, draft, check, revise, publish steps
  store/          DynamoDB (tenant-scoped keys) and S3 artifacts
  providers/      model providers (Anthropic first)
  packs/example/  minimal source pack for docs and tests
```

## Plugins

Pluggable parts are discovered through Python entry points:

| Group | Interface | Built in |
|---|---|---|
| `fontes.providers` | `ModelProvider` | `anthropic` |
| `fontes.packs` | `SourcePack` | `example` |
| `fontes.checkers` | `Checker` | |
| `fontes.publishers` | `Publisher` | |
| `fontes.notifiers` | `Notifier` | |

A source pack in its own package registers like this:

```toml
[project.entry-points."fontes.packs"]
my-pack = "fontes_pack_mine:Pack"
```

## Development

```bash
cd engine
python3 -m venv .venv && . .venv/bin/activate
pip install -e ".[dev]"
pytest
```
