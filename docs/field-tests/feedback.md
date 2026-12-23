# Field-test feedback

The operator's reports from using Ordnung on real projects. Each entry holds what was
observed and what came of it: a decision record, a board task, or "watch". Project names are
generic on purpose: this repository is public. Field projects:
- **A**: an advisory-document repo (advisory persona; run on Qwen3.8-flash via OpenCode,
  self-hosted).
- **B**: an IaC firewall-management tool (iac persona; migrated from v1 on 2026-11-26).

## 2026-11-26: advisory persona, project A
- **Observed:** it spent a good deal of time on research, as it should, and produced a fairly
  brief advisory with detailed decision annexes. The v1 attempt at the same document was about
  28,000 words.
- **Outcome:** a keeper in its current state. No change.

## 2026-11-26: the migration review, project B
- **Decision index.** The operator asked whether storing every decision in PROJECT.md is
  context bloat for large projects. It is.
  - Outcome: DR-004 (only open decisions in PROJECT.md).
- **NOW cap.** The operator reduced it to 2 agent tasks, because "going by the capacity of a
  self-hosted inference engine, more isn't that realistic".
  - Outcome: DR-003.
- **Task processing:** "seems good in this version. Actual use will tell."
  - Outcome: watch.

## 2026-11-26: PROJECT.md growth
- **The question:** can PROJECT.md grow very big, or is it meant to replace ADRs? It is not a
  replacement; most entries pass through and leave it.
- **Gap found:** met or dropped REQs can linger, and nothing forces the review that would remove
  them. A candidate fix: the checker flags met or dropped REQs older than about 14 days, and
  `ordnung-ledger` gains a "promote or retire" step at each board review.
- **Outcome:** the operator chose to use it as it is and report back. Watch.

## 2026-11-27: iac persona, project B
- **Observed:** it is working well, and the task structure works as intended. But "occasionally
  it works too well": low-effort tasks each get their own branch, PR and reviewed merge. The
  operator has instructed the agent several times to do a set in one go.
- **The pain is the merge:** every merge to main needs a second reviewer on the company GitHub.
- **Outcome:** DR-005, PROPOSED and then ACCEPTED the same day, so it can be field-tested in
  project B. It is implemented in `ordnung-board`, `ord-iac-release` and the checker. It includes
  `agent/estimates.md`, so that misjudged estimates leave a record that feeds the improvement
  process.

## 2026-12-23: advisory persona, project A — keeping the advisory current
- **Observed:** after the layout fix the operator found the document "way more readable", and
  asked for less weight on one winning product and more on the shortlist as a whole. They want to
  run the advisory like a code project: new requirements or scope changes go to an agent, which
  amends the released document.
- **Gap:** the persona wrote a first version well but had no change loop. Nothing listed the
  impact of a change before the rewrite, nothing mapped requirements and facts to sections,
  version numbers had no meaning, the reader got no revision history, nothing flagged stale
  sources, and "make a recommendation" forced a single pick.
- **Operator's ruling on tests:** mechanical checks of layout and budgets may ship. A test for one
  product's function must never land verbatim in a skill; an agent may write such checks for a
  given advisory, in that project.
- **Action:** advisory 1.2.0 (T-37) — `references/change.md`, the document lint, the answer shape
  in grilling and the selection profile.
- **First lint run on the field document (after install):** two false positives against a
  legitimate project style. The header carried a ninth field (the valid-until date), which D1
  rejected and D6 then read as a 31-word sentence; the valid-until date was written out
  ("28 February 2027"), which D7 could not read, and the line also named the comparison date.
  Fixed in advisory 1.2.1 (T-38): extra header fields allowed, English written dates read, and
  the first date after "valid until" taken as the end date. The field document then lints clean.

## 2026-12-22: advisory persona, project A — the first selection document's layout
- **Observed:** the operator was happy with the grilling, the research and the comparison, all
  carried in the annexes. The rest read as "a bit messy, unstructured". The review of the
  rendered docx (26 pages, every page inspected) found two causes:
  - **Export:** the project's own Markdown-to-docx converter turned every source line into a
    paragraph, so each hard-wrapped paragraph came out as a column of fragments. There was no
    table of contents, the classification label was missing from the footers, and table header
    rows did not repeat across pages. A text round-trip passed all the same, and the body length
    was measured on the broken render.
  - **Structure:** options examined in full but not shortlisted sat between the shortlist and
    its implementation impact. One throughput figure was stated in four sections and the open
    decisions in two. The first page was paragraphs, not a template, and ran onto page two. Bold
    lead-ins stood in for headings. The comparison cells ran 30 to 40 words, there were no
    figures, and three per-pick impact sections repeated the shared stages.
- **Outcome:** T-35. `ord-adv-advisory` gains `references/layout.md` (front matter with a table
  of contents, a first-page template, the order of sections, one home per fact, headings,
  scannable tables, parallel options in one table, the figures a selection carries, an unwrapped
  source, what the export must deliver). `ord-adv-review` gains a fifth check on the rendered
  pages. New eval case `the-messy-draft`; advisory persona 1.1.0.

## What to watch (from the 2026-11-26 hand-over)
- **Resume after a compaction or a new session.** Does the agent reload the HANDOFF `skills:` and
  restate the `constraints:` before acting?
- **The board.** Does new work land on the board, not in STATUS notes or chat?
- **PROJECT.md.** How fast does it grow towards its cap, and do met REQs get removed?
- **Live safety.** Acceptance before production, and the operator's go before each step.
