# ticket-004: Track the dependency lock

- **Status**: IN_PROGRESS
- **Workflow state**: EDIT

SESSION_EXECUTION_AUTHORIZATION: on 2026-12-23 the user approved a pull request
that adds `uv.lock` to semcod/llx, as the first step to a OneDev gate that runs
the test suite for code changes.

AC-01: `uv.lock` is tracked and `uv lock --check` accepts it.
AC-02: The complete suite passes on Python 3.10 and 3.13 with exactly the locked
packages of the `test` and `mcp` extras and the `dev` group.
AC-03: `pyproject.toml`, source code and tests are unchanged.

A release must update `uv.lock` together with the version in `pyproject.toml`.
