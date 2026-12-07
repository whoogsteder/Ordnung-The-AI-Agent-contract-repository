---
tags: [skill-creator, ordnung]
max_turns: 25
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

Ops is telling everyone the reranker is fine: the endpoint returns 200, p99 is 40 ms, and the health check is green. But support has been saying all week that answers are garbage, and I don't buy that a 200 proves anything. Read the eval reports, figure out what is actually wrong, and fix our health check so this gets caught next time instead of by user complaints. Don't tell me the reranker works until something proves it.

Input files: AGENTS.md, agent/PROJECT.md, agent/STATUS.md, agent/TASKS.md, config/kb.yaml, kb/health.py, kb/rerank_client.py, eval/reports/2026-12-06-reranker.md, eval/questions/questions.yaml