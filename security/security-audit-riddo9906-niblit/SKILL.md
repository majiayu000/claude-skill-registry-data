---
name: security-audit
description: Read-only SAML SSO static audit and repository-health inspection using Niblit's registered MCP targets.
---
# Security audit playbook

## Authority and scope
Use the Niblit Security Audit MCP tools only against registered repository ids. The caller must not supply an arbitrary filesystem path. These tools are read-only, have no side effects, do not execute target code and do not make network requests. Skills provide instructions; they do not grant permission.

## SAML 2.0 static audit
1. Call list_audit_targets if the repository id is unknown.
2. Call saml_static_scan with the registered repository id and, optionally, a narrow relative sub_path.
3. Review parser hardening, Response/Assertion signature validation, exact signed-node binding, duplicate IDs/XSW, issuer and subject/NameID binding, audience/recipient, InResponseTo, AssertionID replay protection, NotBefore/NotOnOrAfter and ACS/redirect allowlists.
4. Treat missing indicators as review leads, not proof of a vulnerability. Follow actual control flow and inspect trusted IdP metadata, library configuration and runtime policy manually.
5. Record rule ids, severity, file/line and remediation. Never reproduce assertion content, credential values, tokens, keys or certificates.

## Repository health
1. Call repo_health_scan against a registered repository id.
2. Review dependency lockfile presence, test inventory, CI configuration, Docker build-context exclusions and environment-file ignore rules.
3. Remember that presence checks do not prove that CI executes tests or that dependency versions are secure.
4. Escalate uncertain findings for a source-level review; do not automatically modify files.

## Required report fields
Include repository id, relative scan scope, scanned file/byte counts, skipped-file counts, finding ids/severity/locations, confidence and remediation. Explicitly state that the scan was static and read-only.


## Additional cryptographic and redirect checks
- Reject SHA-1-based XML signature and digest algorithms; confirm the actual allowed-algorithm policy.
- Treat RelayState as untrusted input and require allowlisted relative destinations or an opaque server-side state reference.
- Review both Response and Assertion signature coverage; confirm the exact verified XML node is the one consumed.
