# STATUS — the task in hand (≤ 40 lines; strategic facts go to PROJECT.md)

## HANDOFF
task: T-10
status: IN_PROGRESS
next_action: Release prep committed on `release_2_0_0`; then push, PR, merge, tag contracts-v2.0.0, GitHub release.
skills: [ordnung-checkpoint, ordnung-board, ord-ca-release]
constraints:
  - Operator said "Yes to both" 2026-12-06: push/PR the Windows feedback (done, PR #24) and cut 2.0.0 final.
  - Annotated tag on the release merge commit; full GitHub release, not a pre-release.
  - Post-release: archive T-10 with tag sha + release URL as a bookkeeping commit on main.
files: CHANGELOG.md, personas/*/persona.md, agent/TASKS.md, agent/STATUS.md
evidence: PR #24 merged as 09012a3; pytest 57 passed on that merge; public-repo scan of the diff clean
last_update: 2026-12-06T17:36

## Plan
- [x] PR #24 (windows_feedback) created and merged; main at 09012a3
- [x] Branch `release_2_0_0`: personas to 1.0.0, CHANGELOG [2.0.0] dated, T-10 claimed into NOW
- [ ] Gates (pytest, ordnung_check), commit, push, PR, merge
- [ ] Tag contracts-v2.0.0 on the merge commit, push tag, gh release
- [ ] Archive T-10 with evidence; report to operator