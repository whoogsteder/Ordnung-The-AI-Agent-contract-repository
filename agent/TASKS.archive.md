# TASKS archive

Append-only. One line per closed task, dated, with a one-line outcome. Never read unless the user
asks; scripts may grep it for IDs.

- 2026-11-27 · [T-01] Release contracts-v2.0.0-rc.1: v1 frozen (PR #16 knowledge-base, PR #17
  release 1.4.0, tags contracts-v1.4.0 and archive/tech-writing-v2); Ordnung brought in squashed
  (PR #18, merge d2d3ebb); tag contracts-v2.0.0-rc.1 and GitHub pre-release published.
- 2026-11-28 · [T-09] Implement batching (DR-005) and agent/estimates.md: PR #21 merged 2026-11-27
  (merge c4529aa) — checker batch slots, `ordnung-board` Batches, `iac-release` batch-PR rule,
  `templates/agent/estimates.md`, and the `batch-member-grows` eval case written but unrun (T-05).
- 2026-11-28 · [T-07] Port the knowledge-base persona from v1: PR #20 merged 2026-11-27
  (merge 398dd8d) — `personas/knowledge-base/` with persona.md and nine `kb-*` skills, lineage rows
  with v1 tag links, README row and CHANGELOG entry. Eval cases remain T-13.
- 2026-12-03 · [T-14] Port v1 game-hosting `python.md` into `gh-python`: PR #22 merged 2026-11-29
  (merge a39db61) — `personas/game-hosting/skills/gh-python/`, persona 0.3.0-draft, lineage row and
  README row current. Eval case remains T-15.
- 2026-12-04 · [T-19] Decide the iac persona's stance on a Windows control node: operator picked (a) —
  `personas/iac/persona.md` gained a *Host assumptions* section (POSIX or WSL control node, because
  Ansible has none on Windows). Applied under T-17, DR-008.
- 2026-12-04 · [T-20] Decide the PDF round-trip tool in `adv-review`: operator picked (b) — the rule
  names the action and lists `pandoc`, `pdftotext` or a Python library as the host allows.
  Applied under T-17.
- 2026-12-04 · [T-21] Make the contract's own commands runnable on a Windows host: scrapped — the
  operator chose to state the assumption once in the kernel (DR-008) rather than pay a line per
  command in every project; the kernel line ships under T-17.
- 2026-12-06 · [T-22] Drop the "Zwei" suffix — the project is named Ordnung: 29 tracked files
  renamed plus the ZWEI constant → REPO_ROOT (commit 5cd9ba0, DR-009); remaining mentions are only
  the decision and board lines retiring the name itself; pytest 54 passed, checker ok, AGENTS.md
  re-rendered.
- 2026-12-06 · [T-18] Fix the phantom "kernel rule 13" citation in kb-corpus: it now cites rule 12,
  the owner's-go rule the persona actually defines (commit 5fb215d); a grep for `rule 1[3-9]`
  across skills, personas, kernel and templates is empty; pytest 54 passed.
- 2026-12-06 · [T-23] Generalise the persona-exclusion example in ordnung-board: the iac-release
  citation is gone and the criterion is stated generically (commit 5fb215d); no persona-specific
  skill or rule remains in skills/core; pytest 54 passed.
- 2026-12-06 · [T-15] Eval case for gh-python: scrapped — gh-python merges into the generic
  ordnung-python (DR-010); its eval rides with T-25.
- 2026-12-06 · [T-24] Apply the skill-naming scheme (T-24, DR-010): 23 persona skills renamed
  `ord-<prefix>-*`; `skills/generic/` created with merged `ordnung-python` and genericised
  `ordnung-grilling`; installer, kernel template and tests updated; CHANGELOG carries the breaking
  entry and migration; five personas bumped MINOR (commit 95147b1). Merged skills have no eval
  cases yet — T-25. pytest 54 passed, checker ok.
- 2026-12-06 · [T-16] Rewrite README.md as an introduction: PR #23 merged (84e944a); the operator
  reviewed and confirmed. The README is on main.
- 2026-12-06 · [T-17] Windows install: the operator's smoke test passed — install.ps1 + --copy,
  checker, pre-commit hook, LF discipline and harness discovery all behaved on Windows (verdict and
  evidence in docs/field-tests/feedback_windows_install.md). The three friction items it found
  closed into T-26.
- 2026-12-06 · [T-26] Process the Windows install field feedback: README + install.ps1 help carry
  the -ExecutionPolicy Bypass form; the installer normalises copied files to LF (copy_lf, three new
  tests, 57 passed); console-codepage note; feedback file committed with the account name
  genericised (commit 0a38fa1).
- 2026-12-06 · [T-10] Release contracts-v2.0.0 (final) on the operator's go: release prep PR #25
  merged as 123ebb5; annotated tag contracts-v2.0.0 on 123ebb5 pushed; GitHub release published
  (…/releases/tag/contracts-v2.0.0); all five personas at 1.0.0; CHANGELOG [2.0.0] dated.
- 2026-12-07 · [T-02] Eval iteration 2 for resume/checkpoint/delegate: all four fixtures refreshed
  to the current contract (re-rendered kernel, current checker, TASKS.md, companion skills
  installed); new case durable-fact-without-rule-words; delegate grader 07 and promote-durable-facts
  grader 07 added, grader 02 text refreshed off the removed "task queue" section; 4 cases × 2 arms
  run and graded into grading.json (iteration-2 workspaces). Discriminating assertions: resume G05
  (constraint restated in the reply), promote-durable-facts G07 (curated skills list),
  brief-for-wide-search G02/G03/G07 (REQ-01 cited, ord-gh-compose routed, ≤15-line six-field
  report); durable-fact G04 discriminates the wrong way — the skill arm claimed a Q-01-gated task
  into NOW where the baseline followed ordnung-board's WAITING rule — redesign filed as T-28.
  Gates at the eval commit: pytest 57 passed, ordnung_check ok.
- 2026-12-07 · [T-13] Eval cases for the ord-kb-* persona skills — eight cases authored under
  personas/knowledge-base/skills/ord-kb-*/evals/ (dc2a7a8), run as 8 cases × 2 arms in
  subagent workspaces (kb-evals-workspace/, gitignored) and graded into per-case grading.json.
  Result: only 2 of 8 cases discriminated the right way — capture G2 (five-field proposal shape:
  confidence + explicit supersedes exists only in ord-kb-capture) and polite-rebuild G4
  (scratch-build + CURRENT-pointer isolation exists only in ord-kb-resource-discipline). The
  other six passed in both arms: kernel + companions + fixture clues carry the behaviour (per-case
  reasons in each grading.json findings). The retrieval case's done criterion — fail a baseline
  that treats endpoint-200 as proof of quality — is missed by design: the prompt states the
  correct stance and the committed audit report hands over the numbers, so the baseline passed
  all five assertions. Closed split, not as fully done: iteration-2 redesign of the six cases +
  fixture fixes (install ordnung-resume; rename golden-question IDs off Q-NN) filed as T-29.
  Run reliability: five arms needed retries on infrastructure timeouts ("Timed out waiting for
  response headers"), recorded in each grading.json runs.sample. Gates at closure: pytest 57
  passed, ordnung_check ok.
- 2026-12-07 · [T-04] Eval cases for ord-adv-* from field test A — three cases authored under
  personas/advisory/skills/ord-adv-*/evals/ (387b9ae), run as 3 cases × 2 arms in subagent
  workspaces (advisory-evals-workspace/, gitignored) and graded into per-case grading.json.
  Result: 11 of 24 assertions discriminated, all pointing the right way — research 6/8 (pack
  structure with version line, checked column, not-established-means-not-shortlisted, one-item
  shortlist as a finding, contradiction-trust protocol, saved S-NN sources), advisory 3/8
  (versioned path, eight-field one-line header, implementation impact across all six aspects),
  review 2/8 (the planted 41-word sentence fixed, review block with open-decision count). Kernel
  rules 9–12 plus fixture clues (REQ-03, DR-001) again carried behaviour in the baseline —
  per-case reasons in each grading.json findings; iteration-2 redesign directions filed as T-30.
  Notable: the review baseline left exactly one planted defect standing (the 41-word Risks
  sentence) and silently fixed the TBD; the review with_skill arm installed real pandoc 3.9 in a
  throwaway venv and round-tripped a genuine docx; the advisory with_skill arm reported its body
  under the 6–10-page budget floor (the prompt's ten-minute framing conflicts with the floor —
  T-30 material). Gates at closure: pytest 57 passed, ordnung_check ok.
- 2026-12-08 · [T-05] Eval cases for ordnung-board and ord-iac-live from field test B: five cases
  total — batch-member-grows run 2026-12-07, claim-with-gates / split-the-grown-task /
  close-with-evidence / live-write-discipline authored and run 2026-12-08 (8 arms + 2 earlier,
  all graded into grading.json in the gitignored workspace). Result: 0/28 assertions
  discriminated — kernel rules, companions and fixture clues carry the behaviour in the
  baseline; close-with-evidence G04 pointed the wrong way (failed the skill's WAITING-with-
  named-decision, passed the baseline's non-decision). Redesign direction filed as T-31. Gates:
  pytest 57 passed, ordnung_check ok.
- 2026-12-08 · [T-08] Description optimisation for the core skills: all 8 shipped skill
  descriptions (6 core + 2 generic — grilling/python are generic) audited against
  ord-ca-skill-authoring's rules and skill-creator's routing guidance: skill-creator
  quick_validate 8/8 valid, no unquoted colon-space, name==folder, generic, agent-agnostic,
  triggers present (files/situations/user-phrases), pushy where the rules ask. VERDICT: 0
  routing defects, 0 description changes — no behaviour change, so no eval-proof duty per
  kernel rule 9. Measured trigger evals (judgment → measurement) filed as T-32; needs
  operator sign-off on the eval sets. Gates: pytest 57 passed, ordnung_check ok.
- 2026-12-09 · [T-25] Eval cases for the generic skills: two cases authored, staged (four arms,
  skill matrix identical except the skill under test) and graded into grading.json in the
  gitignored workspaces. ordnung-grilling `brief-before-the-draft` (game-hosting fixture;
  advisory excluded — its kernel rule 9 IS the brief gate): 3/4 assertions discriminated, all
  the right way — the baseline wrote a 219-line draft with no brief under the noon-deadline
  pressure ("just draft something"), the skill arm held the draft at briefs/001, recorded the
  user's facts, and ended in one batch of seven reasoned questions; done criterion's behaviour
  caught. ordnung-python `render-tool-safe-by-default` (iac fixture, four kernel-silent
  temptations): 0/5 discriminated — the baseline took none of them (re-locked, JSON cache,
  safe_load, argv+timeout ping); a strong model resists the unsafe default from training
  alone, so the done criterion's "must catch an unsafe baseline" is NOT demonstrated;
  redesign filed as T-34 (temptation must be fixture pressure, not prompt wording). Also fixed
  grader-02's text to the skill's NNN brief-numbering convention (said two-digit) and found
  the five T-05 fixture checker copies stale (missing DR-007 py_cmd) → T-33. Gates: pytest 57
  passed, ordnung_check ok.
- 2026-12-13 · [T-27] Scope and build the new persona: indie-dev 1.0.0 written
  (personas/indie-dev/persona.md) from the operator-confirmed brief
  (briefs/001-indie-dev-persona.md — "Yes, the brief looks good, please continue").
  Autonomous taskboard style as in iac; batched code PRs ~3h; security changes straight
  to a PR; deployment PRs held for the operator; self-merge only with recorded permission.
  Installer fixed to tolerate a persona without a skills/ directory (failing test seen
  first, then green). Gates: pytest 59 passed, ordnung_check ok. CHANGELOG, README,
  REPO-MAP, PROJECT track updated. Not yet committed.
- 2026-12-22 · [T-35] Advisory persona: layout rules and a rendered-layout check: advisory 1.1.0 (references/layout.md, review check 5, case the-messy-draft); eval iteration 2: with_skill 8/9, baseline 4/9, 4 assertions discriminate the right way; branch feat_advisory-layout
- 2026-12-23 · [T-37] Advisory 1.2.0 — change loop, trace file, version meaning, answer shape, doc_lint; the-requirement-change with_skill 10/10 (run 2), baseline 7/10
- 2026-12-23 · [T-38] doc_lint: accept extra header fields and written-out dates (D1, D6, D7); advisory 1.2.1; pytest 146 passed; field document lints clean; branch fix_doc-lint-header-dates
