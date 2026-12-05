#!/bin/bash -eu
cd "$SRC/kyberlib-sdk-python"
pip3 install --no-deps .
for fuzzer in fuzz/fuzz_*.py; do
  compile_python_fuzzer "$fuzzer"
done
