<!-- SPDX-FileCopyrightText: 2026 Sebastien Rousseau -->
<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Security Policy

## Supported versions

`kyberlib-sdk-python` is an experimental preview, and no version has been
released yet. Once releases exist, only the latest `0.0.x` release receives
security fixes.

## Scope

The package checks that a value is `bytes` or `bytearray` of 1184 bytes, the
ML-KEM-768 encapsulation key length. It performs no cryptographic operation
and does not call kyberlib. A vulnerability in ML-KEM itself belongs to
[kyberlib](https://github.com/sebastienrousseau/kyberlib/blob/main/SECURITY.md).

## Reporting a vulnerability

Report vulnerabilities privately via [GitHub Security Advisories](https://github.com/sebastienrousseau/kyberlib-sdk-python/security/advisories/new).
Do not open public issues for security bugs. Include a description, the
affected version or commit, and a reproducer if you have one.

## Response and disclosure

- Acknowledgement within 48 hours.
- Triage and severity within 7 days.
- Fix target within 30 days for critical issues.

Reports are handled by coordinated disclosure: the fix is released first,
then the advisory is published, crediting the reporter with their
permission.

## Credit

Reporters are credited by the name or handle they choose, in two places:
the published GitHub Security Advisory (as a credited user) and the
`CHANGELOG.md` entry for the release that carries the fix. A reporter who
prefers to stay anonymous is not named anywhere. Tell us your preference
in the report; without one, we ask before publishing.

## Assurance

[`docs/ASSURANCE-CASE.md`](docs/ASSURANCE-CASE.md) sets out the threat
model, how input is validated, and which common weaknesses are countered.
