#!/bin/bash -eu
cd "$SRC/kyberlib-sdk-python"
# PyInstaller bundles kyberlib_sdk from src/, so no pip install is needed.
for fuzzer in fuzz/fuzz_*.py; do
  compile_python_fuzzer "$fuzzer" --paths "$SRC/kyberlib-sdk-python/src"
done
