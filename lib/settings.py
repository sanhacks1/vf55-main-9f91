import json


def load_json(text):
    """Read a settings file in JSON format."""
    return json.loads(text)
