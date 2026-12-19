---
name: hunt-hunt-idor
description: Hunting skill for Insecure Direct Object Reference / Broken Object Level Authorization (BOLA — OWASP API1:2023).
sources: hackerone_public, github_advisories, github_deep, intigriti, huntr, project_zero, microsoft_msrc, bugcrowd, code4rena, immunefi, securitylab_github, nvd_verified
report_count: 1117
generated_at: 2026-05-04
---


# hunt-hunt-idor (Index)

The full playbook (88,027 bytes) is stored in `reference.md` in this skill directory to avoid blowing subagent context windows.
Read only the relevant line range from `reference.md` (or grep it for your target class/sink) instead of loading the entire file.

## Sections in `reference.md`

- L1: Crown Jewel Targets
- L23: Attack Surface Signals
- L28: Sequential ID surface in URL paths (IDOR candidates)
- L32: UUID v1 (timestamp-predictable, CVE-2024-45719 family) generation
- L36: Tenant context in headers / body (BOLA via header swap)
- L40: MongoDB queries missing organization filter (Novu pattern)
- L43: SQL queries missing tenant_id WHERE clause (WeKnora pattern)
- L46: GraphQL resolvers without context.user check (field-level auth missing)
- L50: SCIM endpoints (path vs body ID mismatch — Keycloak issue #46658)
- L54: Mass-assignment unsafe binding (BOLA's cousin)
- L74: Insertion Point Taxonomy
- L96: Step-by-Step Hunting Methodology
- L124: Payload & Detection Patterns
- L129: Direct path enumeration
- L133: Use ffuf for fast brute force (auth header preserved)
- L137: Burp Intruder cluster bomb on numeric ID
- L141: Compare responses by length
- L142: Same length → likely 403/404; different length → likely 200 with other data
- L148: Decode UUIDv1 to extract timestamp + node
- L155: Predict adjacent UUIDs (target generated 1000 tokens/sec)
- L156: Step 1: get a UUID for a known timestamp (e.g., trigger your own password reset)
- L161: Step 2: generate UUIDs for nearby timestamps
- L176: Step 3: try each predicted UUID against the password reset endpoint
- L177: Reference: Apache Answer CVE-2024-45719, GHSA-mr95-vfcf-fx9p
- L178: Reference: GitHub Security Lab issue #816 (bananabr) — CodeQL queries
- L184: Step 1: Introspect schema
- L194: Step 2: Direct IDOR query (often blocked but worth trying first)
- L197: Step 3: Nested-object pivot (the move that pays — tinopreter Feb 2026)
- L198: When `project(id:)` is blocked, query parent and traverse
- L210: Step 4: Field selection IDOR (Yasser Hamoda April 2025)
- L211: Even if you can query the user, try sensitive fields you shouldn't see
- L219: Step 5: Mutation IDOR (HackerOne $12.5k Dec 2025 case — Harshdranjan)
- L226: Step 6: GraphQL alias batching for rate-limit bypass during enumeration
- L234: Step 7: Operation-name pivot (tinopreter pattern)
- L235: Original blocked: query GetProject($id) { project(id: $id) { ... } }
- L236: Bypass: query GetOrgProjects($orgId) { organization(id: $orgId) { projects { ... } } }
- L242: OneUptime pattern (CVE-2026-30956, GHSA-r5v6-2599-9g3m, CVSS 9.9)
- L257: Sam Curry Kia 2024 dealer-portal pattern
- L262: Generic tenant-id header swap (OnSecurity disclosure pattern)
- L267: Tenant body injection (when header isn't there)
- L275: environmentId override (Novu GHSA-323c-xqcq-fpcp)
- L278: Server's findById uses _environmentId only, no _organizationId filter
- L284: Keycloak SCIM issue #46658 (Feb 2026) — universal pattern
- L295: REST equivalent — common in Rails/Django/Express auto-binding apps
- L306: Decode existing JWT
- L309: Common manipulable claims
- L310: - sub: user identity (swap to victim's sub)
- L311: - tenant_id / org_id: tenant context (swap to victim's tenant)
- L312: - roles[]: add "admin" or "owner"
- L313: - exp: extend expiry
- L315: Three exploit paths:
- L316: (a) alg=none — server doesn't verify signature
- L321: Re-encode without signature: header.payload.
- L323: (b) Weak HMAC secret — try jwt_tool with rockyou.txt
- L326: (c) Server uses request header for tenant despite signed JWT (OnSecurity case)
- L327: JWT has tenant_id=3 but server reads Tenantid: header — swap the header
- L349: Verify via subsequent GET — mass-assigned fields may stick even if PATCH response hides them
- L356: Trigger an export job on victim's resource
- L364: Or inject into a job queue (when accessible)
- L374: Webhook-retry IDOR — register a webhook that fires on victim's events
- ... (50 more headings in reference.md)
