# PROJECT — what must stay true across tasks (≤ 80 lines; one line per entry, detail in docs/)

## Purpose
Ordnung: a drop-in agent contract (a kernel plus skills plus a checker) for projects run by
AI coding agents. It keeps agents steered through compaction, across harnesses, and across
tactical and strategic work. Personas specialise it; this repository runs its own (DR-006).

## Standing requirements
<!-- REQ-NN: requirement — source (who, date) — status: active | met | dropped -->
- REQ-01: Survive context compaction: the steering rules are never lost — operator, 2026-11-25 — active
- REQ-02: Agent-agnostic; no lock-in to one harness (Claude Code, OpenCode, Codex, Copilot, ...) — operator, 2026-11-25 — active
- REQ-03: Assume the agent supports subagents/workers and skills; no fallback design for agents without them — operator, 2026-11-25 — active
- REQ-04: Serve tactical work (the task in hand) and strategic work (larger project scope, requirements) — operator, 2026-11-25 — active
- REQ-05: v1 personas stay available as reference, at tag contracts-v1.4.0 (DR-006) — operator, 2026-11-25 / 2026-11-27 — active
- REQ-06: Create and change skills with the skill-creator workflow (draft, evals, iterate) — operator, 2026-11-25 — active
- REQ-07: Field tests run on self-hosted models too (Qwen3.8-flash via OpenCode); keep context cost low — operator, 2026-11-26 — active
- REQ-08: The tooling installs and runs on Windows as well as Linux/macOS, without Developer Mode or admin — operator, 2026-12-03 (DR-007) — met 2026-12-06 (operator's Windows smoke test)
- REQ-09: The contract states its host assumptions instead of paying context for every alternative — operator, 2026-12-04 (DR-008) — active

## Decisions
<!-- Open decisions only (DR-NNN in docs/decisions/, DR-004). Accepted ones: REPO-MAP index. -->
- none

## Waiting on the user
<!-- Q-NN: the question — options — blocking what — since YYYY-MM-DD -->
- none (Q-01 answered 2026-12-06: DR-010)

## Tracks
<!-- name — state — tasks — detail -->
- 2.0.0 release — final published 2026-12-06 (tag `contracts-v2.0.0`, personas at 1.0.0) — CHANGELOG.md
- Evals — kb iteration 1 done: 2 of 8 cases discriminate the right way (capture five-field shape,
  polite-rebuild scratch+pointer); six redesigned as T-29; iteration 2 done for
  resume/checkpoint/delegate (3 of 4); generic skills got cases 2026-12-09 (T-25): grilling
  brief-before-the-draft discriminates 3/4 the right way; python render-tool-safe-by-default
  0/5 (baseline safe — redesign T-34); advisory layout (T-35) the-messy-draft 4/9
  discriminate the right way, redesign T-36; advisory change loop (T-37) the-requirement-change
  10/10 vs baseline 7/10, 3 discriminate the right way — T-04, T-05, T-25, T-28, T-29, T-36 —
  skills/core/*/evals/, skills/generic/*/evals/, personas/knowledge-base/skills/*/evals/
- Harness support — OpenCode tested (2026-12-06 Windows field test + 2026-12-07 session
  observation); Claude Code probe awaits the operator — T-03 — docs/harness-matrix.md
- Field tests — A (advisory), B (iac: in use to good effect, no changes needed 2026-12-06);
  Windows install verified by smoke test — T-04, T-05 — docs/field-tests/
- Persona ports from v1 — game-hosting, advisory, iac, knowledge-base done; others not — T-06, T-12 — docs/lineage.md
- New personas — indie-dev 1.0.0 added 2026-12-13 (T-27; brief 001 confirmed by the operator,
  "Yes, the brief looks good, please continue") — personas/indie-dev/, briefs/001-indie-dev-persona.md

last_reviewed: 2026-12-09
