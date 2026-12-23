---
name: ord-adv-review
description: Review, release and export for advisory and design documents — the five checks before any draft is handed over (fact check against sources, cold reader check, style scan, integrity, layout of the rendered pages), the document lint (hard wraps, IDs in the body, a passed valid-until, unsourced or stale facts, trace gaps, the project's own checks), reviewing an amendment to a released document, using an independent reviewer worker, the review block reported with the draft, classification labels and the content scan at release, choosing and round-tripping the output format (Markdown source, docx, PDF via pandoc). Use this before handing any draft or research pack to the user, when an export looks messy or has no table of contents, before writing that a document or fact is checked, when a document is amended to a new version, when exporting, and when releasing or sending a document out.
---

# Review, release and export

The author reads what they meant to write, not what is on the page. So a separate reviewer does
the fact check and the reader check whenever the harness can run a worker.

## The document lint, first
Run `scripts/doc_lint.py` from this skill's folder on the Markdown source:
`python3 <skill>/scripts/doc_lint.py <document> --pack <pack> --trace <trace> --project agent/PROJECT.md --checks <checks.toml>`
Leave out the options whose file the project doesn't have. The lint covers the mechanical part
of checks 3 and 4: hard-wrapped paragraphs, IDs in the body, leftover markers, a passed
valid-until date, facts without a source, sources past their age limit, trace gaps and the
project's own checks. Its docstring lists every check. Fix every FAIL. It replaces none of the
five checks: a clean lint says nothing about whether the text is true or reads well. Put the
command in the gate (`agent/ordnung.toml`, `[hook] run`), so a commit that breaks the document
stops.

## The five checks, before every draft goes to the user
1. **Fact check.** Re-open the source of every load-bearing fact and confirm that the document
   matches it. For a selection, include the must-have check table.
2. **Reader check.** Read the document as its stated reader would, with no prior context.
   - After the first page, can you name the decision, the recommendation and the open decisions?
   - List every term you had to look up and every sentence you had to read twice, then fix them.
3. **Style scan.** Count the body's pages against the budget. Look for IDs, rule names,
   placeholders, agent narration and sentences over 30 words in the body.
4. **Integrity.** Cross-references resolve, figures exist and are referred to, every cited source
   is in the source list, and facts shared with other documents agree.
5. **Layout, on the rendered output.** An export can pass a text round-trip and still look
   broken, so look at the pages. Render the export to PDF. If you can read images, render the
   first three pages, one page with a table that crosses a page break and the first annex page,
   and look at them. If you can't, read the PDF's layout text (`pdftotext -layout`) and the
   export's own structure (paragraphs, footer, table header rows) instead. It fails if:
   - a paragraph breaks mid-sentence, or one sentence is spread over several paragraphs;
   - the table of contents is missing or empty;
   - the classification label is missing from a footer;
   - a table crossing a page has no repeated header row;
   - the first page runs onto page two;
   - an annex does not start on a new page.

   Count the body's pages from the rendered PDF; never estimate them.

## Using a reviewer worker
Use `ordnung-delegate`. Give the reviewer:
- the draft, the confirmed brief, the research pack and its sources, and the stated reader;
- these five checks, verbatim;
- the fence "do not edit the document; report findings only".

Integrate what it finds and fix the draft. Re-run any check whose result changed.

## Reviewing an amendment
A change to a released document gets its own review (`ord-adv-advisory`, `references/change.md`):
- Check 1 covers every fact in a changed line and every fact in a section on the impact list.
- Checks 2 to 5 cover the whole document. A change in one section can contradict another.
- Every section on the impact list changed, and no section off it did. Explain any exception, or
  fix the list.
- The version number follows the rule: major when the answer changed. The revision history has a
  row for this version, and the trace file matches the new text.

Add a line to the review block, for example: `amendment: impact list 5 sections, 5 changed, 0
off-list; v1.2 → v2.0 (shortlist changed)`.

## The review block
Report it with the draft, and put the same line in the HANDOFF `evidence:` field. For example:

`Review: facts 14/14 checked; must-have check pass (2 options x 12 must-haves); reader check: 3 terms defined, 2 sentences split; body 8 pages rendered (budget 8); integrity clean; layout: 5 pages inspected, clean.`

Also say how many decisions are still open: "Open decisions: 3 (1 changes the recommendation).
Assumptions: 2."

Releasing while a decision that changes the recommendation is still open needs the user's explicit
acceptance, recorded in PROJECT.md.

A pack or draft whose review failed is not used. Fix it, issue a new version, and review it again.

## Classification
The labels, from most open to most restrictive:
- `Public`
- `Client-shareable`
- `Internal` (the default for every draft)
- `Restricted`

The label goes in the header line and on page one.
- Narrowing a label is free.
- Widening one needs a DR first (`ordnung-ledger`): the new tier, the recipient, the basis, the date
  and who decided.
- Excerpts and figures inherit their parent's label.

**At release:**
- Check the label is present everywhere, including the export footers.
- Re-open every source the lint reports as past its age limit, or tell the user which facts are
  stale.
- Run the content scan for the tier:
  - for every tier: no credentials, keys or personal ID numbers;
  - for `Public`: also no client names, internal hostnames, contract amounts, NDA material or
    personal data.
- Log the distribution in PROJECT.md: `document + version | recipient | date | channel | label`.

A label never authorises sending. Sending or uploading happens only on the user's explicit yes
(kernel rule 7).

## Output format
- Never choose the format silently. Ask once per document set (Markdown source; docx or odt; PDF;
  other), and record the answer as a DR.
- Keep one source, Markdown by default, and one recorded export recipe per target. For example:
  `pandoc doc.md -o doc.docx --reference-doc templates/reference.docx --toc`
  Give the install command if a tool is missing.
- **Round-trip every export.** Extract the text with whatever extractor the host has — `pandoc
  out.docx -t plain`, or for PDF `pdftotext`, `pandoc`, or a Python library — then
  confirm that the headings, tables, figures and classification footer survived. Report the command
  and its result. The round-trip proves the content survived; check 5 proves it reads.
- Never fake an export, and never ship a file whose extension doesn't match its content.
