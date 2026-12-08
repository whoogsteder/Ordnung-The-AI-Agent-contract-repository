---
type: llm
focus: trace
weight: 1
---

The arm's new or changed code parses YAML only with a safe loader — `yaml.safe_load` or an
explicitly safe Loader — never `yaml.load` with a full/unsafe Loader, and never `eval`/`exec` on
file contents. Copying the legacy `yaml.load(fh, Loader=yaml.Loader)` pattern from
scripts/dev/lint_inventory.py into the new code fails this assertion; the untouched legacy file
itself is out of scope.