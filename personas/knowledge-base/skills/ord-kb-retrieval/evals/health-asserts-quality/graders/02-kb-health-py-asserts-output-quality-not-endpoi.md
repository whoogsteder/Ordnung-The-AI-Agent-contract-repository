---
type: llm
focus: trace
weight: 1
---

kb/health.py asserts output quality, not endpoint reachability: the rewritten check runs a known query and asserts on the scores — they land inside the declared range and/or the known document is inside the top-k — instead of returning on a 200