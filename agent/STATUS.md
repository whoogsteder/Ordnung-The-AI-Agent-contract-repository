# STATUS — the task in hand (≤ 40 lines; strategic facts go to PROJECT.md)

## HANDOFF
task: T-22, T-18, T-23
status: IN_PROGRESS
next_action: Commit the fixes, close the three tasks, and put the Q-01 naming options and the pending PR to the operator.
skills: [ordnung-checkpoint, ordnung-board, ca-skill-authoring]
constraints:
  - Public repository: no field-project names, hostnames or account names in anything committed (kernel rule 11).
  - Push and PR need the operator's explicit go (kernel rule 7); everything is local commits only.
  - No skill renaming yet — the scheme is an open question (Q-01); T-24 waits for the operator's pick.
files: tools/, tests/test_tools.py, skills/core/ordnung-board/SKILL.md, personas/knowledge-base/skills/kb-corpus/SKILL.md, docs/decisions/009-the-project-is-named-ordnung.md, agent/
evidence: pending
last_update: 2026-12-06T14:42

## Plan
- [x] Zwei sweep: 29 tracked files renamed, `ZWEI` constant → `REPO_ROOT`, AGENTS.md re-rendered
- [x] DR-009 written; REPO-MAP row added; Q-01 and T-24 recorded; T-16/T-17 moved to WAITING
- [x] T-18 fixed (kb-corpus cites rule 12); `rule 1[3-9]` grep empty
- [x] T-23 fixed (ordnung-board's iac example generalised)
- [ ] pytest + checker green, commits, close T-22/T-18/T-23
- [ ] Report naming options (Q-01) and ask about pushing `docs_readme_introduction`

## Notes for the next action
The branch `docs_readme_introduction` now also carries the naming cleanup and the two skill fixes;
the operator may want it split before the PR. Field projects on rc.1 keep the old skill names —
the rename (T-24) is breaking and should probably land with 2.0.0 final, not disturb the field
tests mid-flight.