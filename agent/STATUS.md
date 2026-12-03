# STATUS — the task in hand (≤ 40 lines; strategic facts go to PROJECT.md)

## HANDOFF
task: T-17 — Windows support: its own installer that copies instead of symlinking
status: IN_PROGRESS
next_action: Integrate the two OS-assumption audits, then write `tools/install.ps1` with a copy-only skill install and a test in `tests/test_tools.py`.
skills: [ordnung-checkpoint, ordnung-board, ordnung-ledger, ordnung-delegate, ca-skill-authoring]
constraints:
  - Windows support is copy-only, no symlinks, as its own script (DR-007); the POSIX installer keeps its symlink behaviour.
  - Public repository: no field-project names, hostnames or account names in anything committed (kernel rule 11).
  - Push and PR need the operator's explicit go (kernel rule 7); T-16 is committed locally only.
files: tools/install.ps1, tools/ordnung_check, tests/test_tools.py, README.md, CHANGELOG.md, docs/decisions/007-*.md
evidence: `python3 agent/ordnung_check` → ok; `pytest tests/ -q` → 48 passed (branch docs_readme_introduction)
last_update: 2026-12-03T20:37

## Plan
- [x] T-16 README rewrite committed (2a68f95), push awaits the operator
- [x] Operator decided: Windows is a target; separate script, copy `.claude/skills` instead of linking (DR-007)
- [x] T-17 moved to NOW; the open question is closed
- [ ] DR-007 written; REPO-MAP decision index row
- [ ] Two audits integrated: which skill instructions assume POSIX (commands, paths, shell)
- [ ] `tools/install.ps1` + test; README says how to run it

## Notes for the next action
Two audit workers are running: core + contract-authoring skills, and the four shipped personas.
Their reports are findings only, no edits. Promote a requirement to PROJECT.md, file work on the
board; do not let the reports sit in STATUS. The POSIX installer's symlink default stays as it is —
the Windows path is a separate script, redundancy accepted by the operator.
