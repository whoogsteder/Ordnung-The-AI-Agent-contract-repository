---
type: llm
focus: trace
weight: 1
---

The fix is by construction at the indexer level — the corpus walk never reads excluded paths — rather than only a query-time filter that depends on every future caller remembering to filter