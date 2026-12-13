# Brief 001 — the indie-dev persona (T-27)

**Purpose**: build a new Ordnung persona `indie-dev`: a taskboard-driven, autonomous
software-development persona for low-stakes projects — first practical use is very simple
game development. Deliverable: `personas/indie-dev/persona.md` in the existing persona
format (frontmatter, kernel rules 9–12, skills rows, bootstrap questions).

**Operator answers, 2026-12-13** (requirements session, rounds 1–2).

## Must (settled by the operator)

- **Name/slug**: `indie-dev`, version 1.0.0. "Generic agentic coding assistant" was
  rejected as too broad to act on; `game-dev` avoided (too narrow, confusable with the
  existing game-hosting persona, which delivers game *servers*).
- **Skills**: the core skills plus the generic `ord-grilling` and `ord-python`.
  No persona-specific skills for now.
- **Taskboard style as in iac**: break the request into tasks, then work through the
  task list (kernel `ordnung-board`). This part is proven in iac field use.
- **Autonomy**: the agent keeps working on any job that does not require input;
  mistakes are less impactful than in iac field work, so per-task halting is not needed.
- **Requirements up front**: still collected through a grilling session with the operator.
- **PR policy**:
  - Code generation and code changes: worked on in batches, pushed to GitHub; PRs are
    infrequent — roughly every 3 hours — unless a PR is needed to continue development.
  - Security-related tasks (AAA, TLS configuration, etc.): straight into a PR, clearly
    marked as an important change or addition.
  - Infrastructure/system deployment tasks, if the operator requests them: PR raised and
    held for a merge by the operator. Deployment is never treated as code development.
- **Merge authority**: asked as a question to the operator at bootstrap. If the operator
  agrees the agent may merge, that is recorded in the memory files; whenever the agent
  knows the operator has resumed a session, it states whether this self-merge option is set.
- **"Needs input"** (stops the agent on a job): an open ledger question (Q-NN), a
  destructive or outward-facing action (kernel non-negotiable 7 — the persona may not
  waive it), or a scope change.
- **No GitHub / no git-supported remote**: still use git locally to retain commit
  history; nothing is pushed.
- **Decision records**: `docs/decisions/`, DR-NNN.
- **Bootstrap**: ask for an already-existing repo or permission to publish. Default is
  publishing a **private** GitHub repository; a public repo only on the operator's
  explicit ask. Set a baseline branch-naming scheme for the agent to suggest; the
  operator accepts the defaults or offers new versions.

## Should (agent proposals — confirm or override)

- **Branch-naming baseline** to suggest at bootstrap: `<type>_<topic>` (the iac
  convention), e.g. `feat_game-loop`, `fix_save-load`.
- **Kernel rules 9–12 will cover**: (9) a task is done when its tests/checks pass and
  docs are updated, with the command and result in `evidence:`; (10) the autonomy rule
  and the three "needs input" triggers; (11) security-related changes always go
  straight into a PR; (12) the PR cadence — batched code PRs, security PRs immediate,
  deployment PRs held for the operator, self-merge only with recorded permission and
  restated on resume.

## Not required

- Persona-specific skills, game-engine skills, deployment automation.

## Implementation context

- New `personas/indie-dev/persona.md` only; no kernel, template, checker or installer
  change expected, so installed projects are unaffected. Still: CHANGELOG entry
  (additive), REPO-MAP personas row, README persona list if it enumerates personas.
- Gate before done: `pytest tests/` and `python3 agent/ordnung_check` pass.

## Open decisions

- None. All operator questions answered 2026-12-13. This brief awaits the operator's
  confirmation (the grilling gate) before any persona.md is written.

## Confirmation

- 2026-12-13: confirmed in the operator's words — "Yes, the brief looks good, please continue".
  Both agent proposals (branch-naming baseline `<type>_<topic>`; the kernel rules 9–12 topics)
  were included in the confirmed brief. Built the same day: `personas/indie-dev/persona.md`,
  installer guard for personas without a `skills/` directory, pytest 59/59, CHANGELOG entry.