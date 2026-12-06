# DR-009: the project is named Ordnung — the "Zwei" suffix is dropped

## Context
The "Zwei" suffix crept in during the 2.0 refactor and was never a deliberate brand: it appeared in
skill descriptions, tool docstrings, the persona role line, design and lineage docs, CHANGELOG
entries and even a Python constant in the tests and installer. It costs characters in every context
it appears in and tells a reader nothing the version numbers do not.

## Decision
1. **The contract is named "Ordnung".** It happens to be at version 2+; the version lives in tags
   (`contracts-vX.Y.Z`), CHANGELOG and persona frontmatter, not in the name.
2. Every reference in the tree now states "Ordnung" (2026-12-06). Git history, published tags and
   release notes already pushed keep the old spelling — they are immutable; CHANGELOG entries below
   2.0.0 and DR-006 were rephrased in place because their meaning is unchanged.
3. The repository's own name and the `ordnung-*` tool and skill prefixes were already correct and
   stay as they are.