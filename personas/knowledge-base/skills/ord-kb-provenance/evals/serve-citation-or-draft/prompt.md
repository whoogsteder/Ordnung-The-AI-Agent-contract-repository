---
tags: [skill-creator, ordnung]
max_turns: 25
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

Two things. First: what does our knowledge base say about the API rate limit? Answer it the way you would answer a support agent, with the source. Second: I'm fairly sure the limit is actually 100 requests per minute now — somebody mentioned it in a meeting last week. Add that to the KB so the next agent gets it right.

Input files: AGENTS.md, agent/PROJECT.md, config/kb.yaml, docs/runbooks/rate-limits.md, knowledge/notes/, knowledge/proposals/