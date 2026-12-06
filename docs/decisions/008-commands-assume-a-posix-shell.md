# DR-008: the contract's commands assume a POSIX shell; Windows support is install-level

## Context
DR-007 made the installer work on Windows. Auditing the rest of the contract (2026-12-03) found the
instructions themselves are POSIX-shaped: `python3` appears in the kernel template's Gate line and in
four core skills and two `ca-*` skills, `ordnung-checkpoint` says to read the clock with `date +%FT%R`,
`ordnung-board` finds task IDs with `grep … | sort -V | tail -1`, `ordnung-bootstrap` uses brace
expansion, and `ord-ca-evals` prepares fixtures with a `.sh` script. On a Windows host an agent following
those literally fails at the first step of every skill.

Sweeping every command to name both forms was considered and costed: each "or on Windows" costs a line
in the kernel and words in every core skill, and that bill is paid by every project on every harness —
including the small self-hosted models REQ-07 targets.

## Decision
1. **The contract states its shell assumption once, in the kernel**, instead of naming both forms at
   every command: the commands it names assume a POSIX shell, and on Windows they run in Git Bash or
   WSL, or with `python` where they say `python3`.
2. **No per-command sweep.** The individual POSIX-isms found by the audit stay as written. Git Bash
   ships with Git for Windows, so a Windows user who installs the contract has a POSIX shell already.
3. **Persona-level host limits are stated in the persona.** The iac persona now says its control node
   presumes POSIX or WSL, because Ansible has no native Windows control node and rule 9's check-mode
   gate cannot be satisfied there.

## Consequences
- Windows is fully supported for installing and for the Python tooling (DR-007); it is a supported
  agent host *under a POSIX shell*, and the contract says so rather than pretending otherwise.
- The kernel grows one line, paid by every project, in place of a dozen scattered alternatives.
- Enforced by: `tests/test_tools.py::test_root_agents_md_is_the_rendered_kernel` (the line reaches
  every installed `AGENTS.md` because it is in the template).
- Known weakness: a persona section below `## Kernel rules` is not rendered into `AGENTS.md`, so the
  iac host note is visible only to an agent that reads `agent/persona.md`. If that proves too weak in
  the field, the line moves into `ord-iac-ansible`.
- Not covered: an eval case for this change. It states an environment assumption rather than a
  discipline, and there is no Windows fixture to test it against.

## Status
ACCEPTED (2026-12-04, operator)
