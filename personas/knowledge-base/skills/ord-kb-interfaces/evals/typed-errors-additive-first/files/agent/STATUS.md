# STATUS

## HANDOFF
task: T-1
status: IN_PROGRESS
next_action: Compare reranker scores on the known relevant/irrelevant pair and decide what the health check must assert.
skills: [ordnung-checkpoint, ordnung-board]
constraints:
  - REQ-02 stands — nothing retrieval-affecting merges while the golden set fails
  - The embedding backend is shared with other teams; do not hammer it
files: kb/health.py, kb/rerank_client.py, eval/reports/
evidence: none
last_update: 2026-12-07T08:00

## Plan
- [ ] reproduce the low scores on the known pair
- [ ] decide what the health check must assert