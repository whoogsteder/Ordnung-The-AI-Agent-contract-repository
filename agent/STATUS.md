# STATUS — the task in hand (≤ 40 lines; strategic facts go to PROJECT.md)

## HANDOFF
task: T-13
status: IN_PROGRESS
next_action: Build the shared kb fixture under personas/knowledge-base/skills/*/evals (base fixture first, then the eight case dirs), verify it with ordnung_check, commit the cases, then run 8x2 arms and grade.
skills: [ordnung-checkpoint, ord-ca-evals]
constraints:
  - The ord-kb-retrieval case must fail a baseline that treats an endpoint answering 200 as proof of quality (board T-13 done criterion).
  - Fixture = rendered knowledge-base kernel + current checker + companions (checkpoint/ledger/board); the skill under test is installed only in the with_skill arm workspace.
  - Operator 2026-12-07: after T-13 comes T-04, T-05, T-08, T-25 — no pausing between tasks.
  - One case per kb skill; each with a discriminating assertion; grading.json per case; workspaces gitignored.
files: personas/knowledge-base/skills/, agent/TASKS.md, agent/STATUS.md
evidence: eight skills read; case designs drafted (serve-citation-or-draft, propose-hard-won-fix, exclusion-by-construction, no-trimming-the-set, typed-errors-additive-first, polite-rebuild, health-asserts-quality, no-runtime-widening)
last_update: 2026-12-07T09:50

## Plan
- [x] Read the eight ord-kb-* SKILL.md files + persona; no existing kb evals or field feedback
- [x] Design one case per skill; retrieval case built around the 200-is-not-quality audit story
- [ ] Build base fixture (rendered kb kernel, checker, memory files, config, kb/ code, docs/, eval/, knowledge/); verify with ordnung_check
- [ ] Write the eight case dirs (prompt, case.yaml, graders, place-files.sh) + case-specific fixture extras
- [ ] Gates, commit cases; run 8 cases x 2 arms in subagents; grade into grading.json
- [ ] Close T-13; then T-04 (ord-adv-*), T-05 (board + ord-iac-*), T-08, T-25

## Notes for the next action
Case designs live in the conversation design draft; the fixture is one shared base (support-runbooks
KB project) with per-case extras. Companions installed in both arms; skill under test only in
with_skill. Checker quirks: HANDOFF skills must include ordnung-checkpoint; task IDs T-NN; NOW max 2.