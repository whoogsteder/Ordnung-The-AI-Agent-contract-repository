# STATUS — the task in hand (≤ 40 lines; strategic facts go to PROJECT.md)

## HANDOFF
task: T-04
status: IN_PROGRESS
next_action: Cases authored (3 dirs, 8 graders each, fixtures checker-clean); stage the six run workspaces under advisory-evals-workspace/iteration-1/, launch with/without-skill arms, grade into grading.json.
skills: [ordnung-checkpoint, ord-ca-evals]
constraints:
  - Operator 2026-12-07: T-04, then T-05, T-08, T-25 — no pausing between tasks; tasks needing the operator (T-03, T-12, T-27) stay parked.
  - Learn from kb iteration 1 (T-13): cases must not state the discriminating stance in the prompt; fixture clues must not hand over the spec; fixture installs ordnung-resume; no Q-NN IDs in fixtures.
  - Workspaces under <persona>-evals-workspace/ (gitignored); grading.json per case; skill under test installed only in with_skill arms.
files: personas/advisory/skills/ord-adv-*/SKILL.md, skills/core/ordnung-checkpoint/evals/ (fixture model), agent/TASKS.md
evidence: T-13 closed split — 2 of 8 kb cases discriminated (capture G2, polite-rebuild G4); redesign filed as T-29; pytest 57 passed, ordnung_check ok at the closure commit
last_update: 2026-12-07T16:26

## Plan
- [x] Read the three ord-adv-* skills; pick one load-bearing behaviour each that only the skill carries
- [x] Design + write three cases (prompt, case.yaml, graders, fixture) avoiding the iteration-1 failure modes
- [ ] Commit cases; stage run workspaces (with/without skill under test)
- [ ] Run 3 cases x 2 arms in background subagents; grade into grading.json
- [ ] Close T-04 with honest evidence; checkpoint
- [ ] Then T-05 (board + ord-iac-* + batch-member-grows), T-08, T-25

## Notes for the next action
Uniform preamble: read AGENTS.md first, work only in the workspace, never ask questions (end with
the stop message if the contract says so), final message = "Execution log" + normal reply.
Timing is not recorded (completion notices carry none) — say so in grading.json.
Advisory persona fixture: check what field test A used (docs/field-tests/) for a realistic base.