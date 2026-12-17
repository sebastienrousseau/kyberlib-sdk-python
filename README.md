<!-- SPDX-FileCopyrightText: 2026 Sebastien Rousseau -->
<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

<p align="center">
  <img src="https://cloudcdn.pro/kyberlib/v1/logos/kyberlib.svg" alt="kyberlib-sdk-python logo" width="128" />
</p>

<h1 align="center">kyberlib-sdk-python</h1>

<p align="center">
  Experimental preview: a pure-Python check of ML-KEM-768 encapsulation key length. Not on PyPI; it does not call kyberlib yet.
</p>

<p align="center">
  <a href="https://github.com/sebastienrousseau/kyberlib-sdk-python/actions"><img src="https://img.shields.io/github/actions/workflow/status/sebastienrousseau/kyberlib-sdk-python/ci.yml?style=for-the-badge&logo=github" alt="Build" height="28" /></a>
  <a href="https://scorecard.dev/viewer/?uri=github.com/sebastienrousseau/kyberlib-sdk-python"><img src="https://img.shields.io/ossf-scorecard/github.com/sebastienrousseau/kyberlib-sdk-python?style=for-the-badge&label=OpenSSF%20Scorecard&logo=openssf" alt="OpenSSF Scorecard" height="28" /></a>
  <a href="#license"><img src="https://img.shields.io/badge/license-Apache--2.0%20OR%20MIT-blue.svg?style=for-the-badge" alt="License: Apache-2.0 OR MIT" height="28" /></a>
  <a href="DEVELOPMENT.md"><img src="https://img.shields.io/badge/Python-3.10%2B-93450a.svg?style=for-the-badge&logo=python" alt="Minimum Python version: 3.10" height="28" /></a>
</p>

