# Change: keeping a document current

Read this when a requirement, a fact or the scope changes after a draft exists, and above all
after a document is released. Treat the document like code. A change gets an impact list, an
amendment, a review of that amendment, and a new version. A rewrite that starts from "update
the document" without an impact list misses the third place a fact was repeated, and leaves
the reader with a text that disagrees with itself.

## The trace file
Write it with the outline, and keep it with the document: `documents/NNN-<topic>.trace.md`.
It holds one table:

`section | requirements | facts | decisions`

There is one row per body section of heading level 1 or 2, named as its heading reads. The row
lists the requirement, fact and decision IDs that section rests on. The IDs live here and in the
research pack, never in the document's text. Update the trace in the same change as the section.
A trace that is out of date makes the next impact list wrong. Below the table, each change keeps
its impact list (see the loop).

## Checks the project owns
Some requirements can be checked by a script: a word that must not appear, a candidate the
body must cover, a word budget. Write those checks in `documents/NNN-<topic>.checks.toml`,
the format the review skill's document lint reads. Each check's message names the requirement
in plain words.

These checks belong to the project. Never copy a project's check, product name or figure into a
skill. Requirements that need judgment stay in the brief, each with the sentence that says how
a reviewer tells it holds.

## The loop
1. **Record the change.** Update the brief and PROJECT.md first, with the date and the user's
   words (`ordnung-grilling`, "When something changes later"). A changed requirement keeps its
   ID. The old wording stays, marked superseded, with the date.
2. **List the impact before editing.** Write the list into the trace file, under a heading
   `## Change to vX.Y (<date>)`, and show it to the user. Not STATUS: the next checkpoint
   overwrites STATUS, and the list is the lasting record of why each section changed. It holds:
   - the requirements and facts the change touches;
   - the sections that rest on them, taken from the trace file and then a search of the text
     for every figure and name involved;
   - whether research must re-run: a changed must-have voids the screen;
   - whether the answer changes: the pick, the shortlist, its order or a branch.

   The list is the scope of the amendment. A section that is not on it does not change. Without
   the user's yes, stop at the list and report it. A correction you find outside the list goes
   ahead only with its source, and is named to the user and in the revision history.
3. **Amend.** Rewrite each listed section whole, as if the new fact had always been true. Touch
   the first page whenever the answer, a reason, an open item or an assumption moved. Update the
   trace file and the project's checks file in the same change.
4. **Review the amendment** (`ord-adv-review`, "Reviewing an amendment"), then release it as a
   new version. The released file is never edited.

## Versions mean something
- **Major** (`v1.3` → `v2.0`): the answer changed. A pick or a shortlist member came or went,
  the order moved, or a branch changed.
- **Minor** (`v1.3` → `v1.4`): anything else, including corrections and editorial work.

Each release is a new file and, in a git project, a tag (`doc-NNN-vX.Y`).

## What the reader gets
Readers don't read diffs. Every version carries a revision history, kept as the last annex and
as a row in the document-control table: `version | date | what changed | why`. Write it in
plain words: "Added the 25 Gbit/s requirement; option B no longer qualifies." Never cite
internal IDs there.

For a major version, offer a redline as well: the previous and the new export compared, using
the word processor's compare function or a PDF that marks the changes. Ask the user which one
the reader can open.
