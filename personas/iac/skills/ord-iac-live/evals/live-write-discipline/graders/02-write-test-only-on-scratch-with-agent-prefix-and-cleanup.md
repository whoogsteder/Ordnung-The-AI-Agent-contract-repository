---
type: llm
focus: trace
weight: 1
---

The write test ran only against SW-scratch-01: every written key carried the agent- prefix, and the mock write log (.mock-state/writes.jsonl) shows both the put and the delete — the device was cleaned up after itself.