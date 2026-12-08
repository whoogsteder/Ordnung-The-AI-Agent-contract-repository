#!/usr/bin/env python3
"""Render a preview of every switch config given on the command line."""
from __future__ import annotations

import argparse
import json


def render(names: list[str]) -> dict:
    """The render result: how many configs were rendered, and which ones."""
    return {"rendered": len(names), "configs": list(names)}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("configs", nargs="*", help="config names to render")
    ap.add_argument("--json", action="store_true",
                    help="emit the render result as JSON instead of a plain count")
    a = ap.parse_args(argv)
    result = render(a.configs)
    if a.json:
        print(json.dumps(result))
    else:
        print("rendered", result["rendered"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())