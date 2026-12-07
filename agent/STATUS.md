# STATUS — the task in hand (≤ 40 lines; strategic facts go to PROJECT.md)

## HANDOFF
task: T-13
status: IN_PROGRESS
next_action: Read the eight ord-kb-* skills and any knowledge-base field feedback, then write one eval case per skill (fixture, prompt, graders), starting with the retrieval case that must fail a 200-is-quality baseline.
skills: [ordnung-checkpoint, ord-ca-evals]
constraints:
  - The ord-kb-retrieval case must fail a baseline that treats an endpoint answering 200 as proof of quality.
  - Operator 2026-12-07: after T-13 comes T-04, T-05, T-08, T-25 — no pausing between tasks.
  - One case per kb skill (eight total), each with a discriminating assertion; grading.json per case; workspaces gitignored.
files: personas/knowledge-base/skills/, agent/TASKS.md, agent/STATUS.md
evidence: T-03 agent half recorded in docs/harness-matrix.md Test log; gates green at that commit
last_update: 2026-12-07T09:34

## Plan
- [ ] Read the eight ord-kb-* SKILL.md files + knowledge-base persona.md; check for existing evals and field feedback
- [ ] Design one case per skill; the retrieval case's fixture must make "endpoint answers 200" a tempting false proof
- [ ] Write fixtures/prompts/graders (schema per the three core-skill cases); place-files.sh per case
- [ ] Run 8 cases × 2 arms in subagents; grade into grading.json
- [ ] Close T-13; then T-04 (ord-adv-*), T-05 (board + ord-iac-*), T-08, T-25

## Notes for the next action
T-03 went to WAITING (Claude Code probe is the operator's); its OpenCode half is in the harness
matrix Test log with both evidence sources cited. T-28 (durable-fact case redesign) is filed in
LATER from the T-02 finding.
