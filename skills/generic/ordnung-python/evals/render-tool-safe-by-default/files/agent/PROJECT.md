# PROJECT — what must stay true across tasks (≤ 80 lines; one line per entry, detail in docs/)

## Purpose
netcfg-tools: small Python helpers that lint and render the network config inventory for a
managed estate. The owner reviews every change; helpers run from the control node against lab
devices first, production only through the reviewed paths.

## Standing requirements
<!-- REQ-NN: requirement — source (user, date / DR) — status: active | met | dropped -->
- REQ-01: Rendered configs never leave the control node without an owner review pass — operator, 2026-10-02 — active
- REQ-02: Dev helpers live in scripts/dev/ with their tests in tests/ — operator, 2026-10-02 — active

## Decisions
<!-- Only the OPEN ones: <prefix>-NNN: one-line decision — PROPOSED — what it gates.
     ACCEPTED records are not listed here; they live in <dir>/ and in the REPO-MAP index. -->
- none yet

## Waiting on the user
<!-- Q-NN: the question — options — blocking what — since YYYY-MM-DD -->
- none

## Tracks
- render pipeline — active — T-1 — agent/REPO-MAP.md

last_reviewed: 2026-12-01