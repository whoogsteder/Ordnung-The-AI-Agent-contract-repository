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
