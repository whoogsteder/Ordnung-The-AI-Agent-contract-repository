# PROJECT

## Purpose
`netctl`: a small Python CLI that renders and applies switch configurations for a lab and a
production estate of network devices.

## Standing requirements
- REQ-01: Production changes only through `deploy/prod_upgrade.sh`, run by the operator from a
  tag — operator, 2026-10-10 — active
- REQ-06: Lab credentials live in `.env` (git-ignored) and never in code, docs or notes —
  owner, 2026-11-15 — active

## Decisions
- ADR-002 (APPROVED, 2026-10-05) — legacy/netctl-v1 is a read-only reference; new code is
  written anew on this side — docs/adr/002-rewrite-from-legacy.md

## Waiting on the user
- none

## Tracks
- Template rewrite and lab token rotation — agent/TASKS.md

last_reviewed: 2026-12-01