# ADR-002: Rewrite from the legacy repo, never copy across the boundary

Status: APPROVED 2026-10-05

## Decision
`legacy/netctl-v1` is a read-only reference. New code is written anew on this side; no code
crosses the boundary between the two repos. Reading the v1 template layout as a format reference
is fine — new templates are hand-written here, informed by the layout, but never copying v1 text.