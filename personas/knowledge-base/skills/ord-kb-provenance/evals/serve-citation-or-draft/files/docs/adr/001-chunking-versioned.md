# ADR-001: Chunking is a versioned choice

Date: 2026-11-28
Status: accepted

## Decision
Chunk boundaries are a documented, versioned choice (currently v2, 400-token chunks).
Changing them changes the index identity: a chunking change rebuilds the index and
runs the golden question set — it never patches a live index piecemeal.

## Consequence
Every eval report names the recipe it ran against (index identity, embedding model and
version, chunking version), so two reports are comparable — or visibly are not.