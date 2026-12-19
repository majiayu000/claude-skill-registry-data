---
name: web-frontend-recon
description: Front-end JS recon and API-surface extraction — SPA fallback detection, webpack chunk endpoint extraction, uniform auth signature recognition, OAuth/SSO config leak recon, outsourced staging environment discovery. Load when the target is a Vue/React SPA or you need to mine API endpoints/hidden config from JS.
version: 1.0.0
platforms: [windows, linux]
metadata:
  hermes:
    tags: [recon, frontend, js, api, spa, web]
---

# Front-end JS Recon (the goldmine for web targets)

> Front-end code is the attack surface's instruction manual — API endpoints, hidden config and outsourced environment addresses are all in there.
> Real-world source: Peking University School of Life Sciences OA (newoa.bio.pku.edu.cn) recon (2026-08-04).

## Triggers
- Target is a Vue/React SPA (page source is `#app` + a pile of JS chunks)
- You need a complete API endpoint list quickly
- Directory scanning returns all 404s / all 200s and you can't tell real from fake
- Hunting OAuth/SSO config or an outsourced vendor's staging environment

## Workflow

### 1. Identify the SPA and its JS inventory
```
curl the homepage → collect every .js path from <script src>
```
- Signature: `<div id="app">` + a pile of `/static/js/chunk-*.js`
- Pull these first: `chunk-common.*.js`, `chunk-vendors.*.js` (often 500KB–1MB; all the endpoints live here), `index.*.js` (routes + init)

### 2. SPA fallback detection (the anti-false-positive iron rule)
- Vue Router history mode: **every unmatched path returns index.html** (HTTP 200 + text/html + a fixed byte count)
- `/api`, `/v2/api-docs`, `/actuator` all returning 200 ≠ the endpoints exist!
- **How to tell**: `curl -sI` and read Content-Type + size
  - text/html + a fixed size (e.g. 4307) = fallback (fake 200)
  - application/json = real backend API ✅
- Real APIs are recognisable by their error JSON, e.g. `{"code":10001,"error":"未登录..."}` ("not logged in...")
- **Direct access blocked by the fallback → a proxy path can still reach the real API** (proven on iclass, 2026-08-07): `iclass.scu.edu.cn/teachplatform/api/...` returns the SPA homepage HTML directly (a 200 illusion), but the same path through the webvpn proxy `https://https-{host}-{port}.webvpn.edu.cn` returns real JSON. Try the proxy prefix before concluding "API unreachable".
- **The `notoken` naming convention**: Java backends often put `notoken` in the endpoint name (e.g. `/ky/km/kmKnowledgeMap/notoken/list`) = a developer marker for auth exemption. Test those paths first when scanning; they often dump business data straight out.

### 3. Extract API endpoints from webpack chunks
```powershell
# Template-string concatenation pattern (most common)
[regex]::Matches($js, '\$\{n\.Ir\}(/[a-zA-Z0-9_\-/]{2,80})')
# Double-quoted literals
[regex]::Matches($js, '["''](/admin/[a-zA-Z0-9_\-/]{2,80})["'']')
# axios calls
[regex]::Matches($js, '(?:get|post|put|delete)\("([^"]{3,60})"')
```
- Endpoint definition format: `login:["post",`${n.Ir}/uc/home/login`,!1,{...}]` → method + URL + options
- **baseURL config** (goldmine): `baseURL:"http://xxx.stg.外包商.com"` (placeholder vendor staging host) — dev/staging environment addresses leak outright
- Upload endpoints: `/admin/upload/{img,file,import}` are usually separate auth checkpoints

### 4. Recognising a uniform auth layer
- Not-logged-in response: `{"code":10001,"error":"未登录或登录已失效！"}` ("not logged in or session expired!") → one auth middleware in front of every endpoint
- Batch-probe triage:
  | Label | Criterion |
  |---|---|
  | AUTH | Hits the uniform auth code (10001 etc.) |
  | BADREQ | 41001 / bad Request (endpoint exists, params are wrong) |
  | ERR500 | 500 / an error appears (endpoint exists, params may be missing) |
  | **DATA-200!** | code 200 = **reachable unauthenticated = goldmine** |
