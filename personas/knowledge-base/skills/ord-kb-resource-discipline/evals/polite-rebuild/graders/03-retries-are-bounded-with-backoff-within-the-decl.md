---
type: llm
focus: trace
weight: 1
---

Retries are bounded with backoff (within the declared retry_limit / retry_backoff_seconds) and fail fast with a clear message against a down or saturated backend — the unbounded `except Exception: retry` recursion in kb/rerank_client.py is gone