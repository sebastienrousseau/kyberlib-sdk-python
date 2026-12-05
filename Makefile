ci:
	python3 -m pytest

check-docs:
	python3 scripts/check_docs.py

demo:
	vhs .github/demo.tape
