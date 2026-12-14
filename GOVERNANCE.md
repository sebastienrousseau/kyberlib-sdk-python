<!-- SPDX-FileCopyrightText: 2026 Sebastien Rousseau -->
<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Governance

Sebastien Rousseau maintains `kyberlib-sdk-python`. Decisions are made via
pull requests.

## Roles and responsibilities

| Role | Held by | Responsible for |
| :--- | :--- | :--- |
| Project lead | Sebastien Rousseau | Reviewing and merging changes, cutting releases, responding to vulnerability reports, and deciding scope |
| Contributor | Anyone opening a pull request | The change they propose, its tests, and the `Signed-off-by` line on each commit |

There is no separate reviewer, release-manager or security-officer role
today, because there is one maintainer. Where this document names a
responsibility, the project lead holds it.

## Decision making

Changes arrive as pull requests and are merged by the project lead once CI
is green. Disagreements are settled in the pull request or the issue that
prompted it. There is no voting procedure, because there is no second
voter: see [Bus factor](#bus-factor).

The scope of the package follows the
[kyberlib](https://github.com/sebastienrousseau/kyberlib) project: this SDK
exposes what kyberlib does, and does not grow cryptography of its own.

## Bus factor

**The bus factor of this project is one.** A single person has commit
access to the repository and can merge, release and handle security
reports. That is a statement of fact, not an aspiration.

The mitigations are the ones available to a single-maintainer project:

- Everything needed to test and release is in the repository: `make ci`
  runs the same lint, type check, tests and coverage gate as CI, and
  `.github/workflows/release.yml` builds a release from a tag. Neither
  depends on a machine only one person has.
- The licence is Apache-2.0 OR MIT, so a fork needs no permission.
- The package has no runtime dependencies and is not published to PyPI,
  so there is no package-index account a successor would need.

## Access continuity

| Asset | Who holds it | If they are unavailable |
| :--- | :--- | :--- |
| GitHub repository and its settings | Project lead | The repository is public; anyone may fork it and continue under the licence |
| Commit and tag signing keys ([`KEYS.asc`](KEYS.asc)) | Project lead | A successor signs with their own key; existing signatures remain verifiable against `KEYS.asc` |
| Private vulnerability reports (GitHub Security Advisories) | Project lead | Reporters can still reach kyberlib's [security policy](https://github.com/sebastienrousseau/kyberlib/blob/main/SECURITY.md); a fork sets up its own |

When a second maintainer joins, they will be given maintain access to the
repository and added to `KEYS.asc` and `SECURITY.md` in a single recorded
change, so that the project can continue if either person becomes
unavailable. Until then, if the project lead becomes unavailable for an
extended period, the honest expectation is that this repository stops
receiving updates. The public history and documentation are sufficient for
someone else to take it up, and the licence permits it.

## Becoming a maintainer

The project would benefit from a second maintainer. A contributor who has
landed several substantive changes and wants commit access should open an
issue asking for it.

## Versioning and releases

The version follows kyberlib's `0.0.x` series and is carried in
`pyproject.toml`, `CITATION.cff` and `CHANGELOG.md`, which
`scripts/check_docs.py` keeps in agreement. See
[`docs/ROADMAP.md`](docs/ROADMAP.md) for what is planned and
[`CONTRIBUTING.md`](CONTRIBUTING.md) for how changes are made.
