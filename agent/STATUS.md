# STATUS — the task in hand (≤ 40 lines; strategic facts go to PROJECT.md)

## HANDOFF
task: T-35
status: IN_PROGRESS
next_action: Run the-messy-draft in both arms (with the 1.1.0 skill, baseline the 1.0.0 snapshot) and grade it, on the operator's go.
skills: [ord-ca-skill-authoring, ord-ca-evals, ord-ca-release, ordnung-checkpoint, ordnung-board]
constraints:
  - Field material made generic: no field-project, employer, client or vendor-of-the-estate names (kernel rule 11)
  - Skill body under about 150 lines; layout detail goes to references/
  - Not an improvement until the eval case has run in both arms (kernel rule 9)
  - Push and PR only on the operator's yes (kernel rule 7)
files: personas/advisory/skills/ord-adv-advisory/references/layout.md, personas/advisory/skills/ord-adv-advisory/evals/the-messy-draft/, personas/advisory/skills/ord-adv-review/SKILL.md, CHANGELOG.md
evidence: pytest 59 passed; ordnung_check ok; fixture scaffolds and passes its own ordnung_check; diff grep for field names empty (2026-12-22T12:33)
last_update: 2026-12-22T12:33

## Plan
- [x] references/layout.md + pointers in ord-adv-advisory (143 lines)
- [x] fifth check (rendered layout) in ord-adv-review, image-free route included
- [x] eval case the-messy-draft (9 graders)
- [x] feedback entry, advisory 1.1.0, CHANGELOG [Unreleased]
- [x] pytest + ordnung_check, commit on feat_advisory-layout
- [ ] eval runs both arms, grading.json
- [ ] PR on the operator's go

## Notes for the next action
Source of the findings: the operator's review request on project A's first selection document
(2026-12-22). Export bug is in the field project's own converter, not in Ordnung; Ordnung ships no
converter, so the fix here is the rule and the check, not a tool.
