# STATUS — the task in hand (≤ 40 lines; strategic facts go to PROJECT.md)

## HANDOFF
task: T-24
status: IN_PROGRESS
next_action: Rename the persona skills, build the generic category, prove with pytest and the checker, then push and open the PR.
skills: [ordnung-checkpoint, ordnung-board, ca-skill-authoring, ca-release]
constraints:
  - DR-010 is the scheme: `ord-<prefix>-*` persona skills, core stays `ordnung-*`, `skills/generic/` for python and grilling; generic skills never cite a persona.
  - Public repository: no field-project names, hostnames or account names in anything committed (kernel rule 11).
  - Push and PR were authorised by the operator 2026-12-06, after the naming work lands; T-17 still needs the operator's Windows smoke test.
files: personas/*/skills/, skills/generic/, skills/core/ordnung-board/SKILL.md, kernel/AGENTS.md.tmpl, tools/install, tools/install.ps1, tests/test_tools.py, CHANGELOG.md, docs/
evidence: pending
last_update: 2026-12-06T15:48

## Plan
- [x] The naming question answered; DR-010 recorded; Q cleared from PROJECT.md; T-24 claimed, T-25 filed
- [ ] Merge the three `*-python` skills into `skills/generic/ordnung-python` (keep the field-hardened rules, genericise the domain bits)
- [ ] Move `adv-grilling` to `skills/generic/ordnung-grilling`, drop its persona citations
- [ ] Rename the other 23 persona skills to `ord-<prefix>-*`; update every reference, persona Skills row, docs, tests, evals
- [ ] Installer ships `skills/generic/`; kernel template gains the generic rows; AGENTS.md re-rendered
- [ ] CHANGELOG migration entry; persona version bumps; pytest + checker green; commits
- [ ] Close T-24, push the branch, open the PR (operator authorised)

## Notes for the next action
Renaming is mechanical but broad; the merge of the three python skills is the authoring work —
gh-python's serving/container hardening and kb-python's reproducibility rules must survive as
generic statements. No eval case covers the merged skills yet (T-25); say that plainly in the PR
(kernel rule 9 honesty).