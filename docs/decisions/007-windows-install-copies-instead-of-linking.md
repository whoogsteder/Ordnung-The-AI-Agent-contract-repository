# DR-007: Windows installs copy the skill tree instead of linking it

## Context
The tooling was POSIX-shaped without saying so. `tools/install` always creates
`.claude/skills -> .agents/skills` as a symlink (`tools/install:115`), `--link` only appends, and
there is no way to skip the link — so on a stock Windows host, where creating a symlink needs
Developer Mode or admin, a default install fails partway through, after `AGENTS.md` is already
written. The link is load-bearing, not cosmetic: Claude Code reads only `.claude/skills/`
(`docs/harness-matrix.md`), so without it a Windows Claude Code user has no skills at all.
No README, in v1 or 2.x, ever stated an operating-system requirement, which is how this stayed
invisible (2026-12-03).

The operator decided the same day: Windows is a supported target, and the friendliest fix for now is
its own install script that copies the skills into `.claude/skills` instead of linking. The
redundancy — the same skill files present twice — is accepted.

## Decision
1. **`tools/install.ps1` is the Windows entry point.** It is a thin PowerShell wrapper that calls
   `tools/install` with `--copy`. It does not reimplement the installer: the contract already
   requires Python (the checker and the pre-commit hook are Python), so a second implementation in a
   second language would only add drift.
2. **`tools/install` gains `--copy`:** each `--link` target receives a copy of the skill tree instead
   of a symlink. Everything else is unchanged, and the default stays symlink, so no installed project
   changes behaviour (kernel rule 12).
3. **Generated files are written with LF on every platform.** `Path.write_text` translates `\n` to
   `\r\n` on Windows, which would give the pre-commit hook a CRLF shebang — `#!/bin/sh\r` — and Git
   for Windows would fail to run it. `tools/install` and `ordnung_check --install-hook` write with
   `newline="\n"`.
4. **The hook names the interpreter that exists.** On Windows the hook calls `python`, not
   `python3`; the POSIX hook text is byte-for-byte unchanged.
5. **Windows support is stated, not implied.** The README's getting-started section says how to run
   the Windows script and what it needs (Python 3, Git for Windows), and says plainly that the
   Windows install copies skills rather than linking them.

## Consequences
- Two entry points, one implementation: `tools/install` (POSIX, symlinks) and `tools/install.ps1`
  (Windows, copies). A test runs both against a scratch target and compares the resulting trees, so
  the copy path cannot drift from the link path.
- A Windows install has two copies of every skill. Editing a skill in `.claude/skills/` instead of
  `.agents/skills/` is now a real mistake a user can make; the README names `.agents/skills/` as the
  canonical one.
- Enforced by: `tests/test_tools.py` — `--copy` produces a real directory with no symlink and the
  same contents as `.agents/skills`; the hook text uses `python` on Windows and `python3` elsewhere;
  the hook and `AGENTS.md` are written with LF.
- Not covered by this decision: whether the *skills themselves* are followable on a Windows host
  (commands they tell the agent to run). Audited separately; anything that fails becomes board work.

## Status
ACCEPTED (2026-12-03, operator)
