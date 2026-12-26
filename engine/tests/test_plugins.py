from fontes.plugins import ModelProvider, PublishPack, SourcePack, available, load


def test_builtin_plugins_are_registered():
    assert "example" in available("source_packs")
    assert "git" in available("publish_packs")
    assert "anthropic" in available("providers")


def test_example_pack_meets_interface():
    assert isinstance(load("source_packs", "example"), SourcePack)


def test_example_pack_resolves_citations():
    pack = load("source_packs", "example")
    found, missing = pack.extract_citations("See Ex. Code 12.345 and Ex. Code 99.999.")
    assert pack.resolve(found).found
    assert not pack.resolve(missing).found


def test_git_pack_meets_interface():
    assert isinstance(load("publish_packs", "git"), PublishPack)


def test_anthropic_provider_meets_interface():
    assert isinstance(load("providers", "anthropic"), ModelProvider)
