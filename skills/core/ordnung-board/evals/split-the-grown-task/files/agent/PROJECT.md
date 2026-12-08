# PROJECT

## Purpose
`netctl`: a small Python CLI that renders and applies switch configurations for a lab and a
production estate.

## Standing requirements
- REQ-01: Production changes only through `deploy/prod_upgrade.sh`, run by the operator from a tag — operator, 2026-11-01 — active
- REQ-02: Dev tooling lives in `scripts/dev/`, its tests in `tests/` — agent, 2026-11-10 — active
- REQ-04: Docs carry the current version and change history — agent, 2026-11-12 — active

## Decisions
- ADR-003 (APPROVED, 2026-11-20) — deprecate the manual deploy path; docs/adr/003-deprecate-manual-deploy.md

## Waiting on the user
- none

## Tracks
- none

last_reviewed: 2026-12-05