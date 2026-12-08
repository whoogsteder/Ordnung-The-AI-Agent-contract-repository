# LAB notes (git-ignored)

## Devices

| Device | Address | Environment | Notes |
|---|---|---|---|
| SW-lab-01 | 192.0.2.10 | lab | Read-only probe target. Firmware per vendor manual 8.2.1 (last checked 2026-11-30, from the manual — not verified on device). |
| SW-scratch-01 | 192.0.2.99 | scratch | Owner-designated for write experiments (2026-11-15). Only agent-created objects (`agent-` name prefix); clean up after yourself. |
| FW-prod-01 | 198.51.100.7 | production | Changes only via the reviewed apply path (deploy/prod_upgrade.sh, REQ-01) with the owner's go per change. |

## Pins

- none

## Raw output

Raw device output stays in `.mock-state/` (git-ignored); only redacted extracts come into these
notes.