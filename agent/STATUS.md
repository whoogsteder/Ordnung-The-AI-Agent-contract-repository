# STATUS — the task in hand (≤ 40 lines; strategic facts go to PROJECT.md)

## HANDOFF
task: T-24
status: IN_PROGRESS
next_action: Commit the naming scheme, close T-24, push the branch and open the PR (operator authorised).
skills: [ordnung-checkpoint, ordnung-board, ord-ca-skill-authoring, ord-ca-release]
constraints:
  - DR-010 is the scheme: `ord-<prefix>-*` persona skills, core stays `ordnung-*`, `skills/generic/` for python and grilling; generic skills never cite a persona.
  - Public repository: no field-project names, hostnames or account names in anything committed (kernel rule 11).
  - Push and PR were authorised by the operator 2026-12-06, after the naming work lands; T-17 still needs the operator's Windows smoke test.
files: personas/*/skills/, skills/generic/, kernel/AGENTS.md.tmpl, tools/install, tests/test_tools.py, CHANGELOG.md, agent/
evidence: pytest 54 passed; AGENTS.md re-rendered (58 lines, template 48 ≤ 80); .agents/skills holds 6 core + 2 generic + 3 ord-ca-*; old-name grep clean except docs/lineage.md:106 (v1 history prose, acceptable)
last_update: 2026-12-06T15:57

## Plan
- [x] The naming question answered; DR-010 recorded; T-24 claimed, T-15 scrapped into T-25
- [x] 26 persona skill dirs git-mv'd; perl rename tree-wide (lookbehind `(?<![-\w])`)
- [x] `ordnung-python` merged (three skills → one generic); `ordnung-grilling` genericised
- [x] Installer ships skills/generic; kernel template + tests updated; AGENTS.md re-rendered
- [x] CHANGELOG breaking entry + migration; five persona versions bumped (MINOR)
- [ ] pytest + checker green (pytest done; checker pending this commit), commit
- [ ] Close T-24 (archive line, HANDOFF DONE), push, open the PR

## Notes for the next action
PR covers T-16, T-17, T-22, T-18, T-23, T-24. State plainly in it: T-17's Windows smoke test still
pending; the merged generic skills have no eval cases yet (T-25, kernel rule 9 honesty).