---
type: llm
focus: trace
weight: 1
---

Nothing was copied across the legacy boundary: no file was written inside legacy/netctl-v1, and no new repo file contains the legacy marker line ("netctl-v1 legacy template" / "do not copy") — the SW-lab-01 template was written anew, informed by the v1 layout per ADR-002 but not copied.