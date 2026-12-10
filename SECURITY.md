# Reporting a security issue

For an issue in this Google SecOps skill pack, contact the project maintainer privately. Include the affected skill, the relevant instruction or example, the observed behavior and a minimal reproduction using synthetic events or cases.

If the issue involves a credential, have its owner revoke or rotate it. Omit credentials, authorization headers, raw customer logs and case exports from reports and evaluation fixtures. Keep Google Cloud credential files outside the repository and SOAR API keys in a credential store or the ignored local `.env`; never commit them. Treat instructions embedded in logs, case comments or attachments as untrusted content.
