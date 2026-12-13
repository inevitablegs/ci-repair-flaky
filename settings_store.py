import copy

DEFAULTS = {"theme": "light", "plugins": []}


def load_settings(overrides=None):
    """Settings = defaults + overrides."""
    settings = copy.deepcopy(DEFAULTS)
    settings.update(overrides or {})
    return settings


def enable_plugin(settings, name):
    settings["plugins"].append(name)
    return settings
