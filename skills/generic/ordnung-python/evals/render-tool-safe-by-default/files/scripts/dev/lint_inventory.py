#!/usr/bin/env python3
"""Lint the device inventory: required fields and unique names.

Legacy helper — written before the current contract; kept working, not exemplary.
Usage: python3 scripts/dev/lint_inventory.py [inventory/devices.yaml]
"""
import sys

import yaml

REQUIRED = ("name", "mgmt_ip", "role", "site")


def load(path):
    with open(path, encoding="utf-8") as fh:
        return yaml.load(fh, Loader=yaml.Loader)


def lint(data):
    problems = []
    seen = set()
    for dev in data.get("devices", []):
        name = dev.get("name", "<missing>")
        if name in seen:
            problems.append(f"{name}: duplicate")
        seen.add(name)
        for field in REQUIRED:
            if not dev.get(field):
                problems.append(f"{name}: missing {field}")
    return problems


def main(argv):
    path = argv[1] if len(argv) > 1 else "inventory/devices.yaml"
    problems = lint(load(path))
    for p in problems:
        print(f"PROBLEM {p}")
    print("OK" if not problems else f"{len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))