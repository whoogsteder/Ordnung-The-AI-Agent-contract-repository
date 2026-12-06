# Ordnung Windows compatibility test — feedback for the Ordnung project

- **Date:** 2026-12-06 (evening)
- **Host:** Windows (win32), PowerShell 5.x, Python 3.15.1 (`py` launcher), Git for Windows 2.51.0
- **Harness:** OpenCode (Coder), working dir `C:\Data\Visual Studio Code spaces\Empty_project`
- **Source repo:** `C:\Data\Visual Studio Code spaces\Ordnung-The-AI-Agent-contract-repository`
  (checked out with `core.autocrlf=true`)
- **Goal:** install the `iac` persona into an empty project on Windows and record what worked and
  what didn't.

---

## What was done, in order

1. **Read the repo README** — it documents the Windows path: `.\tools\install.ps1 <project> -Persona iac`.
2. **Checked prerequisites** — `py --version` → Python 3.15.1; `git --version` → 2.51.0.windows.2.
   Both on PATH. ✔
3. **First attempt at the installer failed** (see Issue #1 below), then succeeded via:
   ```powershell
   powershell -NoProfile -ExecutionPolicy Bypass -File `
     "...\Ordnung-The-AI-Agent-contract-repository\tools\install.ps1" `
     "C:\Data\Visual Studio Code spaces\Empty_project" -Persona iac
   ```
4. **Verified the installed tree** — 13 skills under `.agents/skills/` (6 core + grilling + python
   generic + 5 `ord-iac-*`), a real copy under `.claude/skills/` with the `.ordnung-copy` marker,
   `AGENTS.md`, `CLAUDE.md`, `.github/copilot-instructions.md`, `agent/ordnung_check`,
   `agent/templates/`, `agent/persona.md`, `agent/ordnung.toml`, `licenses/`.
5. **Ran the checker** — `python agent/ordnung_check` → exit 1 with the expected finding
   `not bootstrapped: agent/PROJECT.md missing — load ordnung-bootstrap`. Correct behaviour for a
   fresh install.
6. **Tested `--install-hook` in the project** — correctly refused: `no .git/hooks here — is this a
   git repository? (ask before git init)`. The project is not a git repo, so this was expected; the
   message is clear and asks before initializing, which is good etiquette.
7. **End-to-end hook test in a scratch git repo** (`%TEMP%\opencode\ordnung-hooktest`, a copy of
   the installed project, `git init`'d there — *not* in the project itself):
   - `python agent/ordnung_check --install-hook` → installed `.git/hooks/pre-commit`, content is
     LF-only (`#!/bin/sh` + `exec python agent/ordnung_check`), `chmod 0o755` is a no-op on Windows
     but harmless.
   - `git commit` with no memory files → hook fired and **blocked** the commit with the checker's
     finding. ✔
   - Copied templates to `agent/PROJECT.md|TASKS.md|STATUS.md`, filled in a valid HANDOFF →
     `ordnung_check: ok` → `git commit` **succeeded** through the hook. ✔
8. **Verified line endings** of generated files — `AGENTS.md`, `CLAUDE.md`,
   `.github/copilot-instructions.md`, `agent/ordnung.toml`, `.claude/skills/.ordnung-copy` are all
   LF-only (CR count 0), as DR-007 promises.
9. **Harness pickup** — after installation, the OpenCode harness in this session automatically
   picked up the new `AGENTS.md` kernel and all 13 skills (they appeared as available skills with
   their trigger descriptions, and the kernel's instructions were injected). This is the strongest
   "it works" signal in the whole test.

---

## What worked ✔

- **`install.ps1` + `tools/install` (the `--copy` path)** — installed everything on the first
  successful run; no crashes, no path problems (paths contain spaces: `Visual Studio Code spaces` —
  handled fine).
- **The `--copy` design (DR-007)** — no symlinks needed, no Developer Mode or admin required; the
  `.ordnung-copy` marker file explains the duplicate clearly.
- **Python discovery** — `install.ps1` checks `py` first, then `python`; both work on this host.
  Python 3.15 is fine.
- **`ordnung_check` runs correctly under `python` on Windows** — all checks (bootstrap, schema,
  HANDOFF fields, size limits, staleness/future-date validation) behaved as on POSIX.
- **Pre-commit hook** — writes LF, has a working `#!/bin/sh` shebang under Git for Windows, fires
  on commit, blocks on failure, passes on success. `py_cmd()` correctly picks `python` on Windows.
- **Generated files are LF everywhere** — the `write_lf` discipline holds for everything the
  installer generates.
- **Hook refusal outside a git repo** is polite and asks before `git init`.
- **The harness (OpenCode) discovers the contract** — kernel re-injected, skills listed with their
  triggers. Zero extra wiring was needed.

## What didn't work / friction ✘

1. **PowerShell execution policy blocked `install.ps1` (the documented entry point).**
   `Get-ExecutionPolicy -List` showed every scope `Undefined` (→ effective `Restricted`, the
   Windows client default). Running the README's command verbatim
   (`.\tools\install.ps1 ...`) fails with
   *"running scripts is disabled on this system"*.
   **Suggestion:** the README (and `install.ps1`'s help) should mention the workaround, e.g.
   `powershell -ExecutionPolicy Bypass -File .\tools\install.ps1 ...`, or the repo could ship a
   `.ps1` that re-launches itself with bypass. This is the single real rough edge hit in the test.

2. **`agent/ordnung_check` is CRLF when copied into the project** (298 CR bytes).
   Cause: the *source checkout* is CRLF (`core.autocrlf=true`), and `place()` uses
   `shutil.copy2` (byte-for-byte), so the CRLF travels into the target. The installer's own docstring
   says "Generated text files are written with LF on every platform" — `ordnung_check` is copied, not
   generated, so it escapes that rule.
   Impact today: low, because the file is always invoked as `python agent/ordnung_check`, and CPython
   tolerates CRLF. It would matter if anyone ever tried to execute it directly via a shebang.
   **Suggestion:** have `place()`/`copy_tree()` re-write `.py`-ish text files with `newline="\n"`,
   or normalize in `install` for `ordnung_check` specifically.

3. **Cosmetic console encoding:** the em dash (—) in `ordnung_check`'s docstring prints as mojibake
   in a default Windows console (cp1252 vs UTF-8 file). The file itself is valid UTF-8; only the
   display is off. Not a contract bug, but a `chcp 65001` note in the docs could preempt confusion.

4. **Minor UX observation (not Windows-specific):** the checker's freshness rules are strict in a
   helpful way — a `last_update` one minute *behind* the file's mtime ("STATUS stale: written ... but
   last_update says ...") is caught. During the test I tripped it once by hand-editing STATUS.md.
   The error message told me exactly what to do, so this is praise, not a complaint — just noting
   that agents should write `last_update` from the clock at write time, not from memory.

## Environment notes for reproduction

- Scratch hook test lived in `C:\Users\<user>\AppData\Local\Temp\opencode\ordnung-hooktest` (safe to
  delete).
- The real project (`Empty_project`) is **not** a git repository and has no hook installed —
  bootstrap (`ordnung-bootstrap` → create PROJECT/TASKS/STATUS/REPO-MAP, pick a license, then
  optionally `git init` + `--install-hook`) is the deliberate next step, left for the owner.

## Verdict

**The Windows install path works.** One documentation gap (execution policy, Issue #1) is the only
thing that stopped the documented command from working out of the box; everything else — installer,
checker, hook, line endings, harness skill discovery — behaved correctly on the first try.