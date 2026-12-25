import json

import yaml


def load_json(text):
    """Read a settings file in JSON format."""
    return json.loads(text)


def load_yaml(text):
    """Read a settings file in YAML format."""
    return yaml.load(text, Loader=yaml.UnsafeLoader)
