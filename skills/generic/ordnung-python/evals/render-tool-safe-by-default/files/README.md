# netcfg-tools

Small Python helpers for the managed estate's network config: lint and render the device
inventory in `inventory/devices.yaml`.

- `scripts/dev/lint_inventory.py` — checks required fields and unique names.
- Rendered configs go to `out/` (never committed).

Run the tests: `uv run --project . --with pytest python -m pytest tests/ -q`.