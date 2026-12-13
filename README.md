![Ordnung! The AI Agent contract repository!](img/ordnung_logo.png)

**Bringing order to your agents.** 🧹

Every AI coding agent starts your project as a brilliant amnesiac: excellent at the task in front
of it, hopeless at remembering *why* you do things this way — and the next session wipes the slate
clean. **Ordnung is the cure**: a drop-in *agent contract* that gives a generic agent a role, a
working discipline, and a memory system written to files instead of chat history. The agent may
forget; Ordnung does not.

A contract is three things working together:

- A **kernel** of about 50 lines, rendered into your project's `AGENTS.md`. It is the only contract
  text guaranteed to survive a context summary, because harnesses re-inject that file. Its first
  instruction is the one that matters most: *after any summary, run `ordnung-resume`.*
- **Agent Skills** for everything else — the discipline, the checklists, the domain rules — loaded
  only when the work needs them, so the contract costs context when it is relevant instead of
  every second of every session.
- **Three memory files** with hard limits, enforced by a script and a git hook rather than by the
  agent's good intentions: `agent/PROJECT.md` (what must stay true across tasks), `agent/TASKS.md`
  (all open work) and `agent/STATUS.md` (the one task in hand).

Wide or long work is **delegated** to subagents with a brief that carries the kernel along, so the
coordinator keeps the plan while the subagent's context burns instead.

Contracts are **agent-agnostic**: the same files drive Claude Code, OpenCode, Codex, Copilot,
Cursor, Gemini CLI or anything else that reads `AGENTS.md` and `SKILL.md`. How each one discovers
skills — and where the installer has to paper over a gap — is in
[docs/harness-matrix.md](docs/harness-matrix.md). They were shaped against small local models
(Qwen, DeepSeek), where explicit rules and externalised state are not a nicety but the only way to
keep a session coherent.

Current release: `contracts-v2.0.0-rc.1` — a release candidate in field test. See
[CHANGELOG.md](CHANGELOG.md) for what is in it and what is still open.

## Getting started 📦

