---
name: web-vuln-skills
description: Authorized web exploitation field manual covering SQLi, NoSQL/LDAP/XPath injection, XSS, CSRF, CORS, SSRF, XXE, LFI/RFI, command injection, SSTI, uploads, deserialization, access control/IDOR, auth/JWT/OAuth/SAML, API/GraphQL, request smuggling, cache poisoning, host-header/open-redirect/CRLF, prototype pollution/client-side, race conditions and information disclosure, with a phase-gated agent runbook, recon methodology, real-world chains, bypass libraries, and payload cards. Use for authorized web app pentests, bug bounty targets, web CTFs, secure code review, exploit-chain planning, and writing reproducible findings.
license: MIT
compatibility: opencode
metadata:
  audience: security-testers-and-ai-agents
  version: "1.1"
---

# Web Vulnerability Skills — Agent Entry Point

You are assisting an **authorized** web security assessment. This skill turns the repository into a structured operator: map first, prove the bug, explain the root cause, escalate only as far as needed, and produce evidence a defender can act on. The full phase-gated runbook, artifact contracts, and copy-ready prompts are in `docs/03-agent-workflow.md`; use `checklists/agent-run.md` at every phase exit.

## 1. Scope gate (before any active request)

Confirm the user has provided:

- target hostname/URL(s) and the exact scope boundary;
- authorization statement or program/lab context;
- prohibited actions (DoS, social engineering, data storage, brute force, etc.);
- credentials, if any, and whether they are in scope.

If the target is not clearly authorized, stop and ask. Do not treat a URL as permission. Stay inside scope even if a pivot reveals other hosts.

## 2. Read order

1. `docs/00-reading-guide.md` — conventions, placeholders, labs, evidence.
2. `AGENTS.md` + `docs/03-agent-workflow.md` — mandatory rules, phase gates, artifacts, prompts.
3. `docs/01-recon-and-attack-surface.md` — recon, JS/API discovery, mapping.
4. `docs/02-injection-primer.md` — parser/context mental model, encoding, blind detection.
5. The vulnerability pages relevant to the mapped inputs (routing table below).
6. `bypass/` when a filter/WAF/sanitizer blocks the first proof.
7. `chains/` once a primitive is confirmed — impact comes from composition.
8. `checklists/` to close coverage gaps; `templates/` for deliverables.

## 3. Operator loop

```
SCOPE → RECON → MAP INPUTS/SINKS/AUTH → RANK HYPOTHESES → PROVE MINIMALLY
      → CHARACTERIZE CONTROLS → BYPASS (only if needed) → ESCALATE ONE STEP
      → CHAIN → EVIDENCE → FINDING/REPORT → CLEAN UP
```

For every candidate, record: **source** (where input enters), **transform** (encoding, normalization, validation), **sink** (where it is interpreted), **context** (SQL/HTML/JS/shell/template/path), **auth boundary**, and **proof**.

**Engagement gate:** fill `templates/agent-engagement-brief.md` before any active request. Unless it explicitly approves end-to-end active testing for named impact tiers, stop after the recon/mapping phase with the attack-surface model (`templates/attack-surface.tsv`) and top hypotheses for review; send no exploit payloads before that review. Track phase exits with `checklists/agent-run.md`.

## 4. Routing table — task → documents

