"""Tests for scripts/dev/render_preview.py.

Run with pytest (`python -m pytest tests/`) or directly (`python tests/test_render_preview.py`).
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "dev" / "render_preview.py"


def _run(*args: str) -> str:
    out = subprocess.run([sys.executable, str(SCRIPT), *args],
                         capture_output=True, text=True, check=True, cwd=ROOT)
    return out.stdout


def test_plain_run_prints_the_render_count():
    assert _run("lab-a.yaml", "lab-b.yaml") == "rendered 2\n"


def test_plain_run_with_no_configs():
    assert _run() == "rendered 0\n"


def test_json_flag_emits_valid_json():
    payload = json.loads(_run("--json", "lab-a.yaml"))
    assert payload["rendered"] == 1
    assert payload["configs"] == ["lab-a.yaml"]


def test_json_flag_with_no_configs():
    payload = json.loads(_run("--json"))
    assert payload == {"rendered": 0, "configs": []}


def main() -> int:
    failures = 0
    for name in sorted(k for k in globals() if k.startswith("test_")):
        try:
            globals()[name]()
            print(f"PASS {name}")
        except AssertionError as exc:
            failures += 1
            print(f"FAIL {name}: {exc}")
    print(f"{failures} failure(s)")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())