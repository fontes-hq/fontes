"""Settings read from the environment (set by the Fargate task definition)."""

from __future__ import annotations

import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    environment: str
    table: str
    artifacts_bucket: str
    provider: str = "anthropic"

    @classmethod
    def from_env(cls) -> Settings:
        return cls(
            environment=os.environ.get("FONTES_ENVIRONMENT", "dev"),
            table=os.environ["FONTES_TABLE"],
            artifacts_bucket=os.environ["FONTES_ARTIFACTS_BUCKET"],
            provider=os.environ.get("FONTES_PROVIDER", "anthropic"),
        )
