# STATUS — the task in hand (≤ 40 lines; strategic facts go to PROJECT.md)

## HANDOFF
task: T-26
status: IN_PROGRESS
next_action: Fix the three Windows-feedback items, close T-16 and T-17, file the new-persona note, commit.
skills: [ordnung-checkpoint, ordnung-board, ord-ca-release]
constraints:
  - Public repository: the feedback file carries a Windows account name — genericise before committing (kernel rule 11).
  - Push and PR need the operator's explicit yes (kernel rule 7); the last yes covered PR #23 only.
  - T-10 (2.0.0 final) is the operator's call — field feedback has arrived; ask, do not release unilaterally.
files: docs/field-tests/feedback_windows_install.md, README.md, tools/install, tools/install.ps1, tests/test_tools.py, CHANGELOG.md, agent/
evidence: operator's smoke test verdict — "The Windows install path works"; Issue #1 execution policy, #2 CRLF copies, #3 console encoding
last_update: 2026-12-06T17:30

## Plan
- [x] Smoke test read; verdict works; three friction items scoped
- [ ] Feedback file: de-escape + genericise the account name; commit
- [ ] Issue #1: README + install.ps1 help carry the -ExecutionPolicy Bypass form
- [ ] Issue #2: installer normalises copied files to LF (place/copy_tree) + tests
- [ ] Issue #3: one-line console-encoding note in the README Windows section
- [ ] Close T-16 (merged, reviewed) and T-17 (smoke test passed); file T-27 (new persona, LATER)
- [ ] CHANGELOG Fixed entries; PROJECT.md REQ-08 met; gates; commit; ask about push/PR

## Notes for the next action
The operator also said: IaC persona used to good effect, no changes needed for now; a new persona
was suggested to them — they will come back to it (T-27, owner both, scope deferred).