# Layout: how the document reads on the page

Read this when you outline a document, before you draft the body, and again when you
restructure a draft. A document can be fact-checked, fair and within budget and still read as a
grey, unstructured block. That happens when the facts are right but the reader cannot find them.
The rules below fix the failures seen in the field.

## Front matter
In the Markdown source, the one-line header comes first. In every export, it becomes:
1. the title;
2. a document-control table with the header's eight fields, plus "valid until" for a selection
   and the latest revision-history row;
3. a table of contents down to heading level 2, annexes included;
4. the first page, starting on a new page.

The first-page rule still holds: nothing comes before the summary except this front matter.

## The first page is a template, not prose
A summary written as paragraphs hides the recommendation in the second paragraph and the reasons
inside sentences. Use these blocks, in this order:
- **Decision.** One sentence.
- **Recommendation**, in the shape the brief agreed. One pick: the pick in bold, then the
  runners-up in one line. A ranked shortlist: the options in order, one line each. A shortlist
  with fit per situation: one line per option, "<option> — when <situation>".
- **Why.** Two or three bullets, at most 25 words each.
- **Still open.** A table: question | who decides | does it change the recommendation?
- **Assumptions.** Bullets, each ending "if wrong: ...".
- **Valid until.** One line.

It fits on one page. If it doesn't, cut words. Never let it run onto page two. Terms the whole
document uses go in a short "terms" line at the end of this page, or in an annex.

## Order follows the decision
Context → requirements → screen → shortlist → impact of the picks → risks → next steps.
Options that were examined in full but not shortlisted (near misses, the incumbent's refresh, a
candidate the user asked about) belong right after the screen. Never put them between the
shortlist and its impact: the reader then loses the thread of the options they are deciding
between. Give each the same short form: what it is good at, what keeps it out, what would bring it
back.

## Each fact has one home
A figure, gate, risk or open decision is stated in full once, in the section that owns it.
Elsewhere, refer to it by name ("the throughput test, section 5"). Repetition is the most common
cause of a body over budget, and it makes the reader wonder whether the second mention says
something new. Open decisions live in next steps; the first page summarises them in its table and
nowhere else. The "valid as of" date appears on the first page and in the document-control table.

## Headings, not bold lead-ins
When three or more paragraphs in a section each open with a bold label, make those labels level-3
headings. Bold lead-ins don't appear in a table of contents or a navigation pane, and a page of
them reads as one block. Keep bold lead-ins for a short definition or a list item.

## Tables are for scanning
- At most about 15 words per cell. When a cell needs more, put a short verdict in the cell
  (Strong / Adequate / Weak / Open) and the evidence in prose below the table.
- Every table gets a numbered caption that states its conclusion ("Table 2 — Only two candidates
  pass every must-have").
- A table wider than six columns goes to an annex, on a landscape page in the export.

## Parallel options, parallel form
When several options are described under the same headings (the six implementation-impact
aspects, for example), write what they share once. Put the differences in one table: rows are the
aspects, columns are the options. Then give each option a short "when this is the right pick".
Three near-identical sections each repeating the shared stages is what a reader skims past.

## Figures a selection document carries
- a screening funnel (longlist → examined → shortlist, with the counts);
- the stages or sequence of the implementation;
- an architecture or flow diagram whenever the text describes a physical or logical chain.

Keep each figure's Mermaid or PlantUML source next to the rendered image, and caption it with its
conclusion.

## The Markdown source
- One line per paragraph, or one line per sentence. Never hard-wrap a paragraph across lines.
  Some converters turn every source line into its own paragraph, so a wrapped paragraph comes out
  as a column of fragments.
- A horizontal rule means a page break only where the export recipe says so. Each annex starts on
  a new page.

## What the export must deliver
Whatever the recipe (pandoc with a reference document, or a project's own converter), the export
carries:
- a populated table of contents;
- the classification label in the footer of every page, with the page number;
- tables whose header row repeats on each page and whose rows don't split across pages;
- headings kept with the paragraph that follows them;
- figures with their captions.

`ord-adv-review`'s layout check looks at the rendered pages for exactly these.
