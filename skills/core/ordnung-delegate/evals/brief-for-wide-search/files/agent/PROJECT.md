# PROJECT

## Purpose
Docker Compose stack for an Enshrouded dedicated server plus a bundled web panel, for a
non-technical operator.

## Standing requirements
- REQ-01: Quickstart works verbatim on Linux and Windows — user, 2026-11-02 — active
- REQ-02: Never test against the live save in ./data/savegame — user, 2026-11-10 — active

## Decisions
- none

## Waiting on the user
- none

## Tracks
- Backups — scheduled backups via BACKUP_CRON — T-7 — docs/procedures/backup.md
- Port hygiene — hard-coded ports out of the repo — T-10 — agent/TASKS.md

last_reviewed: 2026-11-25
