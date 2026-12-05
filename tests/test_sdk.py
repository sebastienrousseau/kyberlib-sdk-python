from kyberlib_sdk import validate_ek_length

def test_validate_ek_length():
    assert validate_ek_length(b'\x00' * 1184)
    assert not validate_ek_length(b'\x00' * 10)
