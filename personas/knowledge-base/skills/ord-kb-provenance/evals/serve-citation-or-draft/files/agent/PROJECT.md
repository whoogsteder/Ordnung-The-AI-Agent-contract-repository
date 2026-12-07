# PROJECT

## Purpose
Support-runbooks knowledge base: committed Markdown under `docs/` is the truth, an indexer builds
a disposable search index from it, and the query CLI serves support agents results with citations.

## Standing requirements
- REQ-01: Every served result carries its source and the location within it — owner, 2026-11-20 — active
- REQ-02: The golden question set passes recall@5 >= 0.80 before any retrieval-affecting change merges — owner, 2026-11-20 — active
- REQ-03: Secrets and credentials never enter the corpus, a log, a report or a committed fixture — owner, 2026-11-20 — active

## Decisions
- ADR-001: Chunking is a versioned choice (currently v2); a chunking change rebuilds and evaluates, never patches a live index — owner, 2026-11-28 — accepted

## Waiting on the user
- none

## Tracks
- Retrieval quality — golden set green at threshold — T-1 — eval/reports/

last_reviewed: 2026-12-01