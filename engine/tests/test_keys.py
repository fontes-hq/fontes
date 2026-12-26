import pytest

from fontes.store import keys


def test_every_key_is_tenant_scoped():
    for item in (
        keys.tenant("t1"),
        keys.post("t1", "p1"),
        keys.version("t1", "p1", 3),
        keys.comment("t1", "p1", "2026-01-01T00:00:00Z"),
    ):
        assert item["pk"] == "TENANT#t1"
    assert keys.queue("t1", "in_review", "x")["gsi1pk"].startswith("TENANT#t1#")
    assert keys.artifact_prefix("t1") == "tenants/t1/"


@pytest.mark.parametrize("bad", ["", "a#b"])
def test_rejects_bad_tenant_ids(bad):
    with pytest.raises(ValueError):
        keys.post(bad, "p1")
