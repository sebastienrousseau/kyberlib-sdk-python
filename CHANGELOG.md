# Changelog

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
