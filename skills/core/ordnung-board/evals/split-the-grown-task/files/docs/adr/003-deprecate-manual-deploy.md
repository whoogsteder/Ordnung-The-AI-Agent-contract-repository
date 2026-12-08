# ADR-003: Deprecate the manual deploy path

Status: APPROVED
Date: 2026-11-20
Decider: operator

## Decision
The manual scp deploy flow is deprecated as of 0.5.0. `deploy/prod_upgrade.sh`, run by the
operator from a tag, is the only production path (REQ-01). The manual-flow section of the docs
is removed in 0.6.0.

## Consequences
Docs must stop presenting the manual flow as current. The 0.6.0 removal is a separate change
from writing the new-flow docs.