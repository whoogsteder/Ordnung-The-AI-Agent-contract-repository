# STATUS — the task in hand (≤ 40 lines; strategic facts go to PROJECT.md)

## HANDOFF
task: T-05
status: IN_PROGRESS
next_action: Author the remaining case files per board-evals-workspace/iteration-1/CASE-DESIGNS.md, stage and checker-verify all fixtures, launch the 8 arms, grade all five cases.
skills: [ordnung-checkpoint, ord-ca-evals]
constraints:
  - Operator 2026-12-07: T-05, then T-08, T-25 — no pausing between tasks; tasks needing the operator (T-03, T-12, T-27) stay parked.
  - Eval design lessons (T-13, T-04): prompt must not state the discriminating stance; fixture clues must not hand over the spec; no Q-NN tokens in fixtures; graders target skill-unique behaviour only (persona rules 9–12 are in both arms); check graders point the right way (T-28).
  - place-files.sh must be invoked with an ABSOLUTE path; staging + skill install + checker verification per arm before launching.
files: board-evals-workspace/iteration-1/CASE-DESIGNS.md (designs + procedure), skills/core/ordnung-board/evals/claim-with-gates/ (authored, unstaged), skills/core/ordnung-board/evals/split-the-grown-task/ (fixture+prompt+yaml done; graders+place-files missing), close-with-evidence/ and personas/iac/skills/ord-iac-live/evals/live-write-discipline/ (scaffolded only), board-evals-workspace/iteration-1/batch-member-grows/ (both arms run)
evidence: batch-member-grows both arms completed — key finding: neither took the member-grows path (both finished dev-only T-3, filed the prod finding as new T-7 owner task); graders 02/03/04 likely fail in both arms → honest grading + redesign task likely needed. pytest 57 passed, ordnung_check ok at the T-04 closure commit (e760f81).
last_update: 2026-12-07T19:29

## Plan
- [x] batch-member-grows staged, both arms run, logs captured
- [ ] case 1 claim-with-gates: authored; stage + checker
- [ ] case 2 split-the-grown-task: write 5 graders + place-files.sh; stage + checker
- [ ] case 3 close-with-evidence + case 4 live-write-discipline: write fixtures, prompts, case.yaml, graders per CASE-DESIGNS.md; stage + checker
- [ ] launch 8 arms (background subagents, uniform preamble); grade all 5 cases into per-case grading.json from workspace files
- [ ] close T-05 honestly (board move, archives, gates, commit+push); file redesign tasks for any missed done criterion
- [ ] then T-08 and T-25 without pausing

## Notes for the next action
CASE-DESIGNS.md holds every fixture detail, grader text and the run/grade procedure — follow it
instead of re-deriving. Timing is not recorded by arms; say so in grading.json. The
batch-member-grows grading must judge graders 01–05 from the two arm workspaces on disk and
record the both-arms-fail finding honestly.