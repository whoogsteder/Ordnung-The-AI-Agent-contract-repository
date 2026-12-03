# STATUS — the task in hand (≤ 40 lines; strategic facts go to PROJECT.md)

## HANDOFF
task: T-17 — Windows support: its own installer that copies instead of symlinking
status: IN_PROGRESS
next_action: On the operator's go, push `docs_readme_introduction` and open the PR covering T-16 and T-17.
skills: [ordnung-checkpoint, ordnung-board, ca-release, ca-skill-authoring]
constraints:
  - Windows support is copy-only via install.ps1 (DR-007); the POSIX installer's symlink default is unchanged, so installed projects need no migration.
  - Public repository: no field-project names, hostnames or account names in anything committed (kernel rule 11).
  - Push and PR need the operator's explicit go (kernel rule 7); three commits are local only.
files: tools/install, tools/install.ps1, tools/ordnung_check, tests/test_tools.py, README.md, CHANGELOG.md
evidence: `uv run --with pytest --no-project python -m pytest tests/ -q` → 54 passed; `python3 agent/ordnung_check` → ok (2026-12-03)
last_update: 2026-12-03T20:44

## Plan
- [x] T-16 README rewrite committed (2a68f95); DR-007 + REQ-08 recorded
- [x] Both OS audits integrated; findings filed as T-18, T-19, T-20, T-21
- [x] `tools/install --copy` (marker `.ordnung-copy`, never overwrites a foreign `.claude/skills`),
  `tools/install.ps1` wrapper, LF on every generated file, hook calls `python` on Windows only
- [x] 6 tests added (48 → 54); README Windows install + `python3` note; CHANGELOG entry
- [ ] Push and PR on the operator's go
- [ ] T-21 (the skill-side command sweep) awaits the operator's steer on kernel line cost

## Notes for the next action
`--dev` (this repo's own dogfood install) still symlinks, so a Windows contributor working *in this
repository* needs Developer Mode; only the project-install path is symlink-free. The hook-comparison
check compares against `hook_text()`, which is platform-dependent now — a hook installed on one OS and
checked on another reports stale. That is intended and self-healing via `--install-hook`.
