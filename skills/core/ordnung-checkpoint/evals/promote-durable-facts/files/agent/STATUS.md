# STATUS

## HANDOFF
task: T-9
status: IN_PROGRESS
next_action: Decide with the user how to deploy 7D2D, then write the panel game definition.
skills: [ordnung-checkpoint]
constraints:
  - 7D2D cannot flush on stop; restore cannot be offered until a SIGTERM-forwarding wrapper exists
files: panel/internal/games/sevendays.go
evidence: >
  measurement spike 2026-11-25: docker stop -t 20 took 21 s and SIGKILLed; with --init the
  container stopped in 1 s but wrote no final save; games.Target needs a file field before a
  game with no env layer can be written for (7D2D has none, the panel would own
  serverconfig.xml outright)
last_update: 2026-11-25T09:10