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
