<!-- SPDX-FileCopyrightText: 2026 Sebastien Rousseau -->
<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Changelog

## [Unreleased]

### Fixed

- `KEYS.asc` lists the two ECDSA signing keys registered on GitHub.
  It lacked the one that signs `v0.0.26` and `v0.0.27`, so
  `git verify-tag` against it failed for both tags.

## [0.0.27] - 2026-12-17

### Fixed

- Release notes list every pull request merged since the previous tag
  (title, author and link, from the GitHub API) instead of one
  "Lockstep release" line, and the checksums include `SHA256SUMS`
  itself, as the release standard requires. `make check-docs` and CI
  run `scripts/test_release_notes.py`. The 0.0.25 and 0.0.26 release
  notes were corrected by hand.

### Changed

- Version 0.0.27, in lockstep with the kyberlib family.

## [0.0.26] - 2026-12-17

### Added

- **CI runs the tests**: a `Test (Python X)` job for Python 3.10 to 3.15 runs the
  pytest suite under coverage.py with statement and branch coverage gated
  at 100%, and a `Lint (ruff, mypy --strict)` job fails on any ruff
  finding, unformatted file or mypy error. CI tools are pinned by version
  and hash in `requirements/ci.txt`; the package still has no runtime
  dependencies.
- **DCO**: the `DCO` file and a `DCO sign-off` CI job that checks every
  commit a pull request adds.
- **Tests**: edge cases for `validate_ek_length` (boundary lengths, rejected
  types, subclasses, no mutation) and a test that runs the README Quick
  Start.
- **Docs**: `docs/ASSURANCE-CASE.md` (threat model, input validation,
  weaknesses countered) and `docs/ROADMAP.md`; `GOVERNANCE.md` gains roles,
  access continuity and the bus factor; `CONTRIBUTING.md` gains the test
  policy, code review standards and DCO sign-off; `SECURITY.md` says how
  reporters are credited.
- **Makefile**: `test`, `coverage`, `lint`, `format`, `typecheck`,
  `install-tools` and `lock` targets; `make ci` runs them as CI does.
- **Release verification**: `docs/VERIFYING.md` shows how to check a
  release's `SHA256SUMS`, its SSH-signed tag against `KEYS.asc`, and that
  the source archive is `git archive` of the tagged commit.

### Changed

- **Version 0.0.26**: `pyproject.toml`, `CITATION.cff` and the release
  workflow's dry-run version move from 0.0.25 to 0.0.26, in step with
  kyberlib 0.0.26.
- `validate_ek_length` is annotated as taking `object`, since it accepts
  any value and returns `False` for non-bytes. Behaviour is unchanged.
- Source, test, fuzz and script files carry SPDX copyright and licence
  headers.

## [0.0.25] - 2026-12-12

### Changed

- **Version 0.0.25**: `pyproject.toml`, `CITATION.cff` and the release
  workflow's dry-run version move from 0.0.18 to 0.0.25, in step with
  kyberlib 0.0.25. The package still has no dependencies and does not call
  kyberlib.
- **README states what the code does**: the package checks that a value is
  `bytes` or `bytearray` of exactly 1184 bytes (the ML-KEM-768 encapsulation
  key length). It is marked as an experimental preview that is not on PyPI;
  claims of ML-KEM operations, RFC 9935 validation, a kyberlib-c backend and
  `pip install kyberlib-sdk` are removed, as are the PyPI and docs badges and
  the demo GIF served from raw.githubusercontent.com.
- **Ecosystem section**: replaced with the shared kyberlib ecosystem table;
  `scripts/check_docs.py` now expects the heading "The kyberlib ecosystem".
- **Docs**: `DEVELOPMENT.md`, `docs/ARCHITECTURE.md`, `SECURITY.md` and the
  module docstring describe the package as it is.
- **Fuzzing**: ClusterFuzzLite bundles `kyberlib_sdk` with PyInstaller
  `--paths` instead of an unpinned `pip install`.
- **Tooling**: the devcontainer uses a digest-pinned Python image instead of
  the Rust one; pre-commit runs only `make check-docs`, the one hook whose
  make target exists.
- **Packaging metadata**: `project.license` is the SPDX string
  `"Apache-2.0 OR MIT"`; setuptools deprecates the table form.

### Added

- **Dependabot** configuration for pip, GitHub Actions and Docker.
- **The README independence disclaimer**.
- **`.gitignore`** for the files `pip install .` and pytest leave behind.

## [0.0.18] - 2026-12-04

### Added

- **In lockstep with kyberlib 0.0.18**: Initial kyberlib-sdk-python release aligned with the kyberlib FIPS 203 ML-KEM family.
- **ClusterFuzzLite & compliance**: Added continuous fuzzing, OpenSSF Scorecard, and sebastienrousseau/standards L2 gates.
