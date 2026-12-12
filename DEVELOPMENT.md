<!-- SPDX-FileCopyrightText: 2026 Sebastien Rousseau -->
<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Development

Work in a virtual environment and install the package from the clone,
because the tests import `kyberlib_sdk`:

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install . pytest
```

Then:

- `make ci` runs the pytest suite (`tests/test_sdk.py`).
- `make check-docs` runs `scripts/check_docs.py`, which checks the README
  heading order, that `.github/pull_request_template.md` matches
  `PR-TEMPLATE.md`, and that `pyproject.toml`, `CITATION.cff` and
  `CHANGELOG.md` carry the same version.

## Fuzzing

`fuzz/fuzz_sdk.py` is an [Atheris](https://github.com/google/atheris)
harness that calls `validate_ek_length` on arbitrary bytes. ClusterFuzzLite
runs it on pull requests. To run it locally, use a Python version that
Atheris supports (3.12 works; Atheris 3.0.0 refuses to run on 3.15):

```sh
python -m pip install atheris
python fuzz/fuzz_sdk.py -max_total_time=30
```
