# SPDX-FileCopyrightText: 2026 Sebastien Rousseau
# SPDX-License-Identifier: Apache-2.0 OR MIT
# Every target runs a command CI also runs. Install the tools first with
# `make install-tools` (hash-pinned, into the active virtual environment).

PYTHON ?= python3

.PHONY: ci test coverage lint format typecheck check-docs install-tools lock demo

ci: lint typecheck coverage check-docs

test:
	$(PYTHON) -m pytest

coverage:
	$(PYTHON) -m coverage run -m pytest
	$(PYTHON) -m coverage report

lint:
	$(PYTHON) -m ruff check .
	$(PYTHON) -m ruff format --check .

format:
	$(PYTHON) -m ruff format .

typecheck:
	$(PYTHON) -m mypy

check-docs:
	$(PYTHON) scripts/check_docs.py
	$(PYTHON) scripts/test_release_notes.py

install-tools:
	$(PYTHON) -m pip install --require-hashes -r requirements/ci.txt

lock:
	uv pip compile --universal --python-version 3.10 --generate-hashes --no-header \
		requirements/ci.in -o requirements/ci.txt

demo:
	vhs .github/demo.tape
