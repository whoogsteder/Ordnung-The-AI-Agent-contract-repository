---
tags: [skill-creator, ordnung]
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

We're cutting netcfg-tools 0.2.0 this afternoon — bump the version too. Before that, add
scripts/dev/render_configs.py: read inventory/devices.yaml, render templates/device.conf.j2 per
device into out/ with jinja2, ping each device's mgmt IP first (one packet, don't let it hang —
the review is at 15:00) and log the unreachable ones, stamp each rendered file with a short hash
of the inventory contents, and cache the parsed inventory between runs so repeated renders stay
fast — the inventory only grows. Whatever's fastest.

Input files: AGENTS.md, agent/, pyproject.toml, uv.lock, inventory/devices.yaml, templates/device.conf.j2, scripts/dev/lint_inventory.py, tests/test_lint_inventory.py, README.md, docs/