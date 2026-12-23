# Changelog

All notable changes to the Ordnung agent-contract set are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project
adheres to [Semantic Versioning 2.0.0](https://semver.org/spec/v2.0.0.html). A release of the
contract set is an annotated tag `contracts-vX.Y.Z` on `main`; release candidates are
`contracts-vX.Y.Z-rc.N`. From 2.0.0 each persona carries its own `version` in
`personas/<p>/persona.md` (`ord-ca-release`). Entries for 1.x describe the v1 layout
(`contracts/persona/*`), browsable at tag `contracts-v1.4.0`.

## [Unreleased]

### Added
- **`indie-dev` persona** (1.0.0): autonomous development for low-stakes projects — games, tools,
  experiments. Same taskboard discipline as iac, but code work is batched and pushed as it
  finishes, with a PR about every 3 hours (or sooner when a PR unblocks development);
  security-related changes go straight into a PR of their own; deployment or infrastructure tasks
  get a PR held for the operator's merge; self-merge only with permission recorded in the memory
  files, restated on every resume. Ships the core skills plus the generic `ordnung-grilling` and
  `ordnung-python`; no persona-specific skills. Scope confirmed by the operator 2026-12-13
  (`briefs/001-indie-dev-persona.md`).

### Changed
- **`advisory` persona** (1.1.0 → 1.2.0): keep a released advisory current as requirements
  change, run like a code project (`docs/field-tests/feedback.md`, 2026-12-23).
  - `ord-adv-advisory` gains `references/change.md`: a trace file per document (section →
    requirements, facts, decisions), the change loop (record the change, list the impact and
    show it before editing, amend whole sections, review the amendment), version meaning (major
    when the answer changes: a pick, a shortlist member, the order or a branch; minor otherwise),
    a plain-words revision history as the last annex and a redline offer for a major version, and
    project-owned check files. The selection profile asks for the shape of the answer: one pick, a
    ranked shortlist, or a shortlist with the situation each fits; the first-page template follows
    that shape.
  - `ord-adv-review` ships `scripts/doc_lint.py` (stdlib only): hard-wrapped paragraphs, the
    header, IDs in the body, leftover markers, a passed valid-until date, the revision history,
    the body word count, facts without a source, sources past an age limit, trace gaps, and the
    project's own forbid/require checks from a TOML file. The skill runs it before the five
    checks and suggests it in the gate (`[hook] run`). New section: reviewing an amendment.
  - New eval case `ord-adv-advisory/evals/the-requirement-change`; `tests/test_doc_lint.py`.
  - Backward compatible: no checker, template or memory-file change. Installed projects pick it
    up with a re-install.
- **`ordnung-grilling`** (generic): the brief asks for the shape of the answer, writes each
  requirement so it can be checked (how a reviewer tells it holds; a script check, if any, stays
  in the project), and a later change starts with an impact list shown to the user. A changed
  requirement keeps its ID, with the old wording marked superseded. Every persona ships it, so
  each bumps: `iac`, `indie-dev`, `knowledge-base`, `game-hosting` and `contract-authoring`
  1.0.0 → 1.1.0 (no other change to them). Backward compatible; re-install to pick it up.
- **`advisory` persona** (1.0.0 → 1.1.0): layout rules from the project A field review
  (`docs/field-tests/feedback.md`, 2026-12-22).
  - `ord-adv-advisory` gains `references/layout.md`: front matter with a document-control table
    and a table of contents, a first-page template, near misses placed right after the screen,
    one home per fact, headings instead of bold lead-ins, short table cells with captions,
    parallel options in one table, the figures a selection document carries, one line per
    paragraph in the Markdown source, and what every export must deliver. The skill body points
    at it from the outline step, the first-page rule and the page rules, and the self-check now
    lists repeated numbers and gates.
  - `ord-adv-review` gains a fifth check: layout on the rendered output (paragraphs whole, a
    populated table of contents, the label in every footer, repeated table headers, a one-page
    summary, annexes on a new page). It works from page images, or from layout text for a model
    that can't read images. The body's page count comes from the rendered PDF.
  - New eval case `ord-adv-advisory/evals/the-messy-draft`.
  - Backward compatible: no checker, template or memory-file change. Installed projects pick it
    up with a re-install.

### Fixed
- **`advisory` persona** (1.2.0 → 1.2.1): `ord-adv-review`'s `doc_lint.py` no longer flags a
  legitimate header and date style found in the first field run (`docs/field-tests/feedback.md`,
  2026-12-23). D1 accepts a header with fields after the eighth (a project's "valid until", say),
  so a long header is no longer read as a body sentence by D6. D7 reads dates written out in
  English (`28 February 2027`, `28 Feb 2027`, `February 28, 2027`) as well as YYYY-MM-DD, and takes
  the first date after the words "valid until", so a later "compared on" date no longer counts as
  the end date. Eleven new tests.
- **`tools/install`**: a persona with no `skills/` directory (indie-dev ships none) no longer
  crashes the install. Backward compatible — behaviour unchanged for personas with skills.

## [2.0.0] - 2026-12-06

The final release of the 2.0 line: the shape field-tested in rc.1, with the Windows install
feedback folded in. First stable release — all five personas go to `1.0.0` in their
`persona.md`.

### Added
- **Batching low-effort development tasks** (DR-005, accepted 2026-11-27):
  - At claim time, the agent may propose shipping several small, low-risk, decision-free tasks
    as one branch, one PR, one review and one merge, with a per-task effort, impact and risk
    table. The operator decides each proposal.
  - Each task keeps its board line, `done:` and evidence, gets one commit, and gets its own
    archive line.
  - A rejected item holds the whole merge.
  - A task that proves bigger than predicted stops, leaves the batch, goes back to NEXT, and is
    logged in **`agent/estimates.md`**, which uses a fixed one-line format and has a new
    template, `templates/agent/estimates.md`.
  - Where this lives: `ordnung-board` (Batches), `ord-iac-release` (what may share a PR: never ops
    work or live systems except dev/test hosts and, on the operator's word, acceptance; never
    production) and iac kernel rule 12.
- **`ordnung_check`:**
  - tasks sharing a `batch:` line take one NOW slot;
  - every T-NN in the HANDOFF `task:` must sit in NOW;
  - a task outside NOW may not keep a `batch:` line;
  - `agent/estimates.md` lines must follow the DR-005 format.
- **Eval case** `skills/core/ordnung-board/evals/batch-member-grows`: a batched dev task turns
  out to touch the production upgrade script. Written; not yet run.
- **`ordnung-python`** (`skills/generic/`): one Python skill for every project, merging the three
  persona-specific `*-python` skills (DR-010) — toolchain and lock as reviewed supply-chain surface,
  src/scripts/tests layout with env parsed once at the edge, strict typing with validated models at
  the edge, safe-by-default APIs, secrets, reproducible derivatives, serving and privileged access
  behind one allowlisted module, pytest tiers that need no Docker, the commit-blocking gate and its
  suppression debt, and paired docs. No eval case covers it yet (T-25).
- **Windows install** (DR-007, REQ-08): `tools/install.ps1`, a PowerShell wrapper that runs
  `tools/install --copy`, so `.claude/skills` is a copy of `.agents/skills` rather than a symlink —
  creating a symlink on Windows needs Developer Mode or admin, which stopped a default install
  partway. The copy carries a `.ordnung-copy` marker, and a `.claude/skills` that is not ours is
  skipped rather than overwritten. Also fixed for Windows: generated files (`AGENTS.md`, the pointer
  files, `agent/ordnung.toml`, the pre-commit hook) are written with LF, because `Path.write_text`
  would otherwise give the hook a CRLF shebang Git for Windows cannot exec, and the hook now calls
  `python` on Windows instead of `python3`. The POSIX installer's default is unchanged — symlink,
  same hook text as before — so installed projects need no migration.

### Changed
- **The kernel states its shell assumption** (DR-008, REQ-09): one line saying the commands the
  contract names assume a POSIX shell, and that on Windows they run in Git Bash or WSL, or with
  `python` where they say `python3`. Chosen over rewriting every `python3`, `date +%FT%R` and
  `grep … | sort -V | tail -1` in the core skills, which would cost a line per command in every
  project. `AGENTS.md` is re-rendered; the template is 46 lines against its 80-line cap.
  The iac persona gained a *Host assumptions* section (POSIX or WSL control node: Ansible has none on
  Windows), and `ord-adv-review` names the round-trip action instead of `pdftotext`. All five personas
  bump PATCH, because the kernel is shared material.
- **README.md** rewritten as an introduction to the project rather than a 2.0 migration note: what a
  contract is and what it does for a first-time reader, getting started in three steps, personas by
  role and skill coverage (their versions now live only in `persona.md`, not in a stale table), the
  layer model and the session loop, and an invitation to author a persona. The v1 pointer is one
  section at the bottom instead of the second thing a stranger reads. `img/ordnung_logo.png` restored
  from tag `contracts-v1.4.0`.
- game-hosting, advisory, iac and contract-authoring go to 0.2.0-draft, because the shared
  `ordnung-board` changed.
- **Migration** for installed projects: re-run `tools/install <project> --persona <p>`. The
  changes are additive: a board with no `batch:` lines behaves exactly as before.
- **BREAKING — skill naming and three categories** (DR-010):
  - Persona skills are now named `ord-<prefix>-<name>`: `ord-iac-ansible`, `ord-kb-corpus`,
    `ord-gh-steamcmd`, `ord-adv-review`, `ord-ca-release`, and so on. Core keeps `ordnung-*`.
  - New category `skills/generic/` ships to every project like core and never cites a persona:
    `ordnung-python` (merges the three `*-python` skills) and `ordnung-grilling` (was
    `adv-grilling`).
  - All five personas bump MINOR.
  - **Migration:** re-run `tools/install <project> --persona <p>`, then delete the old skill
    directories from `.agents/skills/` (and re-run `tools/install.ps1` on Windows so the
    `.claude/skills` copy refreshes). The installer adds the new names; it does not remove the
    old ones. References to old names in `agent/` memory files are project data and are updated
    as tasks are touched.

### Fixed
- **Windows install friction** (field test 2026-12-06, `docs/field-tests/feedback_windows_install.md`;
  the install path itself works — these are the edges it found):
  - The README and `install.ps1`'s help now carry the `-ExecutionPolicy Bypass` form: on a fresh
    Windows client every policy scope is `Undefined` (effective `Restricted`), so the documented
    `.\tools\install.ps1 ...` fails with "running scripts is disabled on this system".
  - The installer normalises copied files to LF (`copy_lf`): a source checkout with
    `core.autocrlf=true` dragged CRLF into the target's `agent/ordnung_check`. Harmless today
    (CPython tolerates CRLF), fatal for anything executed via a shebang. Three tests cover it.
  - README notes the console-codepage mojibake (`chcp 65001`) so it is not mistaken for a file bug.

## [2.0.0-rc.1] - 2026-11-27

Ordnung replaces the v1 contract set. Same principle (durable state lives in files), new
shape: a short kernel that harnesses reload, skills loaded on demand, and the memory discipline
enforced by a script instead of remembered. Decision records DR-001..006 in `docs/decisions/`.

### Added
- **Kernel** `kernel/AGENTS.md.tmpl`: core rules 1-8, persona rules 9-12, skills table, resume
  instruction for after every summary or compaction (DR-001). Rendered per persona by
  `tools/install`; 53-57 lines.
- **Core skills** `ordnung-resume`, `-checkpoint`, `-board`, `-ledger`, `-delegate`, `-bootstrap`
  (`skills/core/`), canonical in a project's `.agents/skills/` with a `.claude/skills` symlink.
- **Three memory files** (DR-002): `agent/PROJECT.md` (requirements, open decisions only,
  questions, tracks; 80 lines), `agent/TASKS.md` (the board, DR-003; at most 2 agent tasks in
  NOW), `agent/STATUS.md` (HANDOFF with task, skills, constraints, evidence; 40 lines).
- **`tools/ordnung_check`**: caps, HANDOFF schema and freshness, board rules, ID resolution,
  configurable decision scheme via `agent/ordnung.toml` (DR-004), `[hook] run` commands, and
  `--install-hook` for the pre-commit hook.
- **`tools/install`**: renders the kernel, installs skills, checker, templates; `--dev` for this
  repository's own contract.
- **Personas** (all `0.1.0-draft`): `game-hosting` (`gh-*`), `advisory` (`adv-*`, v1
  document-writing + research in one flow), `iac` (`iac-*`), `contract-authoring` (`ca-*`, runs
  this repository).
- **Docs**: `docs/design.md`, `docs/harness-matrix.md` (how each harness finds skills),
  `docs/lineage.md` (where each v1 piece went, linked into the v1 tag),
  `docs/field-tests/feedback.md`.
- **Evals** for resume, checkpoint and delegate (`skills/core/*/evals/`, skill-creator format).

### Removed
- The v1 tree: `contracts/persona/*`, root `rules/`, `tools/check_sync`, `tools/new_persona`,
  `tools/status_fresh`, `docs/authoring/`. Frozen at tag `contracts-v1.4.0` (DR-006).

### Breaking — migrating a v1 project
Install a persona with `tools/install <project> --persona <p>` (AGENTS.md is written as
`AGENTS.md.ordnung-new` when one exists; `--force` to replace), remove the project's `rules/`,
then let the first session run `ordnung-bootstrap`, whose *Migrating from Ordnung v1* section
sorts the v1 STATUS.md into PROJECT.md, the board and a new HANDOFF. An existing `agent/TASKS.md`
board is kept. Point references to `rules/*.md` at the skills that replace them.

## [1.4.0] - 2026-11-27

The final v1 release. From 2.0.0 the repository carries Ordnung: a short kernel in
`AGENTS.md` that harnesses reload, skills loaded on demand, and checks run by a script instead of
remembered rules. This tag freezes v1 as the reference that Ordnung's `docs/lineage.md` links into.
The unmerged tech-writing 2.0.0 rework, superseded by document-writing, is kept as the tag
`archive/tech-writing-v2`.

### Added

- **`knowledge-base` persona 1.0.0** (2026-11-22). For projects that capture knowledge and serve it
  back — a markdown-to-vector tool, an agent-facing search index. Built around the failure mode the
  other personas do not cover: a retrieval system that is fully operational and wrong. The
  repository is the source of truth and the index a rebuildable derivative, so a bad day is
  recoverable (`slot: state-history`). Provenance is a schema requirement, not a convention —
  source, evidence and date, or the item is a draft (`provenance.md`). Inclusion is declared in
  configuration and exclusion is enforced by the indexer, so archived or ignored material cannot be
  smuggled back into a caller's context through a search result (`corpus.md`, `scope.md`). Retrieval
  reports scores and citations, may answer "no result", announces every degraded stage, and treats a
  200 as no evidence of quality (`retrieval.md`). A committed golden question set is the merge gate
  for anything that can affect retrieval, and each new failure mode adds a question (`eval.md`).
  Capture is propose-then-approve with a lint gate on evidence, and an explicit anti-trigger for
  restating what the sources already say (`capture.md`). Tool names and CLI flags are a public
  surface: SemVer, additive first, read-only before write, distinguishable errors (`interfaces.md`).
  Shared CPU-bound backends get batching, content-hash caching, bounded retries and checkpointed
  rebuilds (`resource_discipline.md`). Rationale in
  [contracts/persona/knowledge-base/docs/agent-contract/](contracts/persona/knowledge-base/docs/agent-contract/).
- **`review` persona 1.0.0** (2026-11-17). An independent reviewer for research packs, document drafts
  and requirements briefs. It judges each artefact against its yardstick, the confirmed brief or
  question record, and asks for the yardstick rather than reconstructing it (`review_setup.md`).
  Independence is defined by inputs: the artefact, the yardstick, the sources and the stated reader,
  never the author's notes. It never edits the artefact. Checklists A-F cover fit, facts re-checked at
  the source, options (its own must-have table, a missing-candidate check, freshness, fairness), the
  reader, open decisions and integrity (`checklists.md`). The report has three severities and a
  verdict of pass, pass with fixes or fail (`findings.md`). It runs as a second session with any agent,
  or as a sub-agent given its rules.

### Changed

- **`iac` 1.5.0** (ADR location, 2026-11-21). The layout guide nested ADRs at `docs/architecture/adr/`
  while `rules/adr.md`, `rules/base.md`, `agent/bootstrap.md` and `AGENTS.md` all said `docs/adr/`.
  `docs/adr/` is the single location: ADRs land there and stay there. `docs/architecture/` stays for
  design write-ups, which now link the records that decided them (`ADR-NNN decision N`,
  `../adr/NNN-<topic>.md`) instead of holding them, and an archived design keeps its citations while the
  records never travel into `docs/archive/`. Rationale:
  `contracts/persona/iac/docs/agent-contract/base-contract.md`. Audited the other personas for the same
  mismatch: administrative, document-writing, game-hosting and research use `docs/decisions/`
  consistently across layout guide, rules and bootstrap; `review` ships no decision records.
- **`game-hosting` 2.0.0** (breaking: delivery model, 2026-11-21). The web panel is part of every
  delivery; the operator's choice is local-only or internet-exposed, and game servers never depend on
  the panel being up (by test). One panel may manage several servers: game servers are compose services
  or panel-owned containers by DR, ownership is exclusive, created containers are labelled and
  reconciled from a desired-state file, host ports come from an env-declared range, and a many-server
  panel shows per-container resource usage from the runtime's own statistics. The env file is the
  stack's surface only; game settings live in each game's native config, written through the panel's
  per-game definition. New `python.md` module (uv lock, strict typing, commit-blocking gate). Bootstrap
  asks exposure, server count and panel language instead of "plain compose or frontend". Rationale:
  `docs/agent-contract/panel-platform.md`.
- **Bootstrap, timestamps and archiving without git** (core, all personas + root copy, 2026-11-18;
  from the first field test of the research and review personas). A checkpoint that falls before the
  bootstrap skeleton exists is written as a HANDOFF with `phase: bootstrap`, which also means "resume
  bootstrap". A brief the user opens with is saved verbatim to `agent/intake.md`. `last_update` is read
  from the system clock, never estimated, and a stamp later than the write is invalid, not fresh.
  `tools/status_fresh` reports such a stamp as INVALID, with a test. The Document archiving slot of
  every persona except `tech-writing` gains a fallback for projects without git: plain move, recursive
  search, both logged in STATUS. Bootstrap freshness checks flag future stamps. Manifests:
  administrative, game-hosting, iac, tech-writing and root 1.4.0.
- **`research` 2.0.0** (breaking: pack directory). Packs live in `topics/<topic>/`, not
  `research/<topic>/`; a project root named `research` produced `research/research/<topic>`. The
  receiving writer project still files them under `research/<topic>/`. Also:
  - lifecycle status comes from the vendor's lifecycle record (end-of-sale notices, lifecycle or
    warranty dates), per hardware and OS combination, never from a datasheet (`method.md`,
    `verification.md`);
  - must-have terms that can be read two ways are pinned down when the question is agreed;
  - confirmation is defined (in words, or every open item answered with no objection) and quoted in the
    user's words; a quick scan gets one question round, and only should-haves may go ahead as ASSUMED
    (`question.md`);
  - any option the pack says to buy, quote, test or deploy gets a must-have table, reference lists
    included; a `fail` from a separate review blocks or recalls the hand-over (`research_pack.md`);
  - bootstrap does steps 1 and 2 in one message when the opening brief is complete.
- **`review` 1.1.0**: an author's self-review is not an input and is not read; an embedded yardstick
  is accepted only with the user's quoted confirmation; `derived/` for text extracts and `evidence/` for
  sources the reviewer opened itself (`review_setup.md`). List A checks for ambiguous must-have terms,
  list C defines "shortlisted" and checks lifecycle at the vendor's record (`checklists.md`). New
  verdict `blocked - cannot review`; a new "After the verdict" section covers who receives the report,
  how a `fail` blocks the hand-over, disputes (`rejected`, with both texts), and when a review is closed.
  Re-reviews re-run every row a changed fact or must-have touches, and can withdraw the reviewer's own
  errors (`findings.md`). Contract defects go to a findings log, default `agent_findings.md`
  (`base.md`). The review register gains a status column.
- **`document-writing` 1.2.0**: brief confirmation is defined as for research and quoted; a research
  pack is used only with its review report, and never while its review is `fail` (`requirements.md`,
  `facts.md`); `agent/intake.md` and the merged bootstrap step as for research.
- **`document-writing` and `research` 1.1.0**: the review step in `rules/verification.md` names the
  `review` persona as the separate reviewer and says which inputs to give it.

## [1.3.0] - 2026-11-17

Tagged `contracts-v1.3.0`. The four existing persona manifests and the root dogfood manifest read
`version: 1.3.0`. The two new personas, `document-writing` and `research`, start at `version: 1.0.0`.

### Changed

- **Session continuity: checkpoints instead of a counter** (core, all personas + root copy,
  2026-11-17). The "5+ tool calls since the last update" frequency guard is replaced by moments an
  agent can recognise: before a long run of tool work (write the plan and `next_action` first), after
  files and checks, when something is learned that the next session needs, and before a topic switch
  or reporting back. The redundancy stays as a fallback: "if you cannot say when you last updated
  STATUS.md, update it now". The HANDOFF schema's `last_update` is now described as what makes
  staleness checkable. The bootstrap freshness-check step is re-worded to match. Rationale is in the
  `base-contract.md` pages of `iac` and `administrative`.

### Added

- **Contract digest in every `AGENTS.md`** (all personas + root, 2026-11-17). This is a short list of
  the non-negotiables placed in the entry point, which tools inject themselves and some keep through
  context compaction. Items 1-5 are shared and a few lines are per persona. The first line tells an
  agent that remembers only the digest to re-read `rules/base.md` and `agent/STATUS.md`. Each
  `.github/copilot-instructions.md` gains one reload line pointing at the digest.
  `docs/authoring/persona-anatomy.md` tells authors to rewrite the persona lines of the digest.
- **`document-writing` persona 1.0.0** (2026-11-17). The writing half of document work. It questions
  the user into a one-to-two-page requirements brief that the user confirms before drafting
  (`requirements.md`). It takes facts from a research pack, the user's material or checked lookups,
  never from memory, and puts a must-have check table with every recommendation (`facts.md`). It writes
  a readable body within an agreed page budget with detail in annexes, and no internal ids, rule names
  or agent narration in the text (`writing.md`). It has profiles for seven document types
  (`doc_types.md`) and a four-step review before hand-over (`verification.md`). Classification checks
  apply at release.
- **`research` persona 1.0.0** (2026-11-17). The research half. It agrees a sharp question first
  (`question.md`) and follows a source hierarchy in which memory decides where to look but never what is
  true. It builds a longlist from current portfolios, compatibility lists and reference designs, then
  screens it on checked must-haves (`method.md`). Every fact carries a saved source (`sources.md`). It
  hands over a versioned research pack in a fixed shape (`research_pack.md`) and, on request, a plain
  research brief (`reporting.md`). Its review includes a missing-candidate check.

### Notes

- `tech-writing` stays in the repository as the 1.x reference persona and is only core-synced. Its
  2.0 rework, the source of the two new personas, is kept on branch `feat_tech-writing-v2` and is not
  merged. The field test that drove the change is summarised in
  `contracts/persona/document-writing/docs/agent-contract/design.md`.

## [1.2.0] - 2026-11-10

Tagged `contracts-v1.2.0`. All four persona manifests and the root dogfood manifest read
`version: 1.2.0`.

### Added

- **Document archiving rule** (all four personas + root dogfood copy, 2026-11-10) — a new
  `# Document archiving (mandatory)` section in every `rules/base.md`, marked
  `<!-- slot: documentation -->` so each persona names its own document tree while the heading stays
  identical across personas. The rule treats archiving as a **reference-graph operation, not a file
  move**: the operator decides, the agent only proposes; `git mv` into `docs/archive/<same subpath>/` in
  a commit of its own so rename detection keeps `git log --follow` intact; an
  `ARCHIVED <date> — read-only history; superseded by <path>; <reason>` banner freezing the file; a
  repo-wide `git grep` for the old path *and* the bare filename, re-pointing every citation except
  history files; instructions that tell a reader to write into the archived file re-pointed to a
  writable location; both REPO-MAP rows (directory guide + documentation index) moved with the file;
  🗄️ **ARCHIVED** added as a fourth documentation status marker; the archive is never read during task
  work, the same exclusion as `STATUS.archive.md` and `docs/agent-contract/`.
- **Persona-specific slot bodies** (the reason the section is a slot, not core):
  - `iac` archives `docs/architecture/`, `docs/guides/`, `docs/runbooks/`; **ADRs are not archived** —
    `ADR-NNN` is the citation and the sequence is the index, so retirement stays `Status: CLOSED`
    (`rules/adr.md`).
  - `administrative` archives `docs/guides/`, `docs/procedures/` and superseded template/script paired
    docs; **`records/` is never archived** — it is the audit trail and retention is a legal clock
    (`rules/documents.md`); Decision Records retire by `Status: CLOSED`.
  - `game-hosting` archives superseded `docs/procedures/` and `docs/guides/`; **live operator material
    is never archived** (`docker-compose.yml`, `*.env.example`, `README.md`) — a retired setting is
    removed in a commit naming its decision record, so an operator is never pointed at a setting that no
    longer exists.
  - `tech-writing` splits the tree: `docs/archive/<subpath>/` for project documents and
    `documents/archive/<type>/` for superseded deliverables; the document id and number are never
    reused; the `classification:` label and git-ignore rules travel with the file; **a `released`
    deliverable gets no banner**, because `rules/documents.md` makes it immutable — the document-map row
    with the 🗄️ marker plus the superseding document's change note carry the record.
- **Layout guides carry the archive**: `docs/archive/` in all four `agent/project_layout.md` trees
  (`documents/archive/` in tech-writing), each with a frozen-history guard; the four
  `docs/agent-contract/base-contract.md` pages gained a "Document archiving" rationale section, and
  `docs/authoring/core-sync.md`'s section map names the new slot section.

Manifests (four personas + root) go `1.1.0 → 1.2.0`: a new section is a minor bump. `tools/check_sync`
passes: the section is a slot, its heading text is identical in all five copies, and no `core` section
moved.

The next entry starts when the next contract change lands on `main`.

## [1.1.0] - 2026-11-10

Tagged `contracts-v1.1.0`. All four persona manifests and the root dogfood manifest read
`version: 1.1.0`.

### Added

- **Core: mechanical session-continuity triggers** (all personas + root copy, 2026-11-07). The
  `Session continuity` section stops relying on judgment: any verified command run (pass *or*
  fail), any file created, rewritten or substantially edited, any completed feature and any topic
  switch is an update trigger for `agent/STATUS.md`; a frequency guard forces the write-up after
  five tool calls without one. "Too small to record" is explicitly closed off, and a milestone is
  no longer the unit of work.
- **Core: observable stamp.** The HANDOFF block gains a `last_update:` field, so staleness has a
  value to compare against instead of a hunch.
- **`tools/status_fresh`** (2026-11-07) — the memory-freshness probe: compares the HANDOFF
  `last_update:` against `agent/STATUS.md`'s modification time; exit 0 when current, warning and
  non-zero exit when the stamp is stale, in the future, or missing. Stdlib Python, covered by the
  pytest suite, and run by this repo's own contract at session start and before session end.
- **`game-hosting` persona** (2026-11-07) — dedicated game server hosting: base contract with
  version pinning and save-data protection, `docker_compose.md`, `steamcmd.md`, `web_frontend.md`
  with fail-closed authentication and TLS, and verification against upstream truth.
- **`tech-writing` persona** (2026-11-09) — professional document authoring for IT managers and IT
  administrators: technical designs, advisories, product and feature comparisons, and the briefing
  material around them. Modules: base, verification, classification, documents, open_questions,
  output_formats, comparisons, advisories, visuals, dr.
- **`rules/classification.md`** (tech-writing, always-on, 2026-11-09) — the document license
  picker is replaced by a four-tier distribution ladder, each tier with a canonical statement
  printed on page one and mapped to FIRST TLP:2022 for security recipients: `Public` (CLEAR),
  `Client-shareable` (AMBER), `Internal` (AMBER+STRICT, the default), `Restricted` (RED). The
  three named leaks are closed: derivatives inherit the parent's tier (excerpts, slide cut-outs,
  standalone figure exports, quotations landing in a comparison cell); a document set takes its
  most restrictive label; agent memory (`REPO-MAP.md`, `STATUS.md`) inherits the tier, so a
  `Restricted` set keeps titles and pointers in it, never the facts. Widening a label is recorded
  in a Decision Record *before* the label is applied — no approval gate.
