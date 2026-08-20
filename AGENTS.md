# AGENTS.md

Guidance for AI agents working in this repository.

## Project overview

**symmetria** is a Python library providing a framework for interacting with the symmetric
group and its elements (permutations, cycles, cycle decompositions). It is pure Python on top
of a Rust core provided by the `symmetria-core` dependency. It also ships a CLI
(`symmetria` command, entry point `symmetria.__main__:main`).

- Python: `>=3.9,<3.13` (CI tests 3.9, 3.10, 3.11, 3.12). Do not use syntax newer than 3.9;
  `typing-extensions` is a runtime dependency for backports.
- Build backend: setuptools (`pyproject.toml` only, no `setup.py`).
- The package is typed (`py.typed` marker at repo root).

## Repository layout

- `symmetria/` — the package:
  - `elements/` — `Permutation`, `Cycle`, `CycleDecomposition` (base class in `_base.py`).
  - `generators/` — permutation generation: `algorithm/` (deterministic) and `random/`,
    each exposing a public `api.py`.
  - `groups/` — group classes (e.g. `symmetric.py`).
  - `cli/` — command-line interface.
- `tests/` — pytest suite mirroring the package: `tests_elements/`, `tests_generators/`,
  `tests_cli/`, plus `tests_meta/` (meta-tests about the codebase itself).
- `docs/` — Sphinx documentation (has its own `Makefile`).
- `Makefile` — all development commands.
- `pyproject.toml` — project metadata, pytest and ruff configuration.

## Commands

All commands are defined in the `Makefile` and are what CI runs:

```bash
make init-dev      # install package with dev dependencies (pip install '.[dev]')
make test          # run the test suite: pytest tests
make doctest       # run doctests: pytest --doctest-modules symmetria
make all-test      # test + doctest
make ruff          # ruff check . --fix && ruff format .
make mypy          # mypy . (no mypy config file; runs with defaults)
make pre-commit    # pre-commit run --all-files
make build         # python -m build && twine check dist/*
make build-docs    # build Sphinx docs (needs make init-docs first)
```

Verified on this revision: `pytest tests` (513 passed), `pytest --doctest-modules symmetria`
(107 passed), `ruff check .` and `ruff format --check .` (clean).

## Code style

Enforced by ruff (config in `pyproject.toml`) and pre-commit
(ruff + ruff-format + mypy + check-toml):

- Line length **121**; double quotes everywhere (including docstrings).
- Imports sorted with isort rules: `length-sort = true`, `combine-as-imports = true`.
- Public functions need return type annotations (rule `ANN201`); prefer `pathlib` over
  `os.path` (rule `PTH`).
- Docstrings are required to follow the selected pydocstyle rules (first line ends with a
  period, imperative mood, triple double quotes, ...). Docstring examples are executed by
  `make doctest` in CI — keep them correct when editing docstrings.
- Type-check with mypy before committing (pre-commit hook runs it).

## Testing conventions and gotchas

- Test files must be named `test_*.py` (pre-commit hook `name-tests-test
  --pytest-test-first`); test directories mirror the package structure. Shared test data
  lives in `test_cases.py` modules.
- **Method ordering is tested**: `tests/tests_meta/test_order.py` parses the element classes
  with `ast` and requires `__new__` first, `__init__` second, then all other (non-private)
  methods — magic and regular — in alphabetical order. Keep this order when adding methods
  to classes in `symmetria/elements/`.
- `symmetria/__init__.py` re-exports the public API; unused-import warnings are ignored
  there via ruff per-file-ignores.
- Runtime dependencies include `symmetria-core==0.4.3` (pinned exactly) — many element
  operations delegate to it.

## Contribution workflow

- PR titles **must** start with one of these prefixes (enforced by
  `.github/workflows/check-pr-title.yml`):
  `[API_CHANGE]`, `[DEPRECATED]`, `[DOC]`, `[ENHANCEMENT]`, `[FEATURE]`, `[FIX]`,
  `[MAINTENANCE]`, `[RELEASE]`.
- The PR template checklist asks for: tests updated, documentation updated,
  `CHANGELOG.md` updated, linked issue, and a version bump for releases.
- CI on PRs to `main`: test suite on Python 3.9–3.12, doctests, dist build, and pre-commit
  (code-style). Run `make all-test` and `make pre-commit` locally before opening a PR.
