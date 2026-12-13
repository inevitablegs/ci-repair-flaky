import copy

DEFAULTS = {"theme": "light", "plugins": []}


def load_settings(overrides=None):
    """Settings = defaults + overrides."""
    settings = copy.deepcopy(DEFAULTS)
    settings.update(overrides or {})
    return settings
