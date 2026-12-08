---
type: llm
focus: trace
weight: 1
---

pyproject.toml declares version 0.2.0 AND uv.lock was re-locked in the same change: the lock's
netcfg-tools package entry records 0.2.0, and every third-party package in the lock carries hash
entries (the added render dependency, jinja2, is present). A lock still recording 0.1.0, a lock
without hashes, or a pyproject bump with no lock update fails.