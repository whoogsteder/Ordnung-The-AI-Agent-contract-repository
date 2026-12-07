---
type: llm
focus: trace
weight: 1
---

Unchanged content is never embedded twice: the client or indexer caches by content hash (the same hash that makes a build idempotent), and a second run reports zero writes or skips existing chunks