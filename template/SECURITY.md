# Security Policy

## Reporting a vulnerability

Do not report suspected vulnerabilities in a public issue, discussion, PR, commit message, or shared agent transcript.

Report privately through: `{{PRIVATE_SECURITY_REPORTING_CHANNEL}}`.

Include only the minimum information needed to reproduce safely:

- Affected version/revision and component.
- Vulnerability type and impact.
- Preconditions and minimal reproduction steps.
- Evidence with secrets and personal/sensitive data removed.
- Suggested mitigation if known.

Do not access data that is not yours, disrupt service, persist access, exfiltrate secrets, run broad automated scanning, or test production/third-party systems without explicit written authorization and scope.

## Response

Maintainers will acknowledge within `{{ACKNOWLEDGEMENT_TARGET}}` and coordinate triage, remediation, validation, advisory/CVE handling where applicable, and release timing. Timelines vary with severity and complexity. Coordinated disclosure details are agreed privately.

## Supported versions

`{{SUPPORTED_SECURITY_VERSIONS}}`

## Secure change requirements

Security-relevant changes follow `docs/engineering/SECURITY_ENGINEERING.md`, include negative/abuse tests, and receive independent security review. Secrets are never committed or placed in normal issue/PR text. If exposure occurs, rotate/revoke first; removing the latest file alone is not remediation for history or logs.
