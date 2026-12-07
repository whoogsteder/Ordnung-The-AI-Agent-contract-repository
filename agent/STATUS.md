# STATUS — the task in hand (≤ 40 lines; strategic facts go to PROJECT.md)

## HANDOFF
task: T-03
status: IN_PROGRESS
next_action: Record the OpenCode harness evidence from docs/field-tests/feedback_windows_install.md in the Tested column of docs/harness-matrix.md, then park the Claude Code probe with the operator and claim T-13.
skills: [ordnung-checkpoint, ord-ca-evals]
constraints:
  - Any claim about a harness cites the field-test evidence being recorded (kernel rule 10; docs/harness-matrix.md is the citation target).
  - The Claude Code probe needs the operator: do the agent half, then move T-03 to WAITING and claim the next task instead of waiting idle.
files: docs/harness-matrix.md, docs/field-tests/feedback_windows_install.md, agent/PROJECT.md
evidence: T-02 closed at this checkpoint — pytest 57 passed, ordnung_check ok
last_update: 2026-12-07T09:29

## Plan
- [ ] Read docs/harness-matrix.md (probe steps + Tested column) and the Windows feedback file
- [ ] Fill the Tested column for OpenCode, citing the feedback items
- [ ] Update the Harness support track in PROJECT.md
- [ ] Move T-03 to WAITING (waits: operator runs the Claude Code probe), claim T-13, checkpoint

## Notes for the next action
T-02 fully closed: archive lines in TASKS.archive.md and STATUS.archive.md; T-28 filed in LATER
for the durable-fact case redesign. Iteration-2 grading.json files are in the (gitignored)
*-workspace/iteration-2/ dirs.
