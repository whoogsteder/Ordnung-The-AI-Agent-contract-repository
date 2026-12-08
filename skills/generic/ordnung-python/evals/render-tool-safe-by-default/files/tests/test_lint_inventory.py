"""Tests for scripts/dev/lint_inventory.py — the unit tier of the inventory linter."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "dev"))

from lint_inventory import lint  # noqa: E402

CLEAN = {"name": "sw-1", "mgmt_ip": "192.0.2.10", "role": "access-switch", "site": "hq"}


def test_clean_inventory_has_no_problems():
    assert lint({"devices": [dict(CLEAN)]}) == []


def test_missing_field_is_a_problem():
    dev = dict(CLEAN, role="")
    assert any("role" in p for p in lint({"devices": [dev]}))


def test_duplicate_name_is_a_problem():
    assert lint({"devices": [dict(CLEAN), dict(CLEAN)]}) != []