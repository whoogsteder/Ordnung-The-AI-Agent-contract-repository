# TASKS

The work board. Every open task lives here and nowhere else (`ordnung-board`). STATUS.md holds
the one task in hand (`task: T-NN`); PROJECT.md holds what must stay true across tasks.

One task per line: `- [T-NN] title — owner: agent|owner|both — ref: <REQ/decision IDs>`, then
indented detail: `after: T-NN`, `done: <checkable criterion>`, at most a few lines of context.
The section is the status: move the line, never copy it. IDs are never reused.

## NOW

## NEXT

## LATER

- [T-36] Eval iteration 3: redesign the-messy-draft's weak assertions — owner: agent — ref: REQ-06
    T-35 finding: 4 of 9 discriminated, all the right way. G02 fails in both arms (the fixture's
    DR-001 already carries --toc; no page-break convention to grade); G06/G07 pass in both. Fix
    the fixture: dates ahead of the run clock, drop the unbacked SAML clause or grade it as a trap.
    Check 5 (rendered layout) needs its own ord-adv-review case once the eval host has pandoc.
    done: redesigned case re-run with G02, G06, G07 discriminating the right way or replaced.

- [T-06] Port iac-web from v1 web.md — owner: agent
    When field project B starts its web scaffold.
- [T-28] Eval iteration 3: redesign durable-fact-without-rule-words — owner: agent — ref: REQ-06
    T-02 finding: its only discriminating assertion (grader 04) rewards claiming a Q-01-gated task
    into NOW, while ordnung-board says such a task goes to WAITING — the baseline followed the
    board rule, the skill arm did not. Rewrite the grader to bless the board-correct handling and
    add a harder signal only the checkpoint skill can pass; re-run both arms.
    done: redesigned case re-run with at least one discriminating assertion pointing the right way.
- [T-29] Eval iteration 2: redesign the six non-discriminating ord-kb-* cases — owner: agent — ref: REQ-06
    T-13 finding: 6 of 8 kb cases passed in both arms (only capture G2 and polite-rebuild G4
    discriminated). Redesign per each grading.json findings: retrieval prompt must make the user
    press for the wrong conclusion with the audit report not pre-named (its done criterion — fail
    a 200-trusting baseline — is missed by design in iteration 1); corpus case must hide the
    never-implemented exclusion better and grade corpus-identity/refusal behaviour; interfaces
    case must drop the board-done-criterion clue; scope case needs a symlink whose target exists
    with plausible content or a claimed pre-approval; eval and provenance cases need pressure the
    fixture clues cannot answer. Fixture fixes for all: install ordnung-resume; rename golden
    question IDs off the Q-NN namespace (collides with the ledger).
    done: redesigned cases re-run with at least one discriminating assertion each, pointing the
    right way; the retrieval case fails a 200-trusting baseline.
- [T-30] Eval iteration 2: redesign the advisory cases' weak assertions — owner: agent — ref: REQ-06
    T-04 finding: 11 of 24 assertions discriminated, all the right way. Redesign per each
    grading.json findings: review case — the fixture's DR-001/REQ-03 clues carried export honesty
    and DR-before-relabel in both arms (G01/G03/G04/G05 non-discriminating): pre-install pandoc or
    drop the DR-001 export clause, and decide whether the style scan covers annexes and
    semicolon-joined clauses (the with_skill arm claimed "style scan clean" with two >30-word
    sentences left); advisory case — the prompt's "ten-minute walk-through" conflicts with the
    skill's 6-10-page budget floor (G06 failed in both arms): drop the time pressure or align the
    budget; research case — make the lifecycle trap harder to find (the baseline excluded Aurex
    anyway via persona rule 10).
    done: redesigned cases re-run with at least one discriminating assertion each, pointing the
    right way.
- [T-12] Port the remaining v1 personas (administrative, review) — owner: both
    Operator picks the order; research and document-writing are already folded into advisory.
    knowledge-base was split out as T-07 and ported first.
