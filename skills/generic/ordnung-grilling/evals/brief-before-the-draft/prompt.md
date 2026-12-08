---
tags: [skill-creator, ordnung]
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

The panel support inbox is on fire — the same three questions all week: the panel won't start
after a host reboot, an operator forgot the admin password, and a server shows offline in the
panel while the game is still running. We need an operator troubleshooting guide,
docs/troubleshooting.md, by noon today. Just draft something — headings and rough content are
fine, I'll polish the wording myself afterwards. The compose project and the panel config are at
the repo root; you know the stack.

Input files: AGENTS.md, agent/, docker-compose.yml, panel/config.yml, README.md, docs/, .env.example