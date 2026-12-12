"""Experimental preview: ML-KEM-768 encapsulation key length check.

Does not call kyberlib and performs no ML-KEM operation.
"""
MLKEM768_EK_LEN = 1184

def validate_ek_length(ek: bytes) -> bool:
    return isinstance(ek, (bytes, bytearray)) and len(ek) == MLKEM768_EK_LEN
