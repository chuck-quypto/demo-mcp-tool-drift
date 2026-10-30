"""Build schema-valid probe inputs from a tool's JSON input schema."""

from probe_drift.canonical import canonicalize

SAMPLES_BY_TYPE = {
    "string": ["", "probe"],
    "integer": [0, 7, 12, 42],
    "number": [0.0, 2.5],
    "boolean": [True, False],
}


def _samples(prop):
    if "enum" in prop:
        return list(prop["enum"])
    return SAMPLES_BY_TYPE.get(prop.get("type"), [])


def make_probes(schema):
    """Return a deterministic list of argument dicts.

    Every probe carries all required fields. Each optional or required field is also varied
    through its sample values, one field at a time, so each sample value gets exercised.
    """
    props = schema.get("properties", {})
    required = schema.get("required", [])

    base = {}
    for name in required:
        samples = _samples(props.get(name, {}))
        if samples:
            base[name] = samples[0]

    probes = [dict(base)]
    for name, prop in props.items():
        for value in _samples(prop):
            probes.append({**base, name: value})

    seen = set()
    unique = []
    for probe in probes:
        key = canonicalize(probe)
        if key not in seen:
            seen.add(key)
            unique.append(probe)
    return unique
