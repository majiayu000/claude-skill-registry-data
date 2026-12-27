---
name: secure-architecture
description: Evaluate and design a secure architecture - trust boundaries, identity, centralised authorisation, multi-tenant isolation, encryption, key and secret management, network exposure, resilience - linked to OWASP ASVS 5.0 and NIST SSDF. Use for a design review or a sensitive technical choice.
---

# Secure architecture

## Principles
- **Least privilege** for users, services, tokens and database accounts.
- **Defence in depth**: several independent controls (validation, authorisation, RLS, firewall).
- **Fail securely**: on error, deny rather than allow.
- **Untrusted client**: every security decision is made on the server.
- **Secure by default**: restrictive initial configuration, explicit opening.
- **Simplicity**: fewer components, less attack surface.

## Review grid
| Area | Points to check |
|---|---|
| Trust boundaries | exposed components, service-to-service authentication, private network, isolated administration |
| Identity | provider, hashing (argon2id/bcrypt/scrypt), MFA, account recovery, token lifetime and revocation |
| Authorisation | model (RBAC/ABAC/ownership), centralised decision point, object-level checks, tenant isolation |
| Data | classification, TLS everywhere, encryption at rest, key management (KMS), minimisation, retention |
| Secrets | secret manager, injection at runtime, rotation, no secret on the client |
| Exposure | CORS, headers (CSP, HSTS), signed webhooks, isolated uploads, rate limits |
| Resilience | quotas, timeouts, circuit breakers, encrypted and tested backups |
| Logging | security events traced, log integrity, no sensitive data |
| Delivery chain | protected branches, mandatory review, CI with a security gate, signed artefacts |

## Mappings
- ASVS 5.0: choose the requirements of the profile's level (L1/L2/L3) and mark each one Pass / Fail / justified N-A / Not tested.
- SSDF 1.1: PW.1 (design for security), PW.2 (review the design), PS.1 (protect the code), PO.5 (secure environments).

## Deliverable
Table of areas (matches intent / gap / not evaluated), findings with evidence, recommendations ranked by risk reduction and effort, accepted risks to be validated by a human.

## Rules
Distinguish what is proven by the code from what is inferred from the documentation. Do not recommend a tool or service without justifying the need.
