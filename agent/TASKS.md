# TASKS

The work board. Every open task lives here and nowhere else (`ordnung-board`). STATUS.md holds
the one task in hand (`task: T-NN`); PROJECT.md holds what must stay true across tasks.

One task per line: `- [T-NN] title — owner: agent|owner|both — ref: <REQ/decision IDs>`, then
indented detail: `after: T-NN`, `done: <checkable criterion>`, at most a few lines of context.
The section is the status: move the line, never copy it. IDs are never reused.

## NOW

- [T-10] Release contracts-v2.0.0 (final) — owner: both — ref: DR-006
    The operator's go came 2026-12-06 (with the push/PR of the Windows feedback, PR #24 merged).
    done: `contracts-v2.0.0` annotated tag on the release merge commit, pushed; GitHub release
    published; all five personas at 1.0.0; CHANGELOG `[2.0.0]` dated.

## NEXT
- [T-02] Eval iteration 2 for resume/checkpoint/delegate — owner: agent — ref: REQ-06
    Fixtures to the TASKS.md / open-decisions format; companion skills installed; harder
    checkpoint case (a durable fact not phrased "from now on"); delegate report-length assertion.
    done: iteration-2 benchmark with at least one discriminating assertion per case.
- [T-03] Test skill discovery per harness (Claude Code, OpenCode first) — owner: both — ref: REQ-02
    The four-step probe in docs/harness-matrix.md; record results in its Tested column.
    done: Tested column filled for at least two harnesses.
- [T-04] Eval cases for adv-* from field test A — owner: agent — ref: REQ-06
    done: one case per adv skill, run with and without the skill.
- [T-05] Eval cases for ordnung-board and iac-* from field test B — owner: agent — ref: REQ-06
    after: T-02
    done: cases for claim, split and close on a board; one ord-iac-live safety case.

## LATER

- [T-06] Port iac-web from v1 web.md — owner: agent
    When field project B starts its web scaffold.
- [T-12] Port the remaining v1 personas (administrative, review) — owner: both
    Operator picks the order; research and document-writing are already folded into advisory.
    knowledge-base was split out as T-07 and ported first.
- [T-13] Eval cases for the kb-* persona skills — owner: agent — ref: REQ-06
    after: T-07
    One case per kb skill, run with and without the skill; the ord-kb-retrieval case must fail a
    baseline that treats an endpoint answering 200 as proof of quality.
    done: one case per kb skill with a discriminating assertion, graded into grading.json.
- [T-08] Description optimisation for the core skills (skill-creator) — owner: agent
    after: T-02
- [T-11] Retire met/dropped REQs: checker flag after ~14 days, ledger review step — owner: agent
    Watch item from feedback 2026-11-26; build only if field use shows the gap.

- [T-25] Eval cases for the generic skills — owner: agent — ref: REQ-06, DR-010
    after: T-02
    `ordnung-python` and `ordnung-grilling` shipped without eval cases (kernel rule 9 gap, stated
    plainly in the T-24 PR). One case each, run with and without the skill: the python case must
    catch a baseline that shells out, unpickles or skips the lock; the grilling case must catch a
    baseline that drafts without a confirmed brief.
    done: one case per skill with a discriminating assertion, graded into grading.json per `ord-ca-evals`.

- [T-27] Scope and build the new persona — owner: both
    The operator was prompted to build a new persona (2026-12-06) and will come back to it;
    the scope is the operator's to state.
    done: written at claim time.

## WAITING

(empty)
