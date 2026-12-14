# SPDX-FileCopyrightText: 2026 Sebastien Rousseau
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Experimental preview: ML-KEM-768 encapsulation key length check.

Does not call kyberlib and performs no ML-KEM operation.
"""

MLKEM768_EK_LEN = 1184


def validate_ek_length(ek: object) -> bool:
    """Return True when ek is bytes or bytearray of exactly MLKEM768_EK_LEN bytes.

    Any other type, including memoryview and str, returns False. This is a
    type and length check only, not the FIPS 203 encapsulation key check.
    """
    return isinstance(ek, (bytes, bytearray)) and len(ek) == MLKEM768_EK_LEN