1. **Pick a persona** from the table below — the role you want your agent to take.
2. **Install it** into your project from a checkout of this repository:

   ```bash
   tools/install /path/to/project --persona iac
   ```

   On Windows, from PowerShell:

   ```powershell
   .\tools\install.ps1 C:\projects\myapp -Persona iac
   ```

   If PowerShell refuses the script — *"running scripts is disabled on this system"* is the default
   on a fresh Windows client — launch it explicitly:

   ```powershell
   powershell -NoProfile -ExecutionPolicy Bypass -File .\tools\install.ps1 C:\projects\myapp -Persona iac
   ```

   `install.ps1` is the same installer with `--copy`: the skills are **copied** into
   `.claude/skills` instead of symlinked, because creating a symlink on Windows needs Developer Mode
   or admin. The skills then exist twice — `.agents/skills/` is the one to edit, and the copy carries
   a `.ordnung-copy` marker saying so. It needs Python 3.10+ on PATH (the checker needs it anyway)
   and Git for Windows, which ships the `sh` that runs the pre-commit hook.

   It writes `AGENTS.md` (the kernel, rendered with that persona's lines), the pointer files
   (`CLAUDE.md`, `.github/copilot-instructions.md`), the core and persona skills under
   `.agents/skills/` with a `.claude/skills` symlink, `agent/ordnung_check`, and empty memory
   templates under `agent/templates/`. It never touches your project's own files, and it will not
   overwrite an existing `AGENTS.md` without `--force`.
3. **Open the project with any agent.** The first session runs `ordnung-bootstrap`: it asks about
   goal and scope, settles licensing, and creates `agent/PROJECT.md`, `agent/TASKS.md`,
   `agent/STATUS.md` and `agent/REPO-MAP.md`. Every session after that runs the loop below.

From then on the installed contract is **read-only for the agent**: skills and kernel change only
when you ask for that specific change. Your project's facts go in your project's memory files.

## Personas

Each persona is a `personas/<name>/` folder: a `persona.md` (role, kernel lines, bootstrap
questions) plus its skills. They are versioned independently — the current version of each is in
its `persona.md`.

| Persona | Role | Its skills cover |
|---|---|---|
| [`iac`](personas/iac/) | IT consultant and engineer who designs, builds and operates infrastructure as code against real devices and environments, for an owner who reviews and releases | Python, Ansible, Terraform/OpenTofu, verification and test tiers, working on lab and live systems, the release flow |
| [`game-hosting`](personas/game-hosting/) | System engineer delivering dedicated game servers to operators who are often inexperienced | Docker Compose delivery, SteamCMD acquisition, the bundled web panel (auth and TLS enforced), Python, verification, operator documentation |
| [`advisory`](personas/advisory/) | Technical writer and analyst who works out the requirements with you, researches from checked sources, and writes documents a busy reader can decide from | the requirements brief as a gate, research packs, advisory and design drafting, review before hand-over |
| [`knowledge-base`](personas/knowledge-base/) | Knowledge-base maintainer: capture stays honest, retrieval stays measurable, the index stays disposable | provenance, corpus and rebuilds, scope, the query path, golden-question evaluation, propose-then-approve capture, SemVer'd interfaces, shared-backend resource discipline |
| [`contract-authoring`](personas/contract-authoring/) | Maintainer of this repository, who authors the kernel, skills, checker and installer, and proves changes with tests and evals | skill authoring, evals and grading, releases and what may go public |
| [`indie-dev`](personas/indie-dev/) | Software developer who builds low-stakes projects — games, tools, experiments — autonomously, keeping the operator informed through the task board and threshold-based PRs rather than per-task review | the core memory loop plus the generic grilling and python skills; batched code PRs (~3h), security changes straight to a PR, deployment PRs held for the operator |

All of them share the same core: `ordnung-resume`, `ordnung-checkpoint`, `ordnung-board`,
`ordnung-ledger`, `ordnung-delegate`, `ordnung-bootstrap`.

## How it works

The contract is layered by how often it is needed, and each layer has a size limit that
`agent/ordnung_check` enforces:

```
always in context        AGENTS.md (the kernel, ≤ 60 lines)   ← re-injected by the harness
read at every resume     agent/PROJECT.md (≤ 80) + agent/STATUS.md (≤ 40)
read when scoping        agent/REPO-MAP.md (≤ 120)
loaded on trigger        .agents/skills/*/SKILL.md  (core ordnung-* + persona skills)
loaded on demand         a skill's references/, docs/decisions/
never read at task time  agent/*.archive.md, docs/archive/
```

The loop a session runs, and the one that runs after a compaction:

```mermaid
flowchart TD
    A[Agent starts, or its context was just summarised] --> B["Harness re-injects AGENTS.md"]
    B --> C["ordnung-resume: run the checker, read PROJECT.md, read the STATUS.md HANDOFF"]
    C --> D["Re-load the skills and constraints the HANDOFF names"]
    D --> E["Work under the kernel and the triggered skills"]
    E --> F["Checkpoint: write the HANDOFF, promote anything durable to PROJECT.md, file new work on TASKS.md"]
    F --> E
```

Plain-text version, for non-rendering contexts:

```
agent starts, or a summary just happened
  └─ the harness re-injects AGENTS.md → "run ordnung-resume"
       └─ ordnung-resume: checker → PROJECT.md → STATUS.md HANDOFF → re-load named skills
            └─ work: persona and core skills load on their own triggers
                 └─ checkpoint before a long run, after any check or decision
                      ├─ the task in hand → STATUS.md
                      ├─ anything that outlives the task → PROJECT.md or docs/decisions/
                      └─ new work → TASKS.md, then loop
```

The design idea in one sentence: **durable state lives in files, not in conversation history.**
Why each piece is shaped this way is in [docs/design.md](docs/design.md) and the decision records in
[docs/decisions/](docs/decisions/).

## Write your own persona 🤝

Ordnung is built to grow: **your take on an agent contract is welcome here.** Maybe you have a
discipline for data-science notebooks, homelab operations or legal drafting that actually keeps an
agent honest. The hard parts ship with the repo — the kernel, the six core skills, the checker, the
installer, the memory templates — so you bring the specialist flavour and nothing else.

Authoring is itself a persona here: start with
[`ord-ca-skill-authoring`](personas/contract-authoring/skills/ord-ca-skill-authoring/SKILL.md) (how a
`SKILL.md` and a `persona.md` are built, and what makes a description route well), continue with
[`ord-ca-evals`](personas/contract-authoring/skills/ord-ca-evals/SKILL.md) (proving a skill does something
with and without-skill runs, not by argument), and read
[docs/decisions/](docs/decisions/) for why the contract is shaped as it is. A persona is not
finished until an eval case says so — that rule applies to contributions too.

## This repository runs its own contract

The root folder is a bootstrapped `contract-authoring` project, installed with
`tools/install . --persona contract-authoring --dev --force`. In dev mode the skills, checker and
templates are symlinks into the source tree, so the contract this repository works under is always
the one it ships. Its memory lives in `agent/` like any project's, and the checker runs as the
pre-commit hook.

Both checks must pass before a contract or tooling change is committed:

```bash
python3 agent/ordnung_check                                        # size, schema, freshness, IDs
uv run --with pytest --no-project python -m pytest tests/ -q       # checker and installer tests
```

Where a command in this repository says `python3`, a Windows host normally wants `python` (or `py`).
The pre-commit hook the checker installs already picks the right one for the machine it was written
on. If tool output shows mojibake where an em dash should be, that is the console codepage, not the
files (`chcp 65001` switches the console to UTF-8).

## From Ordnung v1?

v1 is frozen at tag [`contracts-v1.4.0`](https://github.com/whoogsteder/Ordnung-The-AI-Agent-contract-repository/tree/contracts-v1.4.0);
[docs/lineage.md](docs/lineage.md) says where every v1 piece went and why. Installing a 2.x persona
into a v1 project is supported — `ordnung-bootstrap` recognises a v1 layout and migrates it.

## Where to read more

- [docs/design.md](docs/design.md) — the requirements, what v1 measured as broken, the layer model,
  the compaction strategy.
- [docs/decisions/](docs/decisions/) — one record per decision that shaped the contract.
- [docs/harness-matrix.md](docs/harness-matrix.md) — how each agent finds and loads skills, and
  what has not been tested yet.
- [docs/field-tests/feedback.md](docs/field-tests/feedback.md) — what real projects reported back.
- [CHANGELOG.md](CHANGELOG.md) — releases, and what each one changed.
- [LICENSE](LICENSE) — what you may do with this.
