<!-- SPDX-FileCopyrightText: 2026 Sebastien Rousseau -->
<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Roadmap

This roadmap covers roughly the next year. It is a statement of intent by
a single maintainer, not a commitment with dates. The package version
follows kyberlib's `0.0.x` series.

## Where this is

An experimental preview with no dependencies: one constant,
`MLKEM768_EK_LEN = 1184`, and one function, `validate_ek_length`, which
checks that a value is `bytes` or `bytearray` of exactly 1184 bytes. It
performs no ML-KEM operation, does not call kyberlib and is not on PyPI.
The README's [Capabilities at a glance](../README.md#capabilities-at-a-glance)
table marks what is available and what is planned.

## The order

**1. The FIPS 203 modulus check for ML-KEM-768 encapsulation keys.** Today
`True` means right type and right length only. The input check in FIPS 203
section 7.2 also requires every coefficient to be reduced modulo q. This is
the gap most likely to mislead a caller, so it comes first.

**2. Sizes for ML-KEM-512 and ML-KEM-1024.** Length constants and checks
for all three parameter sets and for decapsulation keys and ciphertexts.

**3. Key generation, encapsulation and decapsulation through kyberlib.**
The SDK calls kyberlib rather than implementing ML-KEM in Python. How it
binds to kyberlib (the C ABI in
[kyberlib-c](https://github.com/sebastienrousseau/kyberlib-c) or a native
extension) is not decided, and the choice must keep the pure-Python check
usable without a compiler.

**4. RFC 9935 key files.** PKCS#8, SubjectPublicKeyInfo and PEM, following
`kyberlib-pkcs8` once that crate is published after its audit.

**5. A PyPI release.** Only once the package does something worth
installing from an index, and with trusted publishing and provenance.

## What is deliberately absent

**ML-KEM implemented in Python.** Constant-time arithmetic is not
something CPython can promise, and kyberlib already exists.

**Runtime dependencies.** Each one is code a caller must trust. A binding
to kyberlib is the only one the roadmap expects.
