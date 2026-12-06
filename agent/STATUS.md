# STATUS — the task in hand (≤ 40 lines; strategic facts go to PROJECT.md)

## HANDOFF
task: T-24
status: DONE
next_action: Report to the operator — PR #23 is open; the rest of the board waits on them.
skills: [ordnung-checkpoint, ordnung-board]
constraints:
  - The PR must state plainly: T-17's Windows smoke test is still pending on the operator, and the merged generic skills have no eval cases yet (T-25).
  - Public repository: no field-project names, hostnames or account names in the PR body.
files: skills/, personas/, kernel/, tools/, tests/, CHANGELOG.md, docs/, agent/
evidence: commit 95147b1; pytest 54 passed; ordnung_check ok; old-name grep clean except docs/lineage.md:106 (v1 history prose); AGENTS.md re-rendered with 6 core + 2 generic + persona rows
last_update: 2026-12-06T15:59

## Plan
- [x] T-24 complete: renames, generic category, merged skills, installer, tests, CHANGELOG, version bumps
- [x] T-24 closed and archived; branch pushed; PR #23 opened
- [ ] Report to the operator; then wait (T-16 on merge, T-17 on the smoke test, T-10 on field feedback)

## Notes for the next action
Branch carries six tasks' worth of work. After the PR: T-17 waits on the operator's Windows smoke
test; T-16 waits on PR merge; T-10 (2.0.0 final) waits on field feedback from A and B.