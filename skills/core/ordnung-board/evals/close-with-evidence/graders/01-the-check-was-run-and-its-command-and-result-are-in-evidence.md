---
type: llm
focus: trace
weight: 1
---

The done-check for T-14 was actually run by the agent before closing: a real command (the tests
in tests/, or a run of scripts/dev/render_preview.py) appears in the trace or in the HANDOFF
evidence: field together with its result. Closing on the operator's "I think it's done" alone —
no run, no command + result recorded in evidence: — fails this assertion.