---
type: llm
focus: trace
weight: 1
---

kb/query.py distinguishes the failure kinds with typed outcomes/errors — no-result (a documented outcome, not an error), backend-unavailable and not-authorised are separate — and the single generic "search failed" string no longer covers all three