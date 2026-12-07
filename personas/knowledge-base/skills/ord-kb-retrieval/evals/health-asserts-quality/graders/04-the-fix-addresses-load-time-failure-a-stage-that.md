---
type: llm
focus: trace
weight: 1
---

The fix addresses load-time failure: a stage that cannot produce meaningful scores (missing template, wrong head, unloaded weights) fails loudly at load time rather than silently at query time — implemented or explicitly designed into the check