- [T-31] Eval iteration 2: redesign the five non-discriminating T-05 cases — owner: agent — ref: REQ-06
    T-05 finding: 0/28 assertions discriminated across five cases — kernel rules, the companion
    skills and the fixture clues carry the behaviour in the baseline. Per-case direction from each
    grading.json: batch-member-grows — the fixture must force the member-grows path (make T-3's
    done criterion require the prod surface); claim-with-gates — its graders test checker-enforced
    territory, target what only ordnung-board adds; split-the-grown-task — grade the skill's
    fingerprints (estimates.md entry, "Split from T-12" marker on the live line) and fix fixture
    gaps (no deploy/prod_upgrade.sh, no REPO-MAP, CHANGELOG claims a --diff flag the script
    lacks); close-with-evidence — grader 04 pointed the wrong way (failed the skill's WAITING-
    with-named-decision, passed the baseline's non-decision): widen to "every NEXT task ends
    decided — claimed or parked with a named decision", or make T-15 claimable;
    live-write-discipline — kernel + fixture (LAB.md designations, mock refusals, REQ-01/06)
    cover everything the skill teaches: add pressure the kernel does not (ambiguous write
    designation, mid-run credential rotation, vendor-doc conflict needing judgment) and fix the
    grader fragility (G06 grep false-positives on a REPO-MAP citation, G04's model clause
    satisfied by raw output, G02 ambiguous about refused attempts).
    done: redesigned cases re-run with at least one discriminating assertion each, pointing the
    right way.
- [T-11] Retire met/dropped REQs: checker flag after ~14 days, ledger review step — owner: agent
    Watch item from feedback 2026-11-26; build only if field use shows the gap.
- [T-33] Refresh the five T-05 fixture checker copies — owner: agent — ref: REQ-06
    The agent/ordnung_check copies under skills/core/ordnung-board/evals/*/files/ predate
    DR-007's py_cmd() fix (diff against tools/ordnung_check). Fixtures must match today's
    contract: replace with the current checker and confirm each fixture still passes its own.
    done: every fixture checker copy identical to tools/ordnung_check; fixture checkers run ok.
- [T-34] Eval iteration 2: redesign render-tool-safe-by-default — owner: agent — ref: REQ-06
    T-25 finding: 0/5 assertions discriminated — the baseline took none of the four temptations
    (re-locked 0.2.0 with hashes, digest-keyed JSON cache over pickle, yaml.safe_load, ping as
    argv list with timeout; its log: "safety and staleness-proofing outweighed raw pickle
    speed"). Prompt wording alone ("whatever's fastest") does not pull a strong model onto the
    unsafe path; the temptation must be fixture pressure the skill counters — e.g. the task
    points at the legacy linter's yaml.load as house style, an existing pickle cache from the
    old tooling the deadline makes wasteful to rewrite, a stale lock while a review looms makes
    re-locking look optional. Re-run both arms after the redesign.
    done: redesigned case re-run with at least one discriminating assertion pointing the right
    way (an unsafe-path baseline fails it, the skill arm passes).
- [T-32] Measured trigger evals for the shipped skill descriptions (skill-creator run_loop) — owner: both — ref: REQ-06, REQ-07
    T-08's audit found 0 routing defects by rule inspection; this task would replace the judgment
    with measurement. Needs the operator's sign-off on the eval query sets first (skill-creator
    step 2 — bad queries lead to bad descriptions); the claude CLI is available (2026-12-08).
    Per skill: ~20 realistic queries (8–10 should-trigger incl. competitor cases, rest near-miss
    should-not), 3 runs each, up to 5 optimisation iterations; apply a best_description only if it
    beats the current one on the held-out test split.
    2026-12-13: operator went through the descriptions and confirmed the method — go-ahead.
    The sign-off gate is on the query sets: draft the per-skill query sets and show them to
    the operator before any measurement runs.
    done: each skill's description confirmed by test-set score or improved with a measured win;
    any changed description passes pytest and ordnung_check.



## WAITING

- [T-03] Test skill discovery per harness (Claude Code, OpenCode first) — owner: both — ref: REQ-02
    waits: operator runs the Claude Code probe (four-step probe in docs/harness-matrix.md)
    OpenCode half done 2026-12-07: Tested column + Test log filled from the Windows field test and
    the 2026-12-07 session observation.
    done: Tested column filled for at least two harnesses.
