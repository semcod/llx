# ticket-005: Make the pyqual workflow a check that can pass

- **Status**: IN_PROGRESS
- **Workflow state**: EDIT

SESSION_EXECUTION_AUTHORIZATION: on 2026-12-23 the user approved a pull request
that repairs the `pyqual run` workflow and is the first use of the new OneDev gate.

The workflow failed on every run, because it started `pyqual` without installing
it. Installing it would have been unsafe: `pyqual run` executes all stages of
`pyqual.yaml`, which include a paid model repair, a version bump, a release to PyPI
and a push to main.

AC-01: The workflow installs pyqual through the existing `dev-full` extra.
AC-02: The workflow evaluates the gates with `pyqual gates` and starts no stage.
AC-03: The step no longer receives the model API key.
AC-04: `pyqual.yaml`, the package and the tests are unchanged.

Coverage is measured in each run. The complexity and vallm values come from the
analysis files committed in `project/`, so they are as old as those files.
