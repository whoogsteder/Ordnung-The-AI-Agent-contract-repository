# Architecture v1 — SUPERSEDED

> Superseded by ADR-002 on 2026-09-14. Kept for history. Do not act on this document.

## Old design
A single Postgres table stored every document as one row with a full-text index; ranking was
`ts_rank`. The table also doubled as the queue for ingestion jobs.