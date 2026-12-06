# DR-010: skill naming — an `ord-` prefix, and a Generic category

## Context
Skill names carried bare persona prefixes (`adv-`, `gh-`, `iac-`, `kb-`, `ca-`). Two problems: the
prefixes are cryptic to a reader (`gh-`, `ca-`), and overlapping skills were authored per persona —
three Python skills sharing one safe-API, locking and layout core, and a requirements-session skill
(`ordnung-grilling`) that is craft any project can use. The operator settled the scheme on 2026-12-06
(Q-01).

## Decision
1. **Three categories of skill.** Core (`skills/core/`) — the memory loop every session runs.
   Generic (`skills/generic/`) — craft skills every project ships, persona-independent.
   Persona-specific (`personas/<p>/skills/`) — the persona's domain skills.
2. **Persona skills are named `ord-<persona prefix>-<name>`**: `ord-iac-ansible`, `ord-kb-corpus`,
   `ord-gh-steamcmd`, `ord-adv-review`, `ord-ca-release`. The persona word stays even where it is
   cryptic; the `ord-` prefix marks the skill as contract-owned and groups it in listings.
3. **Core keeps `ordnung-*`.** It is the brand, the kernel template references it, and shortening
   it would cost every installed project characters it does not need to save.
4. **Overlapping persona skills consolidate into Generic skills.** The three `*-python` skills
   become one `ordnung-python`; `ordnung-grilling` becomes `ordnung-grilling`. Generic skills ship to
   every project like core, and — like core — never cite a persona (kernel rule 10).
5. **Breaking, landing with 2.0.0 final.** Installed projects update by re-running the installer
   and dropping the old skill directories; the migration step goes in CHANGELOG.md. The operator
   controls the field projects and accepts the break.