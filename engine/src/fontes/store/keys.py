"""DynamoDB key builders. Every item key starts with the tenant id."""

from __future__ import annotations


def _tenant(tenant_id: str) -> str:
    if not tenant_id or "#" in tenant_id:
        raise ValueError("tenant_id must be non-empty and must not contain '#'")
    return f"TENANT#{tenant_id}"


def tenant(tenant_id: str) -> dict[str, str]:
    return {"pk": _tenant(tenant_id), "sk": "TENANT"}


def post(tenant_id: str, post_id: str) -> dict[str, str]:
    return {"pk": _tenant(tenant_id), "sk": f"POST#{post_id}"}


def version(tenant_id: str, post_id: str, n: int) -> dict[str, str]:
    return {"pk": _tenant(tenant_id), "sk": f"POST#{post_id}#VER#{n:04d}"}


def comment(tenant_id: str, post_id: str, ts: str) -> dict[str, str]:
    return {"pk": _tenant(tenant_id), "sk": f"POST#{post_id}#CMT#{ts}"}


def queue(tenant_id: str, state: str, sort: str) -> dict[str, str]:
    """GSI1 keys: list a tenant's posts by state."""
    return {"gsi1pk": f"{_tenant(tenant_id)}#STATE#{state}", "gsi1sk": sort}


def artifact_prefix(tenant_id: str) -> str:
    """S3 key prefix for a tenant's artifacts."""
    _tenant(tenant_id)
    return f"tenants/{tenant_id}/"
