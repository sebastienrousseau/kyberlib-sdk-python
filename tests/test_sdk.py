# SPDX-FileCopyrightText: 2026 Sebastien Rousseau
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Tests for the ML-KEM-768 encapsulation key length check."""

import pytest

from kyberlib_sdk import MLKEM768_EK_LEN, validate_ek_length


class _BytesSubclass(bytes):
    """A bytes subclass, which isinstance accepts."""


def test_constant_is_fips_203_ml_kem_768_ek_length() -> None:
    # FIPS 203 Table 3: ek is 384 * k + 32 bytes, with k = 3 for ML-KEM-768.
    assert MLKEM768_EK_LEN == 384 * 3 + 32 == 1184


def test_accepts_bytes_of_exact_length() -> None:
    assert validate_ek_length(b"\x00" * 1184) is True


def test_accepts_bytearray_of_exact_length() -> None:
    assert validate_ek_length(bytearray(1184)) is True


def test_accepts_bytes_subclass_of_exact_length() -> None:
    assert validate_ek_length(_BytesSubclass(1184)) is True


def test_content_is_not_inspected() -> None:
    # A length check only: bytes that fail the FIPS 203 modulus check pass.
    assert validate_ek_length(b"\xff" * 1184) is True


@pytest.mark.parametrize("length", [0, 1, 10, 1183, 1185, 2 * 1184])
def test_rejects_bytes_of_wrong_length(length: int) -> None:
    assert validate_ek_length(bytes(length)) is False
    assert validate_ek_length(bytearray(length)) is False


@pytest.mark.parametrize(
    "value",
    [
        None,
        1184,
        "x" * 1184,
        memoryview(bytes(1184)),
        [0] * 1184,
        tuple(bytes(1184)),
    ],
    ids=["none", "int", "str", "memoryview", "list", "tuple"],
)
def test_rejects_other_types_of_matching_length(value: object) -> None:
    assert validate_ek_length(value) is False


def test_does_not_mutate_bytearray() -> None:
    key = bytearray(range(256)) * 4 + bytearray(160)
    before = bytes(key)
    assert validate_ek_length(key) is True
    assert key == before
