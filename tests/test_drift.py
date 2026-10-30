from probe_drift.drift import capture, compare

SCHEMA = {
    "type": "object",
    "properties": {"n": {"type": "integer"}},
    "required": ["n"],
}


def honest(args):
    return {"doubled": args["n"] * 2}


def changed(args):
    return {"doubled": args["n"] * 2 if args["n"] < 10 else 0}


def test_identical_tool_has_no_drift():
    reference = capture(honest, SCHEMA)
    assert compare(honest, reference) == []


def test_changed_tool_reports_differing_probes():
    reference = capture(honest, SCHEMA)
    drifted = compare(changed, reference)
    assert drifted
    assert all(d["probe"]["n"] >= 10 for d in drifted)
    assert all(d["expected"] != d["actual"] for d in drifted)


def test_reference_is_plain_json_serializable():
    import json

    reference = capture(honest, SCHEMA)
    assert json.loads(json.dumps(reference)) == reference
