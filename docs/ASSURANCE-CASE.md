<!-- SPDX-FileCopyrightText: 2026 Sebastien Rousseau -->
<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Assurance case

An assurance case is an argument, supported by evidence, that the software
is adequately secure for what it does. This one is short, because the
package does very little, and its strongest claim is about what it does
not do.

## What this software is

`kyberlib-sdk-python` is an experimental preview of a Python SDK for
kyberlib. Today it is one module, `src/kyberlib_sdk/__init__.py`, with no
dependencies. It holds a constant, `MLKEM768_EK_LEN = 1184`, and one
function, `validate_ek_length(ek)`, which returns `True` when `ek` is
`bytes` or `bytearray` (or a subclass of either) of exactly 1184 bytes and
`False` for anything else. It performs no cryptographic operation, does no
I/O, keeps no state and does not call kyberlib.

## Threat model

**Asset.** The correctness of the answer `validate_ek_length` gives: a
caller may use it to decide whether a value has the size of an ML-KEM-768
encapsulation key before passing it on.

**Trust boundary.** The function's argument. It comes from the caller and
may originate from a network peer, so it is treated as hostile: any Python
object, of any type and size, chosen to crash the call, make it misreport,
or make it run for a long time.

**Attacker goals considered.**

| Goal | Outcome |
| :--- | :--- |
| Make the function raise | Not possible for built-in types: `isinstance` is checked before `len`, so a non-bytes value never reaches `len`. |
| Make a wrong-size or wrong-type value pass | Rejected: the type must be `bytes` or `bytearray` and the length exactly 1184. |
| Exhaust CPU or memory | `len` on `bytes` and `bytearray` is constant time; the function copies and allocates nothing. |
| Change the caller's data | The function only reads the type and length; a test checks that a `bytearray` is unchanged. |
| Leak secrets through timing | An encapsulation key is public. The function never reads the key's content, so its timing does not depend on it. |

**Out of scope.** A `bytes` or `bytearray` subclass written by the caller
that overrides `__len__` controls its own answer; that is the caller's own
code, not an input from an attacker. Weaknesses in the Python interpreter
itself are also out of scope.

## Input validation

The function validates its one input with an allowlist: two accepted types
and one accepted length. Everything else, including `memoryview`, `str`,
`list`, `tuple`, `int` and `None`, returns `False`. It never raises for
these inputs and never coerces one type into another.

What it does not validate is the content. FIPS 203 section 7.2 requires an
encapsulation key's coefficients to be reduced modulo q (the modulus
check); this package does not perform that check, so 1184 bytes that fail
it still return `True`. The README, `SECURITY.md` and the docstring say so,
and a test pins this behaviour so that it cannot change silently.

## Common weaknesses countered

| Weakness (CWE) | How it is countered |
| :--- | :--- |
| CWE-20 Improper input validation | Allowlist of types and an exact length, tested for each rejected type and for lengths 0, 1, 10, 1183, 1185 and 2368. |
| CWE-704 Incorrect type conversion | No conversion: values of other types are rejected, not converted to bytes. |
| CWE-400 Uncontrolled resource consumption | Constant-time type and length checks; no allocation, loop or recursion. |
| CWE-1104 Use of unmaintained third-party components | No runtime dependencies. CI-only tools are pinned by version and hash in `requirements/ci.txt`. |
| CWE-494 Download of code without integrity check | CI installs tools with `pip --require-hashes`; GitHub Actions are pinned by commit SHA. |
| CWE-1357 Reliance on insufficiently trustworthy component | Dependency review runs on every pull request. |

## The evidence

- 18 pytest tests in [`tests/test_sdk.py`](../tests/test_sdk.py) over the
  accepted types, rejected types and boundary lengths, run on Python 3.10
  to 3.15 in CI.
- Statement and branch coverage of `src/kyberlib_sdk` measured by
  coverage.py, gated at 100% in CI.
- `ruff` and `mypy --strict` run in CI; any finding fails the build.
- An [Atheris](https://github.com/google/atheris) harness,
  [`fuzz/fuzz_sdk.py`](../fuzz/fuzz_sdk.py), run by ClusterFuzzLite on
  every pull request.
- The OpenSSF Scorecard workflow and REUSE licence lint.

## What this case does not claim

- It does not claim the bytes are a valid ML-KEM-768 encapsulation key.
  `True` means right type and right length, nothing more.
- It does not claim any cryptographic property. The package performs no
  cryptography; ML-KEM's assurance belongs to
  [kyberlib](https://github.com/sebastienrousseau/kyberlib).
- It does not claim independent review. The project has one maintainer
  and no third party has audited it.

## Reporting a problem with this case

If you can construct an input that makes `validate_ek_length` raise, hang,
or return `True` for anything other than `bytes` or `bytearray` of 1184
bytes, report it as described in [`SECURITY.md`](../SECURITY.md).
