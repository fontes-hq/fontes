from fontes.plugins import JurisdictionPack, ModelProvider, available, load


def test_example_pack_is_registered():
    assert "example" in available("packs")


def test_example_pack_meets_interface():
    pack = load("packs", "example")
    assert isinstance(pack, JurisdictionPack)


def test_example_pack_resolves_citations():
    pack = load("packs", "example")
    found, missing = pack.extract_citations("See Ex. Code 12.345 and Ex. Code 99.999.")
    assert pack.resolve(found).found
    assert not pack.resolve(missing).found


def test_anthropic_provider_meets_interface():
    assert isinstance(load("providers", "anthropic"), ModelProvider)
