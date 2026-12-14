<!-- SPDX-FileCopyrightText: 2026 Sebastien Rousseau -->
<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Architecture

`kyberlib-sdk-python` is an experimental preview. It is one pure-Python
module, `src/kyberlib_sdk/__init__.py`, with no dependencies:

- `MLKEM768_EK_LEN = 1184`, the ML-KEM-768 encapsulation key length in bytes.
- `validate_ek_length(ek)`, which returns `True` when `ek` is `bytes` or
  `bytearray` of exactly that length.

It does not wrap or call `kyberlib` yet, and performs no ML-KEM operation.

The threat model and input-validation argument are in
[`ASSURANCE-CASE.md`](ASSURANCE-CASE.md); planned work is in
[`ROADMAP.md`](ROADMAP.md).