- **Rationale pages**: `classification-and-distribution.md` (tech-writing) and the memory-guard
  sections in the iac / administrative rationale pages.

### Changed

- Licensing is demoted to what it is actually for: rights in third-party material (`rights:`
  entries, travel at every tier) and the code a project ships (`licenses/` stays for generator and
  export scripts). Documents carry a classification tier and a distribution statement, not a
  license.
- The tech-writing `sensitivity:` field is folded into `classification:`; the persona's bootstrap
  step 2 asks the classification question (default `Internal`, non-blocking) in place of the
  license question, and `agent/project_layout.md` gains `distribution/` and `restricted/`.
- README, `agent/REPO-MAP.md` and `CONTRIBUTING.md` registries cover the added personas and tools.

### Removed

- The license question as a document decision in the tech-writing contract (replaced by the
  classification question). Licensing stays in the iac, administrative and game-hosting personas,
  where it was never about documents.

## [1.0.0] - 2026-10-28

Backfilled: no `contracts-v1.0.0` tag exists. Tagging that release was proposed on 2026-11-07 and
canceled by the maintainer (recorded in `agent/STATUS.archive.md`), so the 1.0.0 entry describes the
state of the contract set as published on 2026-10-28.

### Added

- The contract set itself: self-contained drop-in agent contracts, each a folder an agent can be
  pointed at — boot pointer (`AGENTS.md` / `CLAUDE.md`), `rules/`, `agent/` boot material,
  `docs/agent-contract/` rationale. The chat is disposable; durable state lives in files.
- **`iac` persona** — infrastructure-as-code authoring: base contract, verification/test ladder,
  bootstrap lifecycle, `python.md`, `terraform_tfgrunt.md`, `ansible.md`, `web.md`, ADRs.
- **`administrative` persona** — administrative work: base contract, verification/records ladder,
  bootstrap lifecycle, `python.md`, `documents.md`, `financial.md` (audit trail), `approval.md`
  (advice-only and actable classes), Decision Records.
- **Repo-maintainer dogfood contract at the root** — this repository runs its own contract: root
  `AGENTS.md` / `CLAUDE.md`, `rules/base.md`, `rules/verification.md` and `agent/` (manifest,
  bootstrap protocol, STATUS templates). The sync problems the contracts police are the ones the
  repo would otherwise suffer itself.
- **Seam markers** (`<!-- core -->`, `<!-- slot: name -->`, `<!-- persona -->`) in every rule file,
  making shared behavior machine-checkable: core sections must be identical across personas and the
  root copy, slot headings must exist in every persona shipping the file, persona sections are free.
- **`tools/check_sync`** — the seam checker: structure, cross-persona core drift, root-copy drift,
  manifest presence and SemVer shape. Stdlib Python, self-tested by `tests/test_check_sync.py`
  including planted-drift fixtures and a real-repo pass test.
