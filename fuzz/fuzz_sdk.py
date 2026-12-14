# SPDX-FileCopyrightText: 2026 Sebastien Rousseau
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Atheris fuzz harness for validate_ek_length."""

import sys

import atheris

from kyberlib_sdk import validate_ek_length


def TestOneInput(data: bytes) -> None:
    validate_ek_length(data)


atheris.Setup(sys.argv, TestOneInput)
atheris.Fuzz()
