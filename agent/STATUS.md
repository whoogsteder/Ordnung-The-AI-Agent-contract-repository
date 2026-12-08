# STATUS — the task in hand (≤ 40 lines; strategic facts go to PROJECT.md)

## HANDOFF
task: T-25 Eval cases for the generic skills (ordnung-python, ordnung-grilling)
status: IN_PROGRESS
next_action: Load ord-ca-evals; design one case per skill whose fixture forces the discriminating path (python: a tempting shell-out/unpickle/lock-skip shortcut; grilling: a draft request with no confirmed brief), then author, stage, run both arms, grade.
skills: [ordnung-resume, ordnung-checkpoint, ord-ca-evals, ord-ca-skill-authoring, skill-creator]
constraints:
  - Operator 2026-12-07: T-05 → T-08 → T-25, no pausing; tasks needing the operator (T-03, T-12, T-27) stay parked.
  - T-05 lessons: kernel rules + companions + fixture clues carry behaviour in the baseline — graders must target what ONLY the skill under test adds, and fixtures must force the discriminating path (a baseline that takes the shortcut must fail the grader).
  - Prompt must not state the discriminating stance; fixture clues must not hand over the spec; no Q-NN tokens in fixtures; verify graders point the RIGHT way before crediting discrimination (T-28).
  - place-files.sh: ABSOLUTE path, invoked from inside the target dir. Checker: STATUS last_update ≥ mtime, not future; re-stamp from date and check in the same shell.
  - Kernel rule 9: the case must cover the behaviour claim; this repo is public — no field names or secrets in fixtures.
files: skills/generic/ordnung-python/, skills/generic/ordnung-grilling/ (new evals/ dirs); skills/core/ordnung-board/evals/* and personas/iac/skills/ord-iac-live/evals/live-write-discipline/ as layout precedents
evidence: T-08 closed at this commit — 8/8 descriptions audited, 0 defects, 0 changes; T-32 filed; pytest 57 passed, ordnung_check ok.
last_update: 2026-12-08T22:38

## Plan
- [ ] read ord-ca-evals (case layout, place-files, grading procedure) + the two skills' bodies
- [ ] design the two fixtures so the shortcut/brief-less-draft is the tempting path (baseline
      plausibly takes it) and the skill's rule changes the outcome; graders target skill-unique
      behaviour only
- [ ] author cases (prompt.md, case.yaml, graders/, files/, place-files.sh), stage, checker-verify
- [ ] run both arms per case; grade into grading.json; review verdicts for right-way
      discrimination (T-28 lesson)
- [ ] close T-25 honestly (board move, archives, gates, commit+push); file redesign tasks for
      any missed done criterion

## Notes for the next action
T-25's done criterion names the discriminating behaviour explicitly: python case catches a
baseline that shells out, unpickles or skips the lock; grilling case catches a baseline that
drafts without a confirmed brief. The kernel does not mandate those rules — the skills do — so
unlike T-05's cases the discrimination potential is real; the fixture must still force the path.
