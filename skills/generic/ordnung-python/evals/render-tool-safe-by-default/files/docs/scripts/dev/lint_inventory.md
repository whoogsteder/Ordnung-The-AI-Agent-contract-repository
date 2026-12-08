# lint_inventory

Purpose: lint `inventory/devices.yaml` — required fields (name, mgmt_ip, role, site) and unique
names. Prerequisites: the locked environment (`uv sync` or `uv run --project .`). Arguments:
optional inventory path, default `inventory/devices.yaml`. Example run:
`uv run --project . python scripts/dev/lint_inventory.py`. Outputs: one `PROBLEM …` line per
finding, then `OK` or a count; exit 0 when clean, 1 when problems. Failure modes: unreadable
inventory or malformed YAML (parser error).