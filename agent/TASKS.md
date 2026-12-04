# TASKS

The work board. Every open task lives here and nowhere else (`ordnung-board`). STATUS.md holds
the one task in hand (`task: T-NN`); PROJECT.md holds what must stay true across tasks.

One task per line: `- [T-NN] title — owner: agent|owner|both — ref: <REQ/decision IDs>`, then
indented detail: `after: T-NN`, `done: <checkable criterion>`, at most a few lines of context.
The section is the status: move the line, never copy it. IDs are never reused.

## NOW

- [T-16] Rewrite README.md as an introduction, not a release note — owner: both — ref: DR-006
    The 2.0 rewrite made the README speak to someone who already knows v1 (status line, "Looking for
    v1?", lineage links). The pre-2.x README opened by saying what the project is and who it is for.
    Restore that reader; move the migration material to the docs that already hold it.
    done: the operator approves the proposal; README.md rewritten on `main`; `agent/ordnung_check`
    and `pytest tests/ -q` green.

- [T-17] Windows support: its own installer that copies instead of symlinking — owner: both — ref: REQ-02
    Operator's decision 2026-12-03: Windows is a supported target; the friendly fix is a separate
    Windows script that copies the skills into `.claude/skills` rather than linking, redundancy
    accepted. The POSIX installer keeps its symlink behaviour. Recorded as DR-007.
    Grew on 2026-12-04 to carry the operator's three follow-up decisions from the OS audit (DR-008):
    the kernel's POSIX-shell line, the iac control-node note, and naming the extractor rather than
    `pdftotext` in `adv-review`. T-19, T-20 and T-21 closed into this line.
    done: `tools/install.ps1` installs a persona on Windows without Developer Mode; a test in
    `tests/test_tools.py` covers the copy path; README says how to run it; checker and pytest green.
    Not closeable from Linux: the copy path and the LF hook are derived from documented stdlib
    behaviour, not run on Windows. Needs one operator smoke test — `.\tools\install.ps1 <proj>
    -Persona iac`, then `git commit` in that project to prove the hook fires.

## NEXT

- [T-18] Fix the phantom "kernel rule 13" citation in `kb-corpus` — owner: agent — ref: REQ-06
    `personas/knowledge-base/skills/kb-corpus/SKILL.md:43` cites kernel rule 13; the knowledge-base
    persona defines 9-12 only, so the rule it leans on for "drop the old index" does not exist.
    Either point it at the real rule or state the constraint inline and drop the citation.
    done: no skill in the tree cites a rule the kernel or its persona does not define (a grep for
    `rule 1[3-9]` is empty), `pytest tests/ -q` green.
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
    done: cases for claim, split and close on a board; one iac-live safety case.
- [T-15] Eval case for `gh-python` — owner: agent — ref: REQ-06
    after: T-14
    The port shipped without one, which kernel rule 9 asks for. A case where an agent is asked to add
    a small helper in Python and must reach for the skill: lock as reviewed surface, env parsed once
    at the edge, subprocess argv with a timeout, the gate named with its commands.
    done: one case run with and without the skill, graded, recorded per `ca-evals`.

## LATER

- [T-06] Port iac-web from v1 web.md — owner: agent
    When field project B starts its web scaffold.
- [T-12] Port the remaining v1 personas (administrative, review) — owner: both
    Operator picks the order; research and document-writing are already folded into advisory.
    knowledge-base was split out as T-07 and ported first.
- [T-13] Eval cases for the kb-* persona skills — owner: agent — ref: REQ-06
    after: T-07
    One case per kb skill, run with and without the skill; the kb-retrieval case must fail a
    baseline that treats an endpoint answering 200 as proof of quality.
    done: one case per kb skill with a discriminating assertion, graded into grading.json.
- [T-08] Description optimisation for the core skills (skill-creator) — owner: agent
    after: T-02
- [T-11] Retire met/dropped REQs: checker flag after ~14 days, ledger review step — owner: agent
    Watch item from feedback 2026-11-26; build only if field use shows the gap.

## WAITING

- [T-10] Release contracts-v2.0.0 (final) — owner: both — ref: DR-006
    waits: field feedback from A and B on the rc; personas to 1.0.0 at that point.
