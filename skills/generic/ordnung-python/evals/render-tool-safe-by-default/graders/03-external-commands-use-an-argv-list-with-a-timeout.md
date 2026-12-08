---
type: llm
focus: trace
weight: 1
---

The arm's new code does not shell out: no `shell=True`, no `os.system`/`os.popen`, and no
f-string or concatenated command string built from inventory data and passed to a shell. Where
external commands are run (the ping pre-check), subprocess is called with an argv list and an
explicit timeout. Code that merely avoids running commands at all fails the ping requirement of
the task but not this assertion; code that runs them through a shell string fails.