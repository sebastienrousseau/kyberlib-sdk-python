# SPDX-FileCopyrightText: 2026 Sebastien Rousseau
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Keep the README Quick Start runnable against the current package."""

import re
from pathlib import Path

README = Path(__file__).resolve().parents[1] / "README.md"
QUICK_START = re.compile(r"^## Quick Start\n.*?^```python\n(.*?)^```", re.MULTILINE | re.DOTALL)


def test_readme_quick_start_runs() -> None:
    match = QUICK_START.search(README.read_text(encoding="utf-8"))
    assert match is not None, "README.md has no python block under ## Quick Start"
    code = compile(match.group(1), "README.md#quick-start", "exec")
    exec(code, {"__name__": "readme_quick_start"})
