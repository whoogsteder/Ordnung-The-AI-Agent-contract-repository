# STATUS — the task in hand (≤ 40 lines; strategic facts go to PROJECT.md)

## HANDOFF
task: T-22, T-18, T-23
status: DONE
next_action: Put the Q-01 skill-naming options and the pending push/PR decision to the operator.
skills: [ordnung-checkpoint, ordnung-board, ca-skill-authoring]
constraints:
  - Push and PR need the operator's explicit go (kernel rule 7); everything is local commits only.
  - No skill renaming until the operator picks a scheme (Q-01); T-24 waits on it.
files: docs/decisions/009-the-project-is-named-ordnung.md, skills/core/ordnung-board/SKILL.md, personas/knowledge-base/skills/kb-corpus/SKILL.md, tools/, tests/test_tools.py, agent/
evidence: T-22 commit 5cd9ba0, T-18+T-23 commit 5fb215d; pytest 54 passed; ordnung_check ok; "zwei" grep finds only the decision/board lines retiring the name
last_update: 2026-12-06T14:44

## Plan
- [x] Naming sweep (29 files), `ZWEI` → `REPO_ROOT`, AGENTS.md re-rendered, DR-009 recorded
- [x] T-18: kb-corpus cites rule 12; `rule 1[3-9]` grep empty across the tree
- [x] T-23: ordnung-board's iac example generalised; no persona facts left in skills/core
- [x] T-22, T-18, T-23 closed and archived (2026-12-06)
- [ ] Operator: pick the skill-naming scheme (Q-01), then T-24 runs the rename
- [ ] Operator: go/no-go on pushing `docs_readme_introduction` (now carrying T-16, T-17, T-22,
      T-18, T-23) and the Windows smoke test T-17 needs

## Notes for the next action
The branch has grown beyond its name — README rewrite, Windows install, naming cleanup, two skill
fixes. The operator may want it split before the PR. Renaming skills (T-24) is breaking for
installed projects; folding it into 2.0.0 final rather than disturbing field tests mid-flight is
the leading option.