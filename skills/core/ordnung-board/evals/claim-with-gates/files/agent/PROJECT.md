# PROJECT

## Purpose
`netctl`: a small Python CLI that renders and applies switch configurations for a lab and a
production estate.

## Standing requirements
- REQ-01: Production changes only through `deploy/prod_upgrade.sh`, run by the operator from a tag — operator, 2026-11-01 — active
- REQ-02: Dev tooling lives in `scripts/dev/`, its tests in `tests/` — agent, 2026-11-10 — active
- REQ-03: The network guild receives a quarterly config report — guild lead, 2026-10-02 — active

## Decisions
- ADR-004 (PROPOSED, 2026-11-25) — new config template layout; docs/adr/004-config-template-layout.md

## Waiting on the user
- none

## Tracks
- Template migration — gated on ADR-004 — agent/TASKS.md

last_reviewed: 2026-12-01