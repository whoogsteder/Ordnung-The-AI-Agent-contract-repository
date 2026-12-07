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
