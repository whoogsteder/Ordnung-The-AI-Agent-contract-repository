# STATUS — the task in hand (≤ 40 lines; strategic facts go to PROJECT.md)

## HANDOFF
task: T-16 — Rewrite README.md as an introduction, not a release note
status: IN_PROGRESS
next_action: On the operator's go, push the branch and open the PR; archive T-16 when it merges.
skills: [ordnung-checkpoint, ordnung-board, ca-release]
constraints:
  - Public repository: no field-project names, hostnames or account names in anything committed (kernel rule 11).
  - Link v1 material by tag URL at `contracts-v1.4.0`, never by branch (DR-006).
  - Push and PR need the operator's explicit go (kernel rule 7); the rewrite is committed locally only.
files: README.md, img/ordnung_logo.png, CHANGELOG.md, agent/REPO-MAP.md
evidence: `python3 agent/ordnung_check` → ok; `pytest tests/ -q` → 48 passed; every relative README
link resolves (checked 2026-12-03)
last_update: 2026-12-03T20:15

## Plan
- [x] T-14 archived (PR #22 merged 2026-11-29); T-16 claimed into NOW
- [x] Current README (74 lines) compared with `contracts-v1.4.0:README.md` (186 lines); proposal sent
- [x] Operator approved 1–11, the logo and pointing at the `ca-*` skills instead of CONTRIBUTING.md
- [x] README rewritten (162 lines): hook, what a contract is, agent-agnostic, getting started,
  persona table by role and coverage, layer model + loop (mermaid and plain text), authoring
  invitation, self-hosting, both checks, v1 demoted to one section, where to read more
- [x] `img/ordnung_logo.png` restored from the v1 tag; REPO-MAP rows (img/, knowledge-base, README);
  CHANGELOG [Unreleased] Changed entry
- [x] Checked the OS question the operator raised: no README (v1 or 2.x) ever claimed Windows or
  Linux support; filed as Q-01 + T-17 rather than silently adding a prerequisites line
- [ ] Push and PR on the operator's go

## Notes for the next action
The persona table deliberately has no version column: `personas/<p>/persona.md` is the only place a
version is written, because the old table drifted (it said game-hosting 0.1.0-draft against 0.3.0-draft).
The harness list in the agent-agnostic paragraph is desk research only — T-03 still has to fill the
Tested column in `docs/harness-matrix.md`, so the README hedges it rather than claiming it works.
If Q-01 comes back as "document POSIX/WSL", the README gets a prerequisites line in Getting started;
do not write one before the operator answers.
