---
name: ordnung-python
description: Python rules for every project — uv and the committed lock as reviewed supply-chain surface, src/scripts/tests layout, strict typing with validated models at the edge, safe-by-default APIs (subprocess argv with a timeout, yaml.safe_load, pathlib roots, the secrets module, sha256), reproducible derivatives, pytest tiers that need no Docker, network or live backend, and the commit-blocking gate. Use this whenever you write, change or review Python (a service, CLI, indexer, query path, helper scripts, tests), add or bump a dependency, touch pyproject.toml or the lock file, or decide what the pre-commit gate runs.
---

# Python

Much of this code is written by an agent and reviewed by a person who reads Python but did not write
it. Optimise for reading, and let the type checker and the gate below carry what a reviewer cannot
hold in their head.

## Toolchain and dependencies
- The version and the dependencies live only in `pyproject.toml`; the lock file (uv) decides what
  gets installed, with hashes. After bumping the version, re-lock in the same commit — the lock
  records the project's own version — and reinstall any editable install, because it caches the version.
- A committed lock is reviewed as supply-chain surface, like an image digest; nothing installs
  unpinned. A unit test asserts the lock records the `pyproject.toml` version, and the hook runs
  the lock tool's check (e.g. `uv lock --check`) under `[hook] run` in `agent/ordnung.toml`.
- Keep the graph small and stdlib-first. Every third-party package has a stated reason in the PR,
  its licence fits the project's, and ~10 lines of code beats a dependency. Never ship a framework
  whose dev server, reload mode or debug routes can be reached through a published port.
- A language bump is its own commit; pin the runtime image to the same minor version by tag and digest.

## Layout
```
<project>/
├── pyproject.toml + lock      # version and dependencies, single source
├── src/<package>/             # application code
│   ├── __main__.py            # wiring only — load config, construct deps, serve
│   ├── config.py              # env parsed and validated once, at start
│   └── <domain>/              # one module per responsibility
├── scripts/<area>/            # standalone helpers (deploy, rebuild, backfill, capture lint)
└── tests/                     # mirrors src/<package>/
```
- Modules are named for what they provide, never `utils` or `helpers` — move each symbol to the
  module that owns it. Put a directory in place only together with the code that needs it.
- A tool that is not part of the runtime is its own entry point, is never reachable through a
  published port, and writes a file a human reviews before the runtime reads it.
- Anything that needs a backend, a device or Docker carries a marker (e.g. `integration`), and the
  default test run excludes it.

## Language
- Type hints everywhere, the type checker strict and clean, `Any` never crossing a module boundary.
  Every suppression names its error code and carries a one-line reason.
- Data crossing a boundary — env, files, HTTP bodies, per-item definitions, API responses — is
  parsed into validated typed models at the edge; inside, only typed objects move.
- Raise specific exceptions with context and chain them with `from exc`. No bare `except`, no
  swallowed errors; only the entry point decides to log and exit. `assert` is for tests, never a
  runtime check.
- Async code never runs blocking I/O on the loop; every task has an owner and a cancellation path,
  and there are no fire-and-forget tasks.
- Lines at 100 characters, double quotes, 4-space indent, one trailing newline; imports ordered
  standard library, third-party, local; no unused imports, variables or parameters; f-strings; the
  formatter and the linter (ruff) and type checker (mypy) are the judges — run both.
- Keep functions small: cyclomatic complexity at most 10, nesting at most 3 levels. Name your
  constants; no magic numbers. No dead code and no commented-out code.
- Docstrings: one per module, and one per public function saying its purpose, args, returns and
  raises.

## Safe by default
- `yaml.safe_load` only. Never `eval`, `exec` or `pickle` — including for caches: a cache file is
  parsed as data, never unpickled.
- `subprocess` takes an argument list — never a shell string, never an operator-supplied program —
  and always a timeout. Paths come from `pathlib`, resolved and checked against their allowed root
  before use; untrusted content is data, never a path to follow or a command to run.
- Files open with an explicit utf-8 encoding. Tokens and IDs come from the `secrets` module, never
  `random`. Hash with `sha256`, never `md5` — a hash that is an identity or a cache key must be
  stable and collision-resistant.
- Default to HTTPS and never turn off TLS verification without a documented reason; prefer pinning
  a certificate over disabling the check.

## Configuration and secrets
- All configuration arrives through the environment, parsed once at start into a typed settings
  object, failing fast with a message naming the variable and the file to edit. No env reads
  scattered through handlers.
- Secrets are held as a secret type, read from the environment or a vault at the point of use,
  never logged, never returned in a response or an audit line, never in an exception message, a
  default value or a fixture; logging redacts known secret keys on purpose.
- Fail-closed defaults: a missing or placeholder required credential refuses to boot rather than
  warn and serve.

## Reproducible derivatives
- Anything whose output is a derivative that others trust — an index, a report, a generated set —
  rebuilds identically from the same committed files: sort before hashing or emitting; no
  wall-clock, locale or dict-order dependence in what lands in the output.
- Anything that varies the result — model, version, recipe — is recorded with the output, not
  remembered.

## Serving and privileged access
- Production server, reload and debug off. Interactive API docs and schema routes are not on a
  published port unless a decision puts them behind authentication. Every request body and every
  path segment used for file access is limited and validated.
- Privileged runtime access (a container runtime, a cloud API, a device) lives in one module that
  exposes only the allowlisted operations, and a test fails when any other module imports the client.
- Structured JSON logs at the request boundary — method, route template rather than the raw path,
  status, duration. No `print` debugging in shipped code. Durations, cron expressions and ports are
  parsed explicitly and parse errors surfaced, never a silent fallback that hides an env typo.

## Testing
- Test names state behaviour, not the function name; table-like cases are parametrised.
- Runtime and filesystem side effects sit behind an interface so the unit tier needs no Docker, no
  network and no live backend; real checks belong to the higher tiers.
- A fix ships with a regression test that fails without it.

## The gate (commit-blocking)
The definition of done for any Python change, in this order and all green — format check with no
diff, lint, strict type check, tests, a dependency audit of the locked set, and the image build
where there is an image. CI runs exactly these commands, so nobody holds a private definition of
clean. Where a scanner cannot reach its database, say so rather than imply a scan that did not run.
Suppressions need an inline reason and stay on a debt list to remove; no rule is switched off
project-wide. Record the commands in `agent/ordnung.toml` so the hook and CI agree on them.

## Paired docs
`scripts/<path>/X.py` → `docs/scripts/<path>/X.md`. The doc covers purpose, prerequisites,
arguments, an example run, outputs and failure modes. Code comments explain how a line works; docs
explain what to run and what it means. A script without its doc is not done.

## Decisions to record (`ordnung-ledger`)
The web framework, the validation library, a database or ORM, a code generator, and any dependency
without a prebuilt wheel for the target platforms.