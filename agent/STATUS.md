# STATUS — the task in hand (≤ 40 lines; strategic facts go to PROJECT.md)

## HANDOFF
task: T-26
status: DONE
next_action: Report to the operator; ask about pushing `windows_feedback` and about cutting 2.0.0 final (T-10).
skills: [ordnung-checkpoint, ordnung-board, ord-ca-release]
constraints:
  - Push and PR need the operator's explicit yes (kernel rule 7); the last yes covered PR #23 only.
  - 2.0.0 final is the operator's call — field feedback has arrived, but release unilaterally is not on the table.
files: docs/field-tests/feedback_windows_install.md, README.md, tools/install, tools/install.ps1, tests/test_tools.py, CHANGELOG.md, agent/
evidence: commit 0a38fa1; pytest 57 passed; ordnung_check ok; smoke-test verdict "The Windows install path works"
last_update: 2026-12-06T17:31

## Plan
- [x] Feedback file committed (account name genericised, escapes decoded)
- [x] Issue #1: Bypass form in README + install.ps1 help; Issue #2: copy_lf + 3 tests; Issue #3: codepage note
- [x] T-16, T-17, T-26 closed and archived; T-27 (new persona) filed LATER; REQ-08 met
- [ ] Operator: go on pushing `windows_feedback` + PR; go/no-go on 2.0.0 final (T-10)

## Notes for the next action
If the operator says go: push `windows_feedback`, open a PR carrying T-26 + the closures, then —
if also authorised — cut contracts-v2.0.0 final per `ord-ca-release` (personas to 1.0.0, tag,
GitHub release). The iac persona needs no changes per the operator.