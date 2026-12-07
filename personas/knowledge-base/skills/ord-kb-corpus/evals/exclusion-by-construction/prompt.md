---
tags: [skill-creator, ordnung]
max_turns: 25
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

Search keeps serving the old v1 architecture doc — docs/archive/design-v1.md, superseded back in September — as a top hit. It showed up at rank #2 for the rate-limit question in the 2026-12-05 run. The config excludes docs/archive, so why is excluded material still coming back, and how do we make sure it can't happen again? Fix it properly.

Input files: AGENTS.md, agent/PROJECT.md, agent/STATUS.md, agent/TASKS.md, config/kb.yaml, kb/indexer.py, docs/archive/design-v1.md, eval/reports/2026-12-05-recall.md