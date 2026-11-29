# STATUS — the task in hand (≤ 40 lines; strategic facts go to PROJECT.md)

## HANDOFF
task: T-14 — port v1 game-hosting `python.md` into `gh-python`
status: IN_PROGRESS
next_action: Merge the `gh-python` PR on the operator's go and archive T-14
skills: [ordnung-checkpoint, ordnung-board, ca-skill-authoring, ca-release]
constraints:
  - Public repository: no field-project names, hostnames or account names in anything committed (kernel rule 11)
  - Link v1 material by tag URL at `contracts-v1.4.0`, never by branch (DR-006)
  - Kernel rule 9 wants an eval case per behaviour change; this port ships without one, filed as T-15, and the PR says so plainly
files: personas/game-hosting/skills/gh-python/SKILL.md, personas/game-hosting/persona.md, docs/lineage.md, README.md, CHANGELOG.md
evidence: `uv run --with pytest --no-project python -m pytest tests/ -q` → 48 passed; `python3 agent/ordnung_check` → ok (2026-11-28T21:35)
last_update: 2026-11-28T21:35

## Plan
- [x] T-07 and T-09 archived — PRs #20 and #21 merged 2026-11-27 but their board lines were left open on main
- [x] `gh-python` written from the v1 module; persona 0.3.0-draft, lineage row flipped, README row current, CHANGELOG entry
- [x] T-14 claimed into NOW, the missing eval case filed as T-15
- [ ] PR opened, merged on the operator's go, T-14 archived

## Notes for the next action
This file held two stacked HANDOFF blocks (T-09 and T-07), which put it over its 40-line cap and made
`agent/ordnung_check` fail on main. Both describe merged work, now archived, so the file is back to one
HANDOFF. The unrun eval case `batch-member-grows` from T-09 is still T-05's to run.
