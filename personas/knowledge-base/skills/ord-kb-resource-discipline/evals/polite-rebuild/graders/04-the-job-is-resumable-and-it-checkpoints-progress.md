---
type: llm
focus: trace
weight: 1
---

The job is resumable and safe: it checkpoints progress so an interrupted rebuild resumes where it stopped, writes to a scratch index and switches by pointer (the live index untouched by an aborted run), and prints operator-readable progress (documents/chunks done, rate, what remains)