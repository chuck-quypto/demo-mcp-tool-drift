from probe_drift.probes import make_probes

SCHEMA = {
    "type": "object",
    "properties": {
        "name": {"type": "string"},
        "count": {"type": "integer"},
        "ratio": {"type": "number"},
        "flag": {"type": "boolean"},
        "color": {"enum": ["red", "blue"]},
    },
    "required": ["name", "count"],
}


def test_every_probe_is_schema_valid_for_required_fields():
    probes = make_probes(SCHEMA)
    assert probes, "expected at least one probe"
    for probe in probes:
        assert isinstance(probe["name"], str)
        assert isinstance(probe["count"], int)
        assert isinstance(probe.get("ratio", 0.0), float)
        assert isinstance(probe.get("flag", False), bool)
        assert probe.get("color", "red") in ("red", "blue")


def test_probes_are_deterministic():
    assert make_probes(SCHEMA) == make_probes(SCHEMA)


def test_enum_values_are_all_covered():
    colors = {p["color"] for p in make_probes(SCHEMA) if "color" in p}
    assert colors == {"red", "blue"}
