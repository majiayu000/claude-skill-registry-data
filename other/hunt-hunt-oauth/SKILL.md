---
name: hunt-hunt-oauth
description: Hunting skill for OAuth 2.0 / 2.1, OpenID Connect (OIDC), SAML SSO, and JWT authentication.
sources: hackerone_public, hackerone, github_advisories, github_deep, securitylab_github, portswigger_research, devcore_blog, descope_blog, semperis_blog, obsidiansecurity_blog, salt_labs, detectify_labs, doyensec_blog, trace37_labs, nvd_verified
report_count: 365
generated_at: 2026-05-04
quality_score: 120/120
---


# hunt-hunt-oauth (Index)

The full playbook (104,691 bytes) is stored in `reference.md` in this skill directory to avoid blowing subagent context windows.
Read only the relevant line range from `reference.md` (or grep it for your target class/sink) instead of loading the entire file.

## Sections in `reference.md`

- L1: Crown Jewel Targets
- L21: Attack Surface Signals
- L58: Missing state validation
- L61: alg accepted from token header (algorithm confusion)
- L65: OAuth client_secret exposed in frontend
- L69: email used as user identifier (nOAuth pattern)
- L73: OAuth callback writing token to URL fragment
- L77: redirect_uri validation by substring/regex (instead of exact match)
- L82: Insertion Point Taxonomy
- L100: Step-by-Step Hunting Methodology
- L126: Payload & Detection Patterns
- L131: A.1 Substring/lookalike host bypass (Grab H1 #3636415 mallUrl pattern)
- L138: A.2 Userinfo bypass (RFC 3986 §3.2.1 — host parser confusion)
- L144: A.3 IPv6 + userinfo — Google bypass (@weirdmachine HackerNoon 2025)
- L149: A.4 Path traversal (Pixiv H1 #1861974 $2000)
- L154: A.5 IDN homograph (HackTricks OAuth wiki)
- L159: A.6 Regex bypass — unescaped dot (CVE-2024-52289 Authentik, Lukas Omegapoint)
- L164: A.7 Wildcard subdomain takeover — find dangling DNS in *.target.com first
- L167: A.8 Open-redirect chain on whitelisted host (DEV.to lucky_lonerusher 2026, $15K paid)
- L176: B.1 Response-type switching — fragment leakage of code
- L183: B.2 State parameter attacks (RFC 6749 §10.12)
- L184: B.2.a Drop state entirely — CSRF
- L187: B.2.b Fixate state — Anmol's H1 corpus pattern, also bugbounty.ch May 2023 case
- L190: B.3 Force browser swap (SySS Jonas Primbs Browser Swapping IETF 124, 2025-11)
- L191: Attacker initiates flow in Browser A, sends auth URL to victim, victim completes in Browser B
- L192: AS sends code to client; client rejects state mismatch but doesn't invalidate code → attacker uses code
- L194: B.4 nonce removal — OIDC ID Token replay (CVE-2024-10318 NGINX OIDC)
- L198: B.5 prompt=none silent re-authentication (use after one consent for unlimited code minting)
- L205: C.1 alg=none variants (CVE-2025-61152 python-jose, CVE-2026-22817 Hono case-bypass)
- L211: C.2 RS256 → HS256 algorithm confusion (CVE-2024-54150 cjwt, CVE-2024-37568 authlib)
- L212: Step: extract public key from JWKS endpoint /.well-known/jwks.json
- L213: Step: jwt_tool -X k -pk public.pem -p attacker_payload.txt  → forge HS256 token signed with PEM as secret
- L215: C.3 kid injection (Hacking JWT Tokens corpus refs in /tmp corpus)
- L220: C.4 jku redirection (Hacking JWT Tokens: jku Claim Misuse — corpus titles)
- L224: C.5 Audience confusion / cross-service relay (CVE-2025-27370/27371 OpenID Federation)
- L228: C.6 Embedded JWK (Hacking JWT Tokens: JWS Standard for JWT)
- L231: C.7 Entra ID actor token (CVE-2025-55241 Dirk-jan Mollema)
- L232: Outer token: legitimate-looking request to victim tenant SharePoint with victim_oid
- L233: Inner token in actort claim: attacker's own free-tenant token
- L234: Result: cross-tenant Global Admin impersonation
- L236: C.8 njwt buffer poisoning (corpus: `njwt` allocates uninitialized Buffers when number is passed in base64urlEncode)
- L278: E.1 Drop code_verifier from token request (CVE-2023-48228 Authentik)
- L283: E.2 Drop code_challenge from authorization request (CVE-2024-23647 Authentik, Spring CVE-2024-22258)
- L287: E.3 Cloudflare workers-oauth-provider bypass (CVE-2025-4144 — fixed in v0.0.5)
- L288: Auth request without code_challenge → token request WITH code_verifier was accepted
- L294: E.4 PKCE bypass via attacker-controlled URL (trace37 labs Feb 2026)
- L295: Attacker iframes the SSO authorize URL; supplies own code_challenge; knows code_verifier
- L296: Captures the resulting code via MessagePort injection or parent.postMessage
- L297: PKCE only protects in-transit; not against initiation-control
- L301: E.5 Authorization code injection (RFC 9700 §4.5.3.1)
- L302: Attacker initiates own session, gets own code; injects victim's code into attacker's session
- L303: Even with PKCE, if attacker controls victim's code_challenge value → injection works (RFC 9700 §4.5.3.2)
- L309: F.1 Logout redirect (lovable.dev H1 #3581815, post_logout_redirect_uri family)
- L314: F.2 Login next-parameter post-auth landing (commonly named: next, returnTo, returnUrl, callback, redirect, dest, redir, url)
- L319: F.3 Path-traversal bypass (lovable.dev H1 #3599248 fix bypass via /..//)
- L324: F.4 OAuth-callback chain — open redirect on the redirect_uri's host
- L325: 1. Find redirect_uri = https://app.target.com/oauth/callback (whitelisted)
- L326: 2. Find open redirect at https://app.target.com/redir?url=ATTACKER (same host, not OAuth-related)
- L327: 3. Set redirect_uri = https://app.target.com/redir?url=https://attacker.com/grab
- L328: 4. AS validates "starts with target.com" → 302 to /redir → 302 to attacker.com with code
- ... (29 more headings in reference.md)
