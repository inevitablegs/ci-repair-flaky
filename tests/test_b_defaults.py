from settings_store import load_settings


def test_defaults():
    assert load_settings() == {"theme": "light", "plugins": []}


def test_override_theme():
    assert load_settings({"theme": "dark"})["theme"] == "dark"