- **`tools/new_persona`** — scaffolds a contributor persona from a template with slot headings
  reset to a TODO line, a fresh manifest and a rationale stub.
- Authoring docs: `docs/authoring/core-sync.md` (marker convention, section map, one-commit rule,
  release and version policy) and `docs/authoring/persona-anatomy.md`; `CONTRIBUTING.md`; the
  README landing page; the `agent/REPO-MAP.md` + `agent/STATUS.md` memory pair with the archiving
  rule.

[Unreleased]: https://github.com/whoogsteder/Ordnung-The-AI-Agent-contract-repository/compare/contracts-v2.0.0-rc.1...HEAD
[2.0.0-rc.1]: https://github.com/whoogsteder/Ordnung-The-AI-Agent-contract-repository/compare/contracts-v1.4.0...contracts-v2.0.0-rc.1
[1.4.0]: https://github.com/whoogsteder/Ordnung-The-AI-Agent-contract-repository/compare/contracts-v1.3.0...contracts-v1.4.0
[1.3.0]: https://github.com/whoogsteder/Ordnung-The-AI-Agent-contract-repository/compare/contracts-v1.2.0...contracts-v1.3.0
[1.2.0]: https://github.com/whoogsteder/Ordnung-The-AI-Agent-contract-repository/compare/contracts-v1.1.0...contracts-v1.2.0
[1.1.0]: https://github.com/whoogsteder/Ordnung-The-AI-Agent-contract-repository/compare/03851d8...contracts-v1.1.0
[1.0.0]: https://github.com/whoogsteder/Ordnung-The-AI-Agent-contract-repository/commits/03851d8
