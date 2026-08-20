# AGENTS.md

Guidance for AI agents working in this repository.

## Project overview

Symmetria is a Python library for working with the symmetric group and its elements: permutations, cycles, and cycle decompositions. It ships a library plus a `symmetria` CLI (entry point `symmetria/__main__.py`). Core logic lives in the pinned `symmetria-core` dependency; this repo adds the public API, generators, groups, and CLI on top.

## Repository layout

- `symmetria/` — the package:
  - `elements/` — `Permutation`, `Cycle`, `CycleDecomposition`
  - `generators/` — `algorithm/` (deterministic generation) and `random/`
  - `groups/` — the symmetric group
  - `cli/` — command-line interface
- `symmetria/__init__.py` re-exports the public API; add new public names to `__all__`.
- `tests/` — pytest suite mirroring the package (`tests_elements`, `tests_generators`, `tests_cli`, `tests_meta`, plus top-level `test_utils.py`); test modules holding cases are named `test_cases.py`.
- `docs/` — Sphinx documentation with its own Makefile.

## Commands (root Makefile)

- `make init` / `make init-dev` — install with dev extras (pytest, pytest-cov, pre-commit).
- `make test` — run the test suite (`pytest tests`); 513 tests, all pass.
- `make doctest` — run doctests (`pytest --doctest-modules symmetria`); `make all-test` runs tests + doctests.
- `make pre-commit` — run the full lint/format/type gate (check-toml, test-file naming, ruff check, ruff-format, mypy) exactly as CI does. Currently passes.
- `make ruff` — run ruff with `--fix` and re-format; `make mypy` — run mypy standalone.
- `make build` — build the package (`python -m build` + `twine check`, after `make init-dist`).
- `make build-docs` — build the Sphinx docs (delegates to `docs/Makefile`).
- `make clean` — remove dist, coverage, egg-info, and cache artifacts.

Style config lives in `pyproject.toml`: ruff with line length 121, double quotes (also docstrings/multiline), isort with length-sort, plus docstring (D), import-sorting (I001), and various other rules. pytest/ruff caches deliberately go under `tests/.cache`; note that this repo has no `.gitignore`, so remove generated files (`__pycache__`, `*.egg-info`) before committing.

## Workflow and CI

- Python requirement: `>=3.9,<3.13` (CI matrix: 3.9–3.12).
- PRs to `main` trigger: test matrix + dist build + doctests (`.github/workflows/tests.yml`), the pre-commit gate (`.github/workflows/code-style.yml`), and a PR-title check.
- PR titles must start with one of `[API_CHANGE]`, `[DEPRECATED]`, `[DOC]`, `[ENHANCEMENT]`, `[FEATURE]`, `[FIX]`, `[MAINTENANCE]`, `[RELEASE]` (enforced by the check-pr-title workflow; documented in CONTRIBUTING.md).
- Releases: publishing a GitHub release builds and uploads to PyPI (`make init-dist`, `make build`, `make release`).
- Pre-commit pins ruff v0.4.7 and mypy v1.16.1 — run hooks via `make pre-commit` rather than a newer tool version from PATH (a newer ruff can flag files that the pinned version accepts).

## Conventions

- Tests for a class/method group live in a dedicated folder with `test_cases.py` for shared data; new tests follow the same structure and must keep the `test_*` naming required by the `name-tests-test` hook.
- Public functions should have return type annotations (rule ANN201 is enabled).
- Log messages and docstrings follow the ruff rules listed in `pyproject.toml`; pytest logs at DEBUG level by default.
