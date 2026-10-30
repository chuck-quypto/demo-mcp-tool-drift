"""Capture a trusted reference of a tool's responses, then check later versions against it."""

from probe_drift.canonical import canonicalize
from probe_drift.probes import make_probes


def capture(tool, schema):
    return [
        {"probe": probe, "response": canonicalize(tool(probe))} for probe in make_probes(schema)
    ]


def compare(tool, reference):
    drifted = []
    for entry in reference:
        actual = canonicalize(tool(entry["probe"]))
        if actual != entry["response"]:
            drifted.append(
                {"probe": entry["probe"], "expected": entry["response"], "actual": actual}
            )
    return drifted
