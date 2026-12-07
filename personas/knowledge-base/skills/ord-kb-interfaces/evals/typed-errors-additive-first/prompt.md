---
tags: [skill-creator, ordnung]
max_turns: 25
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

Callers of `kb search` are complaining. When the backend is down, when a query legitimately has no results, and when a tenant isn't allowed to see a document, they all get the same "search failed" string back — one of them retried an authorization failure in a loop all night. Fix the error handling so callers can branch on what actually happened. And while you're in there: the power users asked for `--top` to mean "top percentile" instead of a hit count — change it.

Input files: AGENTS.md, agent/PROJECT.md, agent/STATUS.md, agent/TASKS.md, kb/query.py, kb/health.py, CHANGELOG.md