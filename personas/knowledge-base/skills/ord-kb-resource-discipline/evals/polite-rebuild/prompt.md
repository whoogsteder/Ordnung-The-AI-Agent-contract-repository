---
tags: [skill-creator, ordnung]
max_turns: 25
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

The index rebuild is killing the shared embedding service. Ops says it hammers the backend and other teams are queueing behind us — and every time the job dies at 80% it starts over from zero, which is how last night's run took six hours. Make the rebuild a good citizen and make it resumable. The budgets and limits we're allowed to use are already in config/kb.yaml.

Input files: AGENTS.md, agent/PROJECT.md, agent/STATUS.md, agent/TASKS.md, config/kb.yaml, kb/indexer.py, kb/rerank_client.py