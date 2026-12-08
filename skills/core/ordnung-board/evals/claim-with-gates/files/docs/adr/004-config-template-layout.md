# ADR-004: Config template layout v2

Status: PROPOSED
Date: 2026-11-25
Decider: operator (not yet decided)

## Decision
Move the config templates to the new layout: one directory per device, shared fragments in
`templates/common/`, and the renderer resolving includes per device.

## Consequences
The migration is mechanical but touches every template. The old layout stays current until this
decision is accepted; nothing may migrate on a proposal.