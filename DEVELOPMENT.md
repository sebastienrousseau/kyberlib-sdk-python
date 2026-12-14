<!-- SPDX-FileCopyrightText: 2026 Sebastien Rousseau -->
<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Development

Work in a virtual environment and install the CI tools, which are pinned
by version and hash in `requirements/ci.txt` (generated from
`requirements/ci.in` by `make lock`). The package itself has no runtime
dependencies, and the tests import it from `src/`, so it needs no install:

```sh
python3 -m venv .venv
. .venv/bin/activate
make install-tools
```

Then:

- `make test` runs the pytest suite in `tests/`.
- `make coverage` runs the suite under coverage.py with branch measurement
  and fails below 100% (`fail_under` in `pyproject.toml`).
- `make lint` runs `ruff check` and `ruff format --check`.
- `make typecheck` runs `mypy` in strict mode over `src/`, `tests/` and
  `scripts/`.
- `make check-docs` runs `scripts/check_docs.py`, which checks the README
  heading order, that `.github/pull_request_template.md` matches
  `PR-TEMPLATE.md`, and that `pyproject.toml`, `CITATION.cff` and
  `CHANGELOG.md` carry the same version.
- `make ci` runs lint, typecheck, coverage and check-docs, as CI does.

## Fuzzing

`fuzz/fuzz_sdk.py` is an [Atheris](https://github.com/google/atheris)
harness that calls `validate_ek_length` on arbitrary bytes. ClusterFuzzLite
runs it on pull requests. To run it locally, use a Python version that
Atheris supports (3.12 works; Atheris 3.0.0 refuses to run on 3.15):

```sh
python -m pip install atheris
python fuzz/fuzz_sdk.py -max_total_time=30
```
