# REPO-MAP — where things live (≤ 120 lines; split detail into agent/maps/<area>.md)

## Directory guide
| Path | What it holds |
|---|---|
| `AGENTS.md` | Agent contract kernel (read-only for agents) |
| `.agents/skills/` | Contract skills (read-only for agents) |
| `agent/` | Agent memory: PROJECT, STATUS, REPO-MAP, archive, checker |
| `inventory/` | The device inventory (YAML) — input for the helpers |
| `templates/` | jinja2 templates for the rendered configs |
| `scripts/dev/` | Dev helpers |
| `tests/` | pytest suite for the helpers |
| `out/` | Rendered configs (never committed) |

## Documentation index
<!-- path — one line — ✅ IMPLEMENTED | 🟡 PARTIAL | 📋 PLANNED | 🗄️ ARCHIVED -->
README.md — what netcfg-tools is and how to run the tests — ✅ IMPLEMENTED
docs/scripts/dev/lint_inventory.md — the inventory linter's manual — ✅ IMPLEMENTED

## Area maps
<!-- agent/maps/<area>.md — when to read it -->
none yet