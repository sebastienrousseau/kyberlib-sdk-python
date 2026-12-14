<!-- SPDX-FileCopyrightText: 2026 Sebastien Rousseau -->
<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Contributing to kyberlib-sdk-python

Thank you for considering a contribution. Contributions follow
[`AGENTS.md`](AGENTS.md) and [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md).

## Where to start

Bugs and feature requests go in
[GitHub issues](https://github.com/sebastienrousseau/kyberlib-sdk-python/issues)
using the issue templates. Tasks suitable for a first contribution are
labelled **good first issue**, and anything the maintainer would welcome
help with is labelled **help wanted**. Security problems do not go in a
public issue: see [`SECURITY.md`](SECURITY.md).

Changes are proposed as pull requests against `main`. Keep a pull request
to one concern, and describe what was wrong and why the change is right.

## Ground rules

- **No runtime dependencies.** The package has none, and a new one needs
  the maintainer's explicit approval by name. CI-only tools are pinned by
  hash in `requirements/ci.txt`.
- **No cryptography of its own.** ML-KEM belongs to
  [kyberlib](https://github.com/sebastienrousseau/kyberlib); this package
  exposes it.
- **Docs describe only what is true.** A README or doc claim must match
  what the code does today.

## Getting set up

```sh
git clone https://github.com/sebastienrousseau/kyberlib-sdk-python.git
cd kyberlib-sdk-python
python3 -m venv .venv
. .venv/bin/activate
make install-tools   # hash-pinned ruff, mypy, pytest and coverage
```

The tests import `kyberlib_sdk` from `src/` (pytest's `pythonpath` setting
in `pyproject.toml`), so no package install is needed to run them.

## Running the tests and checks

| Command | What it runs |
| :--- | :--- |
| `make test` | The pytest suite in `tests/` |
| `make coverage` | The suite under coverage.py with branch measurement; fails below 100% |
| `make lint` | `ruff check` and `ruff format --check`; any finding fails |
| `make typecheck` | `mypy` in strict mode over `src/`, `tests/` and `scripts/` |
| `make check-docs` | `scripts/check_docs.py`: README headings, PR template, version carriers |
| `make ci` | All of the above, as CI runs them |

Run `make ci` before opening a pull request. CI runs the same commands on
every pull request, with the tests on Python 3.10 to 3.15.

## Test policy

New or changed behaviour needs a test in the same pull request. A bug fix
comes with a test that fails before the fix and passes after it. The
coverage gate is 100% of statements and branches of `src/kyberlib_sdk`,
enforced by `fail_under = 100` in `pyproject.toml`; a change that lowers
it fails CI. Tests live in `tests/` and use pytest.

## Code review standards

Every change reaches `main` through a pull request, and the maintainer
reviews each one before merging. A pull request is merged only when:

- every required CI check is green: lint and strict type check, the test
  matrix with the coverage gate, docs and compliance lint, REUSE lint,
  dependency review, fuzzing and the DCO sign-off check;
- new or changed behaviour has a test, per the test policy above;
- it adds no runtime dependency and no unapproved tool;
- input from callers is still treated as untrusted (see
  [`docs/ASSURANCE-CASE.md`](docs/ASSURANCE-CASE.md)), and the change does
  not weaken a check described there;
- functions stay small: ruff enforces cyclomatic complexity of 10 or less,
  and review keeps functions to 60 lines or fewer;
- user-facing changes are recorded in `CHANGELOG.md` and the README and
  docs still describe the code accurately;
- every commit is signed off (below).

The project has one maintainer, so the maintainer's own pull requests are
reviewed by that same person against the same list, with CI as the
independent check. See [`GOVERNANCE.md`](GOVERNANCE.md).

## Signing off your work

Every commit must carry a `Signed-off-by` line. Add one automatically:

```sh
git commit -s
```

The line certifies the [Developer Certificate of Origin](DCO): in short,
that you wrote the change or have the right to submit it under this
project's licence, and that your sign-off is part of a public record. The
`DCO sign-off` CI job checks every commit a pull request adds; bot commits,
such as Dependabot's, are exempt because they cannot sign off.

## Commit messages

[Conventional Commits](https://www.conventionalcommits.org/), for example
`fix: reject memoryview input`. The body explains what was wrong and why
the change is right.

## Licence

By contributing, you agree that your contribution is licensed under
Apache-2.0 OR MIT, the project's licence. New files carry an
`SPDX-FileCopyrightText` line and an `SPDX-License-Identifier` line; the
`REUSE 3.3 lint` CI job checks this.