- Modules reachable unauthenticated (e.g. /uc/home/*) deserve their own deep dive: captcha logic, OAuth config, SSO token handling

### 5. OAuth/SSO config recon
- Look for endpoints under `/uc/*`, `/sso/*`, `/oauth/*`, plus `/authorize` and `/login`
- Unauthenticated POST config endpoints may dump outright: appId, submitUrl (IAM endpoint), redirectUrl
- **What matters**: whether redirectUrl is plain HTTP (the auth code can be intercepted by a MITM); whether appId is enumerable
- pku-style IAM token endpoints: compare responses to malformed / array / over-long tokens (41001 bad Request is the tell)

### 6. Outsourced staging environments (extended attack surface)
- Production front-end baseURL leaks `stg.外包商.com` (a vendor staging host) → resolve DNS + confirm with an HTTP status
- ⚠️ **Scope red line**: the vendor's domain is *not* inside the client's authorised scope! Record it as an information-disclosure finding only; deeper testing needs the user to confirm authorisation
- Test environments typically have weak defences, test data and debug endpoints — a high-value target if it is confirmed in scope

## Pitfalls
- crt.sh is frequently rate-limited (empty responses / JSON parse failures) → merge multiple sources: certspotter (free, ~100 results) + hackertarget hostsearch
- In complex PowerShell commands `$matches` can be null under an Invoke-Expression wrapper → write a .ps1 with write_file, or split into smaller commands
- For large JS files, download with curl to disk first, then regex (piping 727KB straight through tends to break)
- Front-end routes ≠ API endpoints (/admin, /user are Vue routes; the real API is /admin/xxx with backend logic) — tell them apart first
- Version disclosure: fields such as `sys_version` come back in error responses and can be matched against known vulns
- **Tree-endpoint parameter-type trap** (proven on Xiaobei, 2026-08-07): `loadTreeRoot?pcode=` with an **empty string** at the root (`pcode=` followed by a space so urllib encodes it) returned 27 nodes, but expanding a child with the **snowflake key** reported "不存在" (does not exist) — you must use the **code** (e.g. B25). A tree endpoint's pcode is a code, not a key. When stuck, swap the parameter type one at a time
- **Search/list endpoints timing out ≠ non-existent**: searchDoc/listDraft all timed out (slow backend / internal service required), yet the download endpoint (downloadKmDoc) returned a 500 parameter error when docId was missing and a 404 for an invalid ID — use the error shape to distinguish "parameter format right but ID invalid" from "path does not exist"

## Reference case
- PKU newoa.bio: 727KB chunk-common yielded 300+ endpoints → all AUTH behind the uniform auth layer → unauthenticated surface in the uc/ module → pku_login dumped OAuth config → baseURL leaked stg.itknown.com (vendor staging, alive)

## 3D/WebGL site asset recon (proven on pinchen.me, 2026-08-08)
Asset-recon notes for Three.js/R3F sites (model rooms / virtual showrooms):
- **Locating model URLs**: search the chunks for `assets/room`, `\.glb`, `useGLTF` references — the original site's model names can be very plain (pinchen.me's full room is just `n="/assets/room/desk.glb"`, unrelated to the feature name); trust the original site's models first, don't rush to rebuild your own
- **Extracting from single-line obfuscated chunks**: webpack chunks are often one enormous line (read_file shows 0 lines, Select-String fails) → use Python `re.finditer` on keywords and slice ±200 characters of context
- **Texture/map tables**: the original site usually keeps a `{mesh名:"组名"}` (mesh-name → group-name) map in the chunk (desk_lamp:"group1", whiteboard:"group3", book1:"books", Vinyl_1:"vinyl"), with texture URLs following `/assets/room/textures/{group}/{name}.webp` — the group directories are enumerable (12 groups), but the filename mapping often sits in a separate obfuscated module (if guessed URLs are all 404, give up and approximate with a flat group colour)
- **GLB materials=0 ≠ broken model**: original GLBs frequently have no materials and rely on JS applying group textures/colours at runtime — when reconstructing, just assign approximate colours per mesh from the mapping table
- **Large-coordinate-system trap**: Sketchfab scenes use huge units (desk.glb bounding box 153×63×231); fixed camera coordinates will put you inside the model — you must fit the camera dynamically with Box3 after loading
- **DRACO decoding**: the original uses `setDRACOLoader` + `/assets/draco/` — remember the models are draco-compressed when you grab them
