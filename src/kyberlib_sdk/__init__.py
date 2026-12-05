"""Python SDK for kyberlib FIPS 203 ML-KEM."""
MLKEM768_EK_LEN = 1184

def validate_ek_length(ek: bytes) -> bool:
    return isinstance(ek, (bytes, bytearray)) and len(ek) == MLKEM768_EK_LEN
