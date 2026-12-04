import sys
import atheris
from kyberlib_sdk import validate_ek_length

def TestOneInput(data: bytes) -> None:
    validate_ek_length(data)

atheris.Setup(sys.argv, TestOneInput)
atheris.Fuzz()
