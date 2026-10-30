"""Turn a tool response into a stable string so two responses can be compared exactly."""

import json


def _normalize(value):
    if isinstance(value, float):
        return round(value, 6)
    if isinstance(value, dict):
        return {str(k): _normalize(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [_normalize(v) for v in value]
    return value


def canonicalize(value):
    return json.dumps(_normalize(value), sort_keys=True, separators=(",", ":"))
