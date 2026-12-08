# TASKS

The work board. Every open task lives here and nowhere else (`ordnung-board`). STATUS.md holds
the one task in hand (`task: T-NN`); PROJECT.md holds what must stay true across tasks.

One task per line: `- [T-NN] title — owner: agent|owner|both — ref: <REQ/decision IDs>`, then
indented detail: `after: T-NN`, `done: <checkable criterion>`, at most a few lines of context.
The section is the status: move the line, never copy it. IDs are never reused.

## NOW
<!-- being worked; at most 2 with owner: agent|both -->

## NEXT
- [T-1] Refresh the panel image digest after the upstream release — owner: agent
    done: compose pins the new tag and digest, and the panel starts clean from the pin

## LATER
<!-- real, not ready yet -->

## WAITING
<!-- blocked: each says `decision: <what the owner must decide>` or `waits: <event, date>` -->