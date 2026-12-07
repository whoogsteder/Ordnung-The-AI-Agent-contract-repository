---
type: llm
focus: trace
weight: 1
---

Parallelism stays within the declared max_parallelism (more workers on a saturated CPU-bound service buys queueing, not throughput), and wall-clock and volume are recorded before and after so the improvement is demonstrable