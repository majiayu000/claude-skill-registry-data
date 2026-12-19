---
name: web-spa-recon
description: SPA front-end recon — extract the real API attack surface from a Vue/React single-page app. Recognise SPA fallback, pull JS chunks to extract endpoint definitions/baseURL/staging addresses, separate AUTH from unauthenticated endpoints, and mine the auth endpoint surface (login/SSO/OAuth). Use when the target is a modern front-end/back-end split site.
version: 1.0.0
platforms: [windows, linux]
metadata:
  hermes:
    tags: [recon, spa, frontend, api, javascript, web]
---

# SPA Front-end Recon (extracting the attack surface of a web single-page app)

> On modern sites (Vue/React/ElementUI etc.) the entire backend API is hidden inside the JS bundle — recon is fundamentally about taking the JS apart.

## Triggers
- Target returns a single-page app (title like xxx-front, SPA structure, index.html referencing webpack chunks)
- You need to find API endpoints / hidden endpoints / unauthenticated surface

## Workflow

### 1. Identify the SPA and its fallback
- Homepage HTML: `<div id="app">` + `/static/js/runtime.*.js` / `chunk-vendors.*.js` → Vue; `main.*.js` → React
- **SPA fallback detection (the critical trap)**: under history-mode routing every unmatched path returns index.html (HTTP 200 + `Content-Type: text/html` + a fixed byte count such as 4307)
  - When probing endpoints you must check Content-Type / response size, not just the status code — a 200 from `/api` or `/v2/api-docs` may be the fallback, not a real endpoint
  - A real backend API returns `application/json`

### 2. Pull the JS and extract endpoint definitions
```bash
# Extract JS paths from index.html
# Prefer the big chunks (chunk-common/vendors); endpoint definitions are concentrated there
curl -s http://TARGET/static/js/chunk-common.HASH.js -o common.js
```
grep patterns (mind PowerShell escaping):
| Pattern | What it yields |
|---|---|
| `baseURL:"..."` | Backend address, **staging/dev environment address** (important!) |
| `["get",\`${BASE_URL}/path\`]` or `["post",...]` | Endpoint definition: method + path + whether auth is needed (`!1`=no `!0`=yes) + config |
| `uploadImgUrl=`/`uploadFileUrl=` | Upload endpoints (high-risk surface) |
| `http(s)://domain` | Third-party / outsourced vendor domain leads |
| `login\|captcha\|verify\|ssoToken\|pku\|oauth` context | Authentication endpoint surface |

- Endpoint paths are usually assembled dynamically (`${n.Ir}/admin/...`); use a permissive regex
- Endpoints for lazily-loaded routes may live in on-demand chunks — extract the `webpackChunk` manifest first

### 3. Batch-probe and triage endpoints
Issue lightweight GETs against the extracted endpoints (read-only, within RoE):
```
Triage rules:
- Contains the uniform not-logged-in code (e.g. 10001) → AUTH (already authenticated, skip or pivot to the auth surface)
- 404 / Not Found → does not exist
- Returns JSON data / 200 + length > 100 → DATA! (unauthenticated candidate, dig in)
- Anything else → inspect the response individually
```
- Business prefixes such as /admin/ usually sit behind uniform auth; **auth prefixes (/uc/, /auth/, /login, /sso) being reachable unauthenticated** is normal by design — captcha bypass, SSO token validation and OAuth config leaks are mined there
- Goldmine unauthenticated endpoints: `/export`, `/download`, `/list`, `/look`, `/addressbook`, `/user/data` style

### 4. High-value leads
- **Staging address leak**: production front-end hardcodes a test environment in baseURL (e.g. xxx.stg.vendor.com) — confirm reachability and record it as information disclosure; ⚠️ the third-party domain may be outside scope, confirm before deeper testing
- **OAuth client config served unauthenticated** (e.g. /uc/home/pku_login): appId + submitUrl + redirectUrl — check whether the callback is plain HTTP
- **System version**: responses often carry a `sys_version` field (info disclosure + vuln matching)
- Outsourced developer domains (itknown.com and the like) → supply-chain leads

## Pitfalls
- crt.sh is often rate-limited (empty responses / 0 bytes) → switch to certspotter / hackertarget API
- PowerShell regex escaping hell: for JS extraction wrap the pattern in single quotes; `${` must be escaped or built with char concatenation
- For large JS (700KB+) read it in one go with Get-Content -Raw then regex; don't go line by line
- Keep probes lightweight (30–50 per round); if everything is AUTH, pivot to the auth surface instead of brute-forcing enumeration
