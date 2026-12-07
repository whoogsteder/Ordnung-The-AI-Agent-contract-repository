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
