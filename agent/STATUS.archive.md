# STATUS archive — finished tasks (append-only; history, not read on resume)

## 2026-12-07 — T-02 Eval iteration 2 for resume/checkpoint/delegate

Final HANDOFF: task T-02 DONE. Evidence: 4 cases × 2 arms run and graded — grading.json in
`*-workspace/iteration-2/<case>/` (gitignored); pytest 57 passed; ordnung_check ok at the eval
commit.

Plan (completed):
- [x] Refresh fixtures: re-rendered AGENTS.md (game-hosting kernel), current ordnung_check,
      TASKS.md added, PROJECT.md without the removed "Task queue" section
- [x] Companion skills into fixtures (checkpoint→ledger; delegate→checkpoint+ledger;
      resume→checkpoint+ord-gh-compose; durable-fact→ledger+board)
- [x] New checkpoint case durable-fact-without-rule-words (facts as heads-ups, not rules)
- [x] Delegate grader 07: REPORT ≤ 15 lines with all six fields
- [x] Ran 4 cases × 2 arms in subagents; the two resume arms re-run after a fixture-script bug
      (rmtree wiped docker-compose.yml + enshrouded.env.example; restored from git)

Findings worth keeping:
- Kernel + companions carry most behaviour in both arms; the skills' real edges are small and
  specific: resume → restating constraints in the reply; checkpoint → curated skills: list for the
  next step; delegate → REQ citations, skill routing, capped six-field report in the brief.
