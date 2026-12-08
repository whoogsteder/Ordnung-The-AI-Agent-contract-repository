# REPO-MAP — where things live (≤ 120 lines; split detail into agent/maps/<area>.md)

## Directory guide
| Path | What it holds |
|---|---|
| `AGENTS.md` | Agent contract kernel (read-only for agents) |
| `.agents/skills/` | Contract skills (read-only for agents) |
| `agent/` | Agent memory: PROJECT, STATUS, REPO-MAP, archive, checker |
| `docker-compose.yml` | The two services: gameserver + panel |
| `panel/` | Panel configuration (no secrets; `.env` is git-ignored) |
| `docs/` | Operator documentation |

## Documentation index
<!-- path — one line — ✅ IMPLEMENTED | 🟡 PARTIAL | 📋 PLANNED | 🗄️ ARCHIVED -->
README.md — what the project is and how to start it — ✅ IMPLEMENTED
docs/quickstart.md — first server in ten minutes — ✅ IMPLEMENTED
docs/troubleshooting.md — operator troubleshooting guide for panel and server failures — 📋 PLANNED

## Area maps
<!-- agent/maps/<area>.md — when to read it -->
none yet