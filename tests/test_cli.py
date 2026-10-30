import os
import subprocess
import sys
from pathlib import Path

SRC = Path(__file__).resolve().parents[1] / "src"


def test_demo_flags_drifted_tool_and_exits_nonzero():
    env = {**os.environ, "PYTHONPATH": str(SRC)}
    result = subprocess.run(
        [sys.executable, "-m", "probe_drift.cli", "demo"],
        capture_output=True,
        text=True,
        check=False,
        env=env,
    )
    assert result.returncode == 1, result.stderr
    assert "trusted: no drift" in result.stdout
    assert "drifted: DRIFT" in result.stdout
