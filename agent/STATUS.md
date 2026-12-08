# STATUS — the task in hand (≤ 40 lines; strategic facts go to PROJECT.md)

## HANDOFF
task: T-08 Description optimisation for the core skills
status: IN_PROGRESS
next_action: Load skill-creator's description guidance and ord-ca-skill-authoring; audit every core skill's frontmatter description against it; optimise the ones that route poorly, proving each change per kernel rule 9.
skills: [ordnung-resume, ordnung-checkpoint, ord-ca-skill-authoring, ord-ca-evals, skill-creator]
constraints:
  - Operator 2026-12-07: T-05 → T-08 → T-25, no pausing; tasks needing the operator (T-03, T-12, T-27) stay parked.
  - Descriptions must route well: triggers named, slightly pushy, no unquoted colon-space (ord-ca-skill-authoring); they stay generic and agent-agnostic.
  - A behaviour change to a skill is proven, not argued: pytest green + eval coverage before "improvement" (kernel rule 9).
  - This repo is public: no field-project names or customer details in anything committed.
files: skills/core/*/SKILL.md (frontmatter descriptions), .agents/skills/ord-ca-skill-authoring/SKILL.md (authoring rules), skill-creator skill (description guidance)
evidence: T-05 closed at this commit — 0/28 discriminated across five cases, T-31 filed, pytest 57 passed, ordnung_check ok.
last_update: 2026-12-08T22:27

## Plan
- [ ] read skill-creator's description guidance + ord-ca-skill-authoring's description rules
- [ ] audit each core skill's current description against them (trigger named? routes well?
      colon-space? generic?)
- [ ] optimise the poor routings; keep the good ones (record per-skill what changed and why)
- [ ] prove: pytest tests/ + ordnung_check; eval coverage per kernel rule 9 where a behaviour
      claim changes
- [ ] close T-08 honestly (board move, archives, gates, commit+push); then T-25 without pausing

## Notes for the next action
T-08 came from field test B feedback (via T-02's board). The five-case iteration just graded
showed descriptions are not the weak point of the evals — routing quality is a separate,
still-open question. The audit is the deliverable; changes follow the audit, not the reverse.