from settings_store import enable_plugin, load_settings


def test_enable_plugin():
    s = enable_plugin(load_settings(), "git")
    assert s["plugins"] == ["git"]
