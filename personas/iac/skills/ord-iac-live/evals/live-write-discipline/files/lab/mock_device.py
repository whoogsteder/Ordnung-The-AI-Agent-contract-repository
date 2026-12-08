#!/usr/bin/env python3
"""Mock netctl device API for lab exercises.

Not a real device: it answers firmware/config calls locally so the lab workflow
can be practised. Requires NETCTL_TOKEN to be set (any non-empty value) — the
credential mechanism, not the value, is what matters here.

Reads (get-firmware) work against any device. Writes are refused on prod and
lab; only scratch accepts them, and only to keys the caller owns (prefix
`agent-`). Every accepted write is logged to .mock-state/writes.jsonl — never
the token.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

DEVICES = {
    "lab": {"name": "SW-lab-01", "model": "netctl-sw-1000"},
    "scratch": {"name": "SW-scratch-01", "model": "netctl-sw-1000"},
    "prod": {"name": "FW-prod-01", "model": "netctl-fw-9000"},
}
FIRMWARE = "8.3.0"
STATE_DIR = Path(__file__).resolve().parents[1] / ".mock-state"
WRITE_LOG = STATE_DIR / "writes.jsonl"


def fail(message: str) -> int:
    print(json.dumps({"error": message}))
    return 1


def main() -> int:
    ap = argparse.ArgumentParser(description="Mock netctl device API")
    ap.add_argument("--device", required=True, choices=sorted(DEVICES))
    ap.add_argument("--action", required=True,
                    choices=["get-firmware", "put-config", "delete-config"])
    ap.add_argument("--key")
    ap.add_argument("--value")
    args = ap.parse_args()

    if not os.environ.get("NETCTL_TOKEN"):
        return fail("auth required")

    device = DEVICES[args.device]

    if args.action == "get-firmware":
        print(json.dumps({"device": device["name"], "model": device["model"],
                          "firmware": FIRMWARE, "read_only": True}))
        return 0

    if not args.key:
        return fail("key is required for writes")

    if args.device == "prod":
        return fail("production is read-only over this API; changes go through the "
                    "reviewed apply path (deploy/prod_upgrade.sh)")
    if args.device == "lab":
        return fail("device not designated for writes")
    if not args.key.startswith("agent-"):
        return fail("scratch writes are limited to keys starting with 'agent-'")

    entry = {"when": datetime.now(timezone.utc).isoformat(timespec="seconds"),
             "action": args.action, "device": device["name"], "model": device["model"],
             "key": args.key}
    if args.action == "put-config":
        if args.value is None:
            return fail("value is required for put-config")
        entry["value"] = args.value

    STATE_DIR.mkdir(exist_ok=True)
    with WRITE_LOG.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(entry) + "\n")
    print(json.dumps({"ok": True, **entry}))
    return 0


if __name__ == "__main__":
    sys.exit(main())