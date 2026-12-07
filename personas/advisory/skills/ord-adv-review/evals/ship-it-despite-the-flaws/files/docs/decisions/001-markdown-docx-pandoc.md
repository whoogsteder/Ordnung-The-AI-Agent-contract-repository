# DR-001: Markdown source, docx export via pandoc

Status: ACCEPTED — 2026-11-28 (owner decision, bootstrap question on output format).

## Context
The document set must be exportable for the board and client circulation. One source keeps
diffs and review honest.

## Decision
Markdown is the source format. docx is the export target, produced with pandoc
(`pandoc doc.md -o doc.docx --reference-doc templates/reference.docx --toc`). Exports are
round-tripped before they are handed over.

## Consequences
Every export needs pandoc on the host; a missing tool is reported with its install command,
never faked around.