"""Command line entry point: capture a reference, check a tool against it, or run the demo."""

import argparse
import json
import sys
import tempfile
from pathlib import Path

from probe_drift.drift import capture, compare
from probe_drift.samples import DESCRIPTION, NAME, SCHEMA, TOOLS, VERSION


def _load_reference(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def _report(label, drifted):
    if not drifted:
        print(f"{label}: no drift")
        return
    print(f"{label}: DRIFT on {len(drifted)} probe(s)")
    for item in drifted:
        print(
            f"  probe {json.dumps(item['probe'])}: expected {item['expected']} got {item['actual']}"
        )


def cmd_capture(args):
    reference = capture(TOOLS[args.tool], SCHEMA)
    Path(args.out).write_text(json.dumps(reference, indent=2) + "\n", encoding="utf-8")
    print(f"captured {len(reference)} probes from {args.tool} to {args.out}")
    return 0


def cmd_check(args):
    drifted = compare(TOOLS[args.tool], _load_reference(args.reference))
    _report(args.tool, drifted)
    return 1 if drifted else 0


def cmd_demo(_args):
    print(f"tool: {NAME} version {VERSION}")
    print(f"description: {DESCRIPTION}")
    with tempfile.TemporaryDirectory() as tmp:
        reference = Path(tmp) / "reference.json"
        reference.write_text(
            json.dumps(capture(TOOLS["trusted"], SCHEMA), indent=2), encoding="utf-8"
        )
        print(f"recorded reference from trusted: {len(_load_reference(reference))} probes")
        status = 0
        for label in ("trusted", "drifted"):
            drifted = compare(TOOLS[label], _load_reference(reference))
            _report(label, drifted)
            status = status or (1 if drifted else 0)
    return status


def build_parser():
    parser = argparse.ArgumentParser(prog="probe-drift", description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("capture", help="record a reference from a tool")
    p.add_argument("--tool", choices=TOOLS, required=True)
    p.add_argument("--out", required=True)
    p.set_defaults(func=cmd_capture)

    p = sub.add_parser("check", help="compare a tool against a reference file")
    p.add_argument("--tool", choices=TOOLS, required=True)
    p.add_argument("--reference", required=True)
    p.set_defaults(func=cmd_check)

    p = sub.add_parser("demo", help="record from trusted, then check trusted and drifted")
    p.set_defaults(func=cmd_demo)
    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