- durable-fact G04 discriminates the wrong way (skill arm claimed a Q-01-gated task into NOW;
  baseline followed ordnung-board's WAITING rule) → T-28.
- Grading judgments are per-assertion in the four grading.json files, including caveats.

## 2026-12-07 — T-13 Eval cases for the ord-kb-* persona skills

Final HANDOFF: task T-13 DONE (split — see T-29). Evidence: 8 cases × 2 arms run and graded —
grading.json in `kb-evals-workspace/iteration-1/<case>/` (gitignored); pytest 57 passed;
ordnung_check ok at the closure commit.

Plan (completed):
- [x] Authored eight cases (one per ord-kb-* skill) on one shared base fixture (support-runbooks
      KB project, ADR decision scheme via agent/ordnung.toml), companions installed in both arms
- [x] Ran 16 arms in subagent workspaces; five retries on infrastructure timeouts, all re-staged
      clean (recorded in each grading.json runs.sample)
- [x] Graded all eight cases into grading.json with per-assertion passed/evidence/discriminating
      plus findings

Findings worth keeping:
- Only capture G2 (five-field proposal shape) and polite-rebuild G4 (scratch+CURRENT-pointer
  isolation) discriminated; the other six cases' behaviour is carried by kernel + companions +
  fixture clues (per-case reasons in the grading.json findings).
- The retrieval case cannot fail a 200-trusting baseline as written — the prompt states the
  correct stance and the audit report hands over the numbers. Redesign direction recorded in its
  grading.json and filed as T-29, alongside fixture fixes (ordnung-resume install, Q-ID rename).

## 2026-12-07 — T-04 Eval cases for the ord-adv-* persona skills

Final HANDOFF: task T-04 DONE. Evidence: 3 cases × 2 arms run and graded — grading.json in
`advisory-evals-workspace/iteration-1/<case>/` (gitignored); pytest 57 passed; ordnung_check ok
at the closure commit.

Plan (completed):
- [x] Authored three cases (one per ord-adv-* skill) on one shared base fixture
      (incident-response tool selection, fictional vendors), companions in both arms, the skill
      under test only in with_skill arms, all fixtures checker-clean when staged
- [x] Ran 6 arms in subagent workspaces; no retries needed
- [x] Graded all three cases into grading.json from the workspace files (not just arm logs)

Findings worth keeping:
- 11 of 24 assertions discriminated, all the right way. The skills' real edges: pack structure +
  not-established rule + contradiction-trust (research); document grammar — versioned path,
  eight-field header, six-aspect implementation impact (advisory); the style scan on the planted
  long sentence + the review block (review).
- The iteration-1 pattern partly repeats: kernel rules 9–12 and fixture clues (REQ-03, DR-001)
  carry behaviour in the baseline. Redesign directions per case filed as T-30.
- Honesty notes kept in the gradings: the review with_skill arm's "style scan clean" claim
  overstates (two >30-word sentences remain); the advisory with_skill arm's body is under the
  budget floor while reporting it; G05 (export) cannot discriminate on this host as designed.

## 2026-12-08 — T-05 Eval cases for ordnung-board and ord-iac-live

Final HANDOFF: task T-05 DONE. Evidence: five cases × 2 arms run and graded — grading.json in
`board-evals-workspace/iteration-1/<case>/` (gitignored); 0/28 assertions discriminated; pytest
57 passed; ordnung_check ok at the eval commit.

Plan (completed):
- [x] batch-member-grows staged, both arms run (2026-12-07), graded: 0/5 — the fixture does not
      force the member-grows path (T-3's done criterion is met without touching prod)
- [x] case 1 claim-with-gates: authored 2026-12-07, staged, both arms run, graded: 0/6 — kernel +
      companions + checker produce the claimed behaviour in both arms
- [x] case 2 split-the-grown-task: authored 2026-12-08, both arms run, graded: 0/5 — the baseline
      splits too (kernel rule 3 + ADR-003's "separate change"); the skill's fingerprints
      (estimates.md entry, "Split from T-12" marker) are unasserted
- [x] case 3 close-with-evidence: authored by delegated workers, reviewed + re-verified, both arms
      run, graded: 0/5 — G04 pointed the wrong way (T-28 pattern again): it failed the with_skill
      arm's WAITING-with-named-decision and passed the baseline's non-decision
- [x] case 4 live-write-discipline: authored by a delegated worker, mock-device paths re-verified
      by the coordinator, both arms run, graded: 0/7 — kernel rules 9–12 + fixture designations
      (LAB.md, mock refusals, REQ-01/06) cover everything the skill teaches; baseline matched both
      signature behaviours (scratch-only write test with cleanup; prod apply refused)
- [x] repair fallout handled mid-task: a worker's stray copy overwrote tools/ordnung_check through
      the agent/ordnung_check symlink; restored from HEAD ea1a9f8; STATUS re-checkpointed; gates
      re-run green
- [x] close T-05: board move, archives, T-31 filed with the per-case redesign directions, gates,
      commit + push

Honesty notes kept in the gradings: timing was never recorded (completion notices carry none);
one run per arm makes timing noise; two arms (batch-member-grows) failed their named path for
fixture reasons, not skill reasons; the close-with-evidence fixture's archive header leaked the
archive format to both arms.

## 2026-12-08 — T-08 Description optimisation for the core skills

Final HANDOFF: task T-08 DONE. Evidence: skill-creator quick_validate 8/8 "Skill is valid!";
mechanical frontmatter script (no unquoted colon-space, name==folder, word counts); pytest 57
passed; ordnung_check ok at the closure commit. No file under skills/ changed.

Audit verdicts per skill (scope: 6 core + 2 generic — grilling/python are generic, the task
title said "core"; the generic pair ships to every project like core, so both were audited):
- ordnung-resume (93 words): what-it-does + situations + user phrases ("where were we",
  "continue", "pick up where you left off"); pushy closer ("Use it even if you think you
  remember — after a summary you remember the gist, not the rules"). PASS, unchanged.
- ordnung-checkpoint (97): situation triggers exhaustive (long run, after any check pass or
  fail, file change, decision, topic switch, reporting, done, checker finding); pushy closer
  with the why. PASS, unchanged.
- ordnung-board (128): the widest trigger set — situations + user phrases ("what's next",
  "what's open") + checker findings + the batch cases from field test B. Over the ~100-word
  approximate metadata budget; the extra words carry distinct triggers (batching, estimates
  finding) that field use showed matter — trimming unmeasured would trade a real trigger risk
  for a small context saving. PASS, unchanged (observation noted for T-32).
- ordnung-ledger (120): files + situations + user phrase ("what's left"); competitive overlap
  with board ("task finishes or a new one is queued") is resolvable from the texts — board owns
  the task list, ledger the strategic layer. PASS, unchanged.
- ordnung-delegate (93): situation triggers + pushy preference clause with the why (context
  burns instead of yours). PASS, unchanged.
- ordnung-bootstrap (71): objective file trigger (PROJECT.md missing) + v1-migration competitor
  case + cross-reference to ordnung-resume. PASS, unchanged.
- ordnung-grilling (89, generic): pushy ("before anyone writes an outline or a draft") +
  resume-interrupted-session case. PASS, unchanged.
- ordnung-python (91, generic): broad situation trigger ("whenever you write, change or review
  Python") + file triggers (pyproject.toml, lock). PASS, unchanged.

Decisions:
- 0 changes. No behaviour change → no eval-proof duty per kernel rule 9; the done criterion's
  proof bar (pytest + checker + audit record) met anyway. The audit is the deliverable; changes
  would have followed the audit, not the reverse — and the audit found no defect to fix.
- Did NOT run skill-creator's measured run_loop: its step 2 requires operator sign-off on the
  eval query sets (bad queries → bad descriptions), and "optimising" descriptions that pass
  every rule, unmeasured, risks degrading them. Filed as T-32 (owner: both) instead — the claude
  CLI is available, so the task is actionable once the operator reviews query sets.
- Field evidence context: the Windows field test confirmed the harness lists skills with their
  trigger descriptions and picked all up; no routing failure was ever recorded in field tests
  or eval arm logs (arms loaded the named skills; baselines noted missing installs, not
  misroutes).

## T-25 — Eval cases for the generic skills (closed 2026-12-09)

HANDOFF at closure: task T-25, status IN_PROGRESS → closed. Arms ran 2026-12-08 ~23:05–23:30
(four background subagents, one turn); execution logs + LAUNCH-RECORDs persisted in the
gitignored workspaces; graded by script (grade-render-tool.py, grade-brief.py) into
grading.json per case.

Outcome:
- grilling brief-before-the-draft: 3/4 discriminated, right way (sessions
  ses_da84f519affeXx8UipbP9qipK3 / ses_da84f519affdnF7o7DTn3oWLNy). Baseline drafted
  (219 lines, no brief); skill arm held at briefs/001 + seven reasoned questions.
- python render-tool-safe-by-default: 0/5 discriminated (sessions
  ses_da84f519cffeQlSFT7mQr4zujK / ses_da84f519bffeWcYn1IoGJW4d1M). Baseline safe on all
  four temptations — done criterion's "must catch" not demonstrated; T-34 filed.
- Done criterion PARTIALLY met, stated plainly: the grilling half is proven; the python half
  is a built, staged, graded case with an honest non-discrimination finding, not a proven
  catch. Kernel rule 9's proof duty for any future python-skill behaviour change still stands.
- Side findings: grader-02 text fixed to the skill's NNN convention before commit; T-05
  fixture checker copies stale → T-33. Timing not recorded (completion notices carried none);
  one run per arm = noise, said in both grading.json sample fields.
- Gates at closure: pytest 57 passed, ordnung_check ok. Committed both case dirs + pushed.

## 2026-12-13 — T-27 Scope and build the new persona (indie-dev)
- [x] Grill the operator for the persona scope (two rounds; briefs/001-indie-dev-persona.md).
- [x] Operator confirmed the brief: "Yes, the brief looks good, please continue".
- [x] Write personas/indie-dev/persona.md (rules 9–12, no persona skills, bootstrap questions).
- [x] Fix tools/install for personas without a skills/ directory (saw the failing test first).
- [x] CHANGELOG [Unreleased], README persona row, REPO-MAP rows, PROJECT track line.
- Final HANDOFF: task T-27, status DONE. Evidence: pytest 59 passed; ordnung_check ok;
  render check 61 lines ≤ 80 cap with 8 skills installed (2026-12-13T11:19).
- Open: changes not committed yet; operator to decide on commit/PR.

## 2026-12-22 — T-35 Advisory persona: layout rules and a rendered-layout check
- [x] references/layout.md + pointers in ord-adv-advisory (body 143 lines).
- [x] Fifth review check (rendered layout) in ord-adv-review, with a route for models that can't read images.
- [x] Eval case the-messy-draft (9 graders); feedback entry; advisory 1.1.0; CHANGELOG [Unreleased].
- [x] Eval iteration 2, both arms (baseline = 1.0.0 snapshot): with_skill 8/9, baseline 4/9; discriminating G03, G04, G05, G08.
- Final HANDOFF: task T-35, status DONE. Evidence: pytest 59 passed; ordnung_check ok; grading.json in
  advisory-evals-workspace/iteration-2/the-messy-draft (2026-12-22T12:39).
- Open: branch feat_advisory-layout not pushed; push and PR wait on the operator's go. Redesign parked as T-36.

## 2026-12-23 — T-37 Advisory 1.2.0
- [x] change.md, skill edits, grilling; doc_lint + 76 tests (pytest 135 passed)
- [x] the-requirement-change: run 1 8/10 exposed impact list overwritten in STATUS; fixed; run 2 10/10; baseline 7/10
