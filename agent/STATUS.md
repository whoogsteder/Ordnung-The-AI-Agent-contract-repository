# STATUS — the task in hand (≤ 40 lines; strategic facts go to PROJECT.md)

## HANDOFF
task: T-17 — Windows support: its own installer that copies instead of symlinking
status: IN_PROGRESS
next_action: On the operator's go, push `docs_readme_introduction` and open the PR covering T-16 and T-17.
skills: [ordnung-checkpoint, ordnung-board, ca-release, ca-skill-authoring]
constraints:
  - Windows support is copy-only via install.ps1 (DR-007); the POSIX installer's symlink default is unchanged, so installed projects need no migration.
  - Public repository: no field-project names, hostnames or account names in anything committed (kernel rule 11).
  - Push and PR need the operator's explicit go (kernel rule 7); everything is local commits only.
files: tools/install, tools/install.ps1, tools/ordnung_check, tests/test_tools.py, kernel/AGENTS.md.tmpl, personas/, README.md, CHANGELOG.md
evidence: `pytest tests/ -q` → 54 passed; `python3 agent/ordnung_check` → ok; AGENTS.md re-rendered, 56 lines (2026-12-04)
last_update: 2026-12-04T11:49

## Plan
- [x] T-16 README rewrite committed (2a68f95); DR-007 + REQ-08 recorded
- [x] `tools/install --copy`, `install.ps1`, LF output, `python` on Windows; 6 tests (48 → 54)
- [x] Operator's three 2026-12-04 decisions promoted to files: DR-008 + REQ-09, REPO-MAP row
- [x] Kernel Gate line (POSIX shell / Git Bash / `python`), `AGENTS.md` re-rendered
- [x] iac *Host assumptions*; `adv-review` names the extractor action; all five personas PATCH-bumped
- [x] T-19, T-20 archived as decided; T-21 scrapped in favour of the kernel line
- [ ] Push and PR on the operator's go
- [ ] T-17 cannot close until the operator runs the Windows smoke test named in its `done:`

## Notes for the next action
DR-008 records why there is no per-command sweep, and one weakness: a persona section below
`## Kernel rules` is not rendered into `AGENTS.md`, so the iac host note only reaches an agent that
reads `agent/persona.md`. If the field test shows that is too weak, the line moves into `iac-ansible`.
No eval case for the kernel line (DR-008 says why); say that plainly in the PR rather than implying
the change is eval-proven.
