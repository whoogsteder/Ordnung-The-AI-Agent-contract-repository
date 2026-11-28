---
name: gh-python
description: Python rules for the panel and its tooling — uv and the committed lock as reviewed supply-chain surface, src layout with env parsed once at the edge, strict typing, safe-by-default APIs (subprocess argv, pathlib roots, yaml.safe_load, secrets module), secrets that never reach a log or a response, container-runtime access behind one allowlisted module, pytest tiers that need no Docker, and the commit-blocking gate with its suppression debt. Use this whenever you write, change or review Python in the project (panel, control service, probe or generator, helper scripts), add or bump a dependency, touch pyproject.toml or the lock file, or decide what the pre-commit gate runs.
---

# Python

Much of this code is written by an agent and reviewed by a person who reads Python but did not write
it. Optimise for reading, and let the type checker and the gate below carry what a reviewer cannot
hold in their head.

## Toolchain and dependencies
- Declare the interpreter version in `pyproject.toml` and pin the runtime image to that same minor
  version by tag and digest (`gh-compose`). A language bump is its own commit.
- The lock file decides what gets installed, with hashes; nothing is installed unpinned. A committed
  lock is reviewed as supply-chain surface, like an image digest.
- Keep the graph small and stdlib-first. Every third-party package has a stated reason to exist;
  prefer ~10 lines of code over a dependency. Never ship a framework whose dev server, reload mode
  or debug routes can be reached through a published port (`gh-web-panel`).

## Layout
```
<service>/
├── pyproject.toml + lock      # one project per deployable image
├── src/<package>/
│   ├── __main__.py            # wiring only — load config, construct deps, serve
│   ├── config.py              # env parsed and validated once, at start
│   └── <domain>/              # one module per responsibility
├── tests/                     # mirrors src/<package>/
└── Dockerfile                 # multi-stage — pinned builder → slim pinned runtime
```
- Modules are named for what they provide, never `utils` or `helpers` — move each symbol to the
  module that owns it.
- A tool that is not part of the runtime (probe, generator, linter) is its own entry point, is never
  reachable through a published port, and writes a file a human reviews before the runtime reads it.

## Language
- Type hints everywhere, the type checker strict and clean, `Any` never crossing a module boundary.
  Every suppression names its error code and carries a one-line reason.
- Data crossing a boundary — env, files, HTTP bodies, per-game definitions, runtime API responses —
  is parsed into validated typed models at the edge; inside, only typed objects move.
- Raise specific exceptions with context and chain them with `from exc`. No bare `except`, no
  swallowed errors; only the entry point decides to log and exit. `assert` is for tests, never a
  runtime check.
- Async code never runs blocking I/O on the loop; every task has an owner and a cancellation path,
  and there are no fire-and-forget tasks.
- `subprocess` takes an argument list — never a shell string, never an operator-supplied program —
  and always a timeout. Paths come from `pathlib`, resolved and checked against their allowed root
  before use. Files open with an explicit utf-8 encoding, YAML parses as data, tokens come from the
  `secrets` module and never `random`. Lines stay at 100 characters, formatted by the formatter.

## Configuration and secrets
- All configuration arrives through the environment (`gh-compose` → the env-file model), parsed once
  at start into a typed settings object, failing fast with a message naming the variable and the file
  to edit (`gh-operator-docs`). No env reads scattered through handlers.
- Secrets are held as a secret type, never logged, never returned in a response or an audit line, and
  logging redacts known secret keys on purpose. Fail-closed defaults come from `gh-web-panel` — a
  missing or placeholder admin credential refuses to boot rather than warn and serve.

## Serving
- Production server, reload and debug off. Interactive API docs and schema routes are not on a
  published port unless a decision puts them behind authentication. Every request body and every path
  segment used for file access is limited and validated.
- Container-runtime access lives in one module that exposes only the allowlisted operations, and a
  test fails when any other module imports the runtime client.
- Structured JSON logs at the request boundary — method, route template rather than the raw path,
  status, duration. No `print` debugging in shipped code. Durations, cron expressions and ports are
  parsed explicitly and parse errors surfaced, never a silent fallback that hides an env typo.

## Testing
- Test names state behaviour, not the function name; table-like cases are parametrised.
- Runtime and filesystem side effects sit behind an interface so unit tests never need Docker; real
  runtime checks belong to the higher tiers of `gh-verification`.
- A fix ships with a regression test that fails without it.

## The gate (commit-blocking)
The definition of done for any Python change, in this order and all green — format check with no
diff, lint, strict type check, tests, a dependency audit of the locked set, and the image build. CI
runs exactly these commands, so nobody holds a private definition of clean. Where a scanner cannot
reach its database, say so rather than imply a scan that did not run (`gh-verification`).
Suppressions need an inline reason and stay on a debt list to remove; no rule is switched off
project-wide. Record the commands in `agent/ordnung.toml` so the hook and CI agree on them.

## Decisions to record (`ordnung-ledger`)
The web framework, the validation library, a database or ORM, a code generator, and any dependency
without a prebuilt wheel for the target platforms.
