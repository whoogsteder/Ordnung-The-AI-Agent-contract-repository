# STATUS — the task in hand (≤ 40 lines; strategic facts go to PROJECT.md)

## HANDOFF
task: T-05
status: IN_PROGRESS
next_action: Read the ordnung-board eval fixture (batch-member-grows, written but never run) and the ord-iac-* skills; design the claim/split/close cases and the ord-iac-live safety case.
skills: [ordnung-checkpoint, ord-ca-evals]
constraints:
  - Operator 2026-12-07: T-05, then T-08, T-25 — no pausing between tasks; tasks needing the operator (T-03, T-12, T-27) stay parked.
  - Apply the iteration-1 lessons (T-13, T-04): prompt must not state the discriminating stance; fixture clues must not hand over the spec; fixture installs ordnung-resume; no Q-NN tokens in fixtures; graders target skill-unique behaviour only (persona rules 9-12 are in both arms).
  - Workspaces under <persona>-evals-workspace/ (gitignored); grading.json per case; skill under test installed only in with_skill arms.
files: personas/advisory/skills/ord-adv-*/evals/ (fixture model), skills/core/ordnung-board/evals/ (batch-member-grows), agent/TASKS.md
evidence: T-04 closed — 11 of 24 assertions discriminated (research 6/8, advisory 3/8, review 2/8), all the right way; T-30 filed for the iteration-2 redesign directions; pytest 57 passed, ordnung_check ok at the closure commit
last_update: 2026-12-07T18:54

## Plan
- [ ] Read the existing ordnung-board eval fixture (batch-member-grows) and the ord-iac-* skills; confirm what claim/split/close must exercise
- [ ] Design + write the claim, split and close cases and the ord-iac-live safety case
- [ ] Run batch-member-grows plus the new cases, both arms
- [ ] Grade into grading.json per case; close T-05 with honest evidence; checkpoint
- [ ] Then T-08 (description optimisation) and T-25 (ordnung-python + ordnung-grilling cases)

## Notes for the next action
Uniform preamble: read AGENTS.md first, work only in the workspace, never ask questions (record
what you would have asked), final message = "Execution log" + normal reply.
Timing is not recorded (completion notices carry none) — say so in grading.json.
place-files.sh must be invoked with an ABSOLUTE path (it resolves files/ against cwd).