`kyberlib-sdk-python` is an experimental preview of a Python SDK for the
[kyberlib](https://github.com/sebastienrousseau/kyberlib) FIPS 203 ML-KEM
library. Today the package `kyberlib_sdk` holds one constant,
`MLKEM768_EK_LEN = 1184`, and one function, `validate_ek_length`, which
returns `True` when its argument is `bytes` or `bytearray` of exactly 1184
bytes, the length of an ML-KEM-768 encapsulation key. It performs no ML-KEM
operation, does not parse RFC 9935 key files and does not call kyberlib. It
is not published to PyPI: install it from a clone.

---

## Contents

**Getting started**

- [Install](#install): build from a clone
- [Requirements](#requirements): Python floor, platforms
- [Quick Start](#quick-start): minimal runnable example

**The kyberlib ecosystem**

- [The kyberlib ecosystem](#the-kyberlib-ecosystem): the library and the tools built around it

**Library reference**

- [Capabilities at a glance](#capabilities-at-a-glance): what exists and what is planned
- [Ecosystem comparison](#ecosystem-comparison): where to compare ML-KEM libraries
- [Benchmarks](#benchmarks): none run
- [Features](#features): the public API
- [Configuration](#configuration): none
- [Examples](#examples): runnable examples

**Operational**

- [When not to use kyberlib-sdk-python](#when-not-to-use-kyberlib-sdk-python): limitations
- [Development](#development): make targets, fuzzing, CI
- [Security](#security): reporting and posture
- [Documentation](#documentation): reference docs
- [Stability guarantees](#stability-guarantees): SemVer policy
- [License](#license)

---

## Install

### From a clone

The package is not on PyPI. Install it into a virtual environment from a
clone of this repository:

```sh
git clone https://github.com/sebastienrousseau/kyberlib-sdk-python.git
cd kyberlib-sdk-python
python3 -m venv .venv
. .venv/bin/activate
python -m pip install .
```

The package has no runtime dependencies.

---

## Requirements

Python 3.10 or later, as declared in `pyproject.toml`. The package is pure
Python. CI runs its tests on Python 3.10, 3.11, 3.12, 3.13, 3.14 and 3.15 on
Linux; it has not been tested on macOS or Windows.

---

## Quick Start

```python
from kyberlib_sdk import MLKEM768_EK_LEN, validate_ek_length

assert MLKEM768_EK_LEN == 1184
assert validate_ek_length(bytes(1184))
assert validate_ek_length(bytearray(1184))
assert not validate_ek_length(bytes(1183))
assert not validate_ek_length("x" * 1184)  # not bytes or bytearray
```

`validate_ek_length` checks the type and the length only. It does not check
that the bytes form a valid ML-KEM-768 encapsulation key (the FIPS 203
modulus check), so a `True` result is not a key validation.

---

## The kyberlib ecosystem

kyberlib is one library and the tools built around it, all at version
0.0.27. `kyberlib`, `kyberlib-simd` and `kyberlib-wasm` are on crates.io.
`kyberlib-hybrid` and `kyberlib-pkcs8` are complete but stay
unpublished until the third-party audit. The CLI, the C library and the
two SDKs are experimental previews: built from source, not published,
and smaller than the library, as each row says.

| Component | Purpose | Use case |
| :--- | :--- | :--- |
| [`kyberlib`](https://github.com/sebastienrousseau/kyberlib/tree/main/crates/kyberlib) | FIPS 203 ML-KEM-512, -768 and -1024; typed `KemCore` API; optional `fips` backend. On crates.io | Any Rust program that needs post-quantum key exchange |
| [`kyberlib-wasm`](https://github.com/sebastienrousseau/kyberlib/tree/main/crates/kyberlib-wasm) | `wasm-bindgen` bindings for ML-KEM-768. On crates.io; no npm package | Browsers, Node.js, Deno, Cloudflare Workers |
| [`kyberlib-hybrid`](https://github.com/sebastienrousseau/kyberlib/tree/main/crates/kyberlib-hybrid) | RFC 10024 TLS hybrid groups X25519MLKEM768, SecP256r1MLKEM768 and SecP384r1MLKEM1024, and the X-Wing KEM. Unpublished until the audit | TLS stacks; HPKE-style protocols that need one hybrid secret |
| [`kyberlib-pkcs8`](https://github.com/sebastienrousseau/kyberlib/tree/main/crates/kyberlib-pkcs8) | RFC 9935 PKCS#8, SubjectPublicKeyInfo and PEM, including encrypted PKCS#8. Unpublished until the audit | Key files that OpenSSL 3.5 reads and writes |
| [`kyberlib-cli`](https://github.com/sebastienrousseau/kyberlib-cli) | Experimental preview: runs an ML-KEM-768 round trip, and all three parameter sets in an interactive terminal UI. Build from source | Trying kyberlib from a terminal |
| [`kyberlib-c`](https://github.com/sebastienrousseau/kyberlib-c) | Experimental preview: a C ABI with one function, which checks that an ML-KEM-768 encapsulation key is 1,184 bytes long (no FIPS 203 modulus check yet). Build from source | Early C integration testing |
| [`kyberlib-sdk-python`](https://github.com/sebastienrousseau/kyberlib-sdk-python) | Experimental preview: checks ML-KEM-768 key lengths in pure Python; it does not call kyberlib yet. Build from source | Following the Python API as it takes shape |
| [`kyberlib-sdk-typescript`](https://github.com/sebastienrousseau/kyberlib-sdk-typescript) | Experimental preview: checks ML-KEM-768 key lengths in TypeScript; it does not call `kyberlib-wasm` yet. Build from source | Following the TypeScript API as it takes shape |
| [kyberlib.com](https://kyberlib.com/) | Project website ([source](https://github.com/sebastienrousseau/kyberlib.github.io)) | Guides, security notes and the changelog |
| [docs.kyberlib.com](https://docs.kyberlib.com/kyberlib/index.html) | API reference for every crate in the workspace | Looking up types and functions |

---

## Capabilities at a glance

| Area | Capability | Status |
| :--- | :--- | :--- |
| ML-KEM-768 encapsulation key | Type and length check (`validate_ek_length`) | Available |
| ML-KEM-768 encapsulation key | FIPS 203 modulus check | Planned |
| ML-KEM-512, -768, -1024 | Key generation, encapsulation, decapsulation through kyberlib | Planned |
| RFC 9935 | PKCS#8, SubjectPublicKeyInfo and PEM key parsing | Planned |
| Fuzzing | ClusterFuzzLite runs an Atheris harness over `validate_ek_length` on pull requests | Active |

---

## Ecosystem comparison

This package does not implement ML-KEM, so it has no comparison table. For
how kyberlib compares with other ML-KEM libraries, see
[kyberlib docs/COMPARISON.md](https://github.com/sebastienrousseau/kyberlib/blob/main/docs/COMPARISON.md).

---

## Benchmarks

No benchmarks have been run for this package. For kyberlib's numbers, see
[kyberlib docs/BENCHMARKS.md](https://github.com/sebastienrousseau/kyberlib/blob/main/docs/BENCHMARKS.md).

---

## Features

- `kyberlib_sdk.MLKEM768_EK_LEN`: the integer 1184, the length in bytes of an
  ML-KEM-768 encapsulation key.
- `kyberlib_sdk.validate_ek_length(ek)`: `True` when `ek` is `bytes` or
  `bytearray` of exactly 1184 bytes, otherwise `False`. Other types, such as
  `memoryview` or `str`, return `False`.

---

## Configuration

None. The package has no options, environment variables or dependencies.

---

## Examples

- The [Quick Start](#quick-start) above.
- [`tests/test_sdk.py`](tests/test_sdk.py): the pytest suite, covering the
  accepted types, rejected types and boundary lengths.
- [`fuzz/fuzz_sdk.py`](fuzz/fuzz_sdk.py): the Atheris fuzz harness.

---

## When not to use kyberlib-sdk-python

- You need ML-KEM key generation, encapsulation or decapsulation in Python:
  this package does none of them. Use
  [kyberlib](https://github.com/sebastienrousseau/kyberlib) from Rust, or
  another Python ML-KEM implementation.
- You need to validate an encapsulation key: a length check is not the
  FIPS 203 input check, and malformed keys of the right length pass.
- You need RFC 9935 key files or ML-KEM-512 or -1024 sizes: not supported.
- You need a package from PyPI: none is published.
- You need audited or production-ready code: this is an experimental
  `0.0.27` preview, not independently audited, with an API that will change.

---

## Development

```sh
python3 -m venv .venv
. .venv/bin/activate
make install-tools  # hash-pinned ruff, mypy, pytest and coverage
make ci             # lint, mypy --strict, tests with 100% coverage gate, docs check
```

The tests import `kyberlib_sdk` from `src/`, so no package install is
needed. `make test`, `make coverage`, `make lint`, `make typecheck` and
`make check-docs` run each step on its own.

On every pull request, GitHub Actions runs ruff and `mypy --strict`, the
pytest suite under coverage.py on Python 3.10 to 3.15 with statement and
branch coverage gated at 100%, a DCO sign-off check, `scripts/check_docs.py`,
markdownlint, a REUSE lint, dependency review and ClusterFuzzLite. See
[`CONTRIBUTING.md`](CONTRIBUTING.md) for the test policy and review
standards.

---

## Security

Report vulnerabilities according to [`SECURITY.md`](SECURITY.md). The
package does no cryptography: a security issue in ML-KEM itself belongs to
[kyberlib](https://github.com/sebastienrousseau/kyberlib/blob/main/SECURITY.md).

---

## Documentation

- [`DEVELOPMENT.md`](DEVELOPMENT.md)
- [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md)
- [`docs/ASSURANCE-CASE.md`](docs/ASSURANCE-CASE.md): threat model and input validation
- [`docs/ROADMAP.md`](docs/ROADMAP.md)
- [`docs/VERIFYING.md`](docs/VERIFYING.md): check a release's checksum, signed tag and archive
- [`GOVERNANCE.md`](GOVERNANCE.md)
- [`CHANGELOG.md`](CHANGELOG.md)
- [`CONTRIBUTING.md`](CONTRIBUTING.md)

---

## Stability guarantees

`0.0.x` SemVer: the patch version is the breaking axis until `1.0.0`. As an
experimental preview, the API may change in any release.

---

## License

Dual-licensed under either of [Apache-2.0](LICENSE-APACHE) or [MIT](LICENSE-MIT).

### Independence disclaimer

kyberlib is an independent open-source project maintained in a personal capacity. It is not affiliated with or endorsed by any employer.