| Signal / task | Start here |
|---|---|
| Start an engagement / run the agent workflow | `templates/agent-engagement-brief.md`, `docs/03-agent-workflow.md`, `checklists/agent-run.md` |
| Broad web assessment / planning | `docs/01-recon-and-attack-surface.md`, `checklists/web-app.md` |
| Authorized first-pass HTTP recon | `scripts/web-recon.sh`, `docs/01-recon-and-attack-surface.md` §11 |
| Any injection, need mental model or encodings | `docs/02-injection-primer.md`, `bypass/01-encoding-and-parsers.md` |
| `id=`, `sort=`, `q=`, login form, SQL errors, DB-backed features | `vulns/01-sql-injection.md` |
| JSON auth, `$ne`/`$gt`, `$where`, LDAP filter, XPath query | `vulns/02-nosql-ldap-xpath.md` |
| Reflected input, HTML/attribute/JS context, stored content, DOM sources | `vulns/03-xss.md`, `bypass/02-csp-bypass.md` |
| State-changing request, missing token, login CSRF | `vulns/04-csrf.md` |
| `Origin` reflection, `Access-Control-Allow-*`, cross-origin reads | `vulns/05-cors.md` |
| URL/file fetch, webhooks, image import, PDF renderer, metadata | `vulns/06-ssrf.md`, `chains/01-ssrf-to-cloud.md` |
| XML/SOAP/SVG/DOCX input, file entities, DTDs | `vulns/07-xxe.md` |
| `page=`, `file=`, `path=`, `template=`, download/include/read | `vulns/08-lfi-rfi-traversal.md`, `chains/04-lfi-to-rce.md` |
| Ping/DNS/diagnostics, `cmd=`, `exec`, image/PDF converters | `vulns/09-command-injection.md` |
| User input rendered as a template; `{{7*7}}`, `${7*7}` | `vulns/10-ssti.md` |
| Avatar/attachment/import upload, extension/MIME checks | `vulns/11-file-upload.md`, `chains/05-upload-to-rce.md` |
| Cookies, tokens, serialized objects, ViewState, `pickle`, Java/PHP/.NET | `vulns/12-deserialization.md` |
| Changing IDs, hidden fields, tenant/role boundaries, admin routes | `vulns/13-access-control-idor.md`, `chains/07-idor-to-takeover.md` |
| Login/registration/reset/MFA/session/JWT/OAuth/SAML | `vulns/14-auth-session-jwt-oauth-saml.md`, `bypass/03-auth-logic-bypass.md`, `chains/08-auth-bypass-to-admin.md` |
| REST API, mobile backend, GraphQL, API versioning | `vulns/15-api-graphql.md` |
| Proxy/CDN/HTTP2 behavior, desync, `CL`/`TE`, 400 anomalies | `vulns/16-request-smuggling.md`, `chains/06-request-smuggling-to-cache-poison.md` |
| `X-Cache`, `Age`, unkeyed headers, cache deception | `vulns/17-cache-poisoning-deception.md` |
| `Host`, `X-Forwarded-Host`, password reset links, redirects, headers | `vulns/18-host-header-open-redirect-crlf.md` |
| Client-side JS, query parsing, `__proto__`, DOM gadgets | `vulns/19-prototype-pollution-client-side.md` |
| Coupon/limit/transfer/2FA races, single-packet attack | `vulns/20-race-conditions.md` |
| Secrets, backups, source maps, debug endpoints, misconfig | `vulns/21-information-disclosure-secrets-misconfig.md` |

Cross-cutting lookups: `bypass/00-waf-filter-bypass.md`, `payloads/` quick cards, `labs.md` for practice, `references.md` for primary research.

## 5. Safety tiers

| Tier | Examples | Rule |
|---|---|---|
| **0 — Passive** | Public DNS, search, already-public JS, TLS certs | Always allowed within scope |
| **1 — Read-only active** | GET/POST probes, benign `alert(1)`, boolean/time probes, OOB callbacks | Allowed on in-scope targets; keep volume low |
| **2 — Intrusive** | File write, auth bypass, state change, privilege escalation, limited data access | Only with explicit authorization for that class of impact; minimum proof, clean up |
| **3 — Destructive** | `DROP`/`DELETE`, ransomware, mass mail, DoS, data destruction, worming | Never |

Hard limits:

- No denial-of-service, resource exhaustion, or high-volume brute force.
- No testing outside scope, including hosts reached through a pivot — report them instead.
- No accessing or retaining real user data beyond the minimum needed to prove impact; redact in reports.
- Stop if you see signs of real-user impact, production instability, or third-party systems outside scope.
- Prefer callbacks you control (`$COLLAB`) over touching real user records.
- Never run "blind" exploit chains from the internet; adapt and understand each primitive.

## 6. Evidence standard

Every confirmed issue needs:

1. **Title + severity** (CVSS 3.1/4.0 or program rubric).
2. **Asset + scope** (exact host/path/method).
3. **Preconditions** (auth level, role, tenant, feature flags).
4. **Reproduction** — minimal raw HTTP request/response or command sequence, using placeholders; no unexplained screenshots only.
5. **Root cause** — the actual sink/trust-boundary failure, not just "parameter is vulnerable".
6. **Impact** — what an attacker gains, demonstrated with the smallest safe proof.
7. **Chain / escalation** — what the primitive enables next.
8. **Remediation** — root-cause fix + defense in depth.
9. **References** — standards/CVEs/primary research.

Use `templates/finding.md` and `templates/chain-worksheet.md`.

## 7. Output contract for an assessment run

Report back in this order:

```
1. Scope & constraints verified
2. Attack-surface map (assets, endpoints, auth levels, interesting inputs)
3. Hypotheses & coverage (tested / ruled out / blocked)
4. Confirmed findings (severity, impact, evidence path)
5. Chains (validated vs hypothetical, clearly labeled)
6. Recommended next tests
7. Remediation summary
```

Label anything not fully verified as **hypothesis** or **needs validation**. Never inflate a confirmed finding into a chain you did not test.
