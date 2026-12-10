---
name: api-auth-auditor
description: Maps every API endpoint's auth, roles and rate limits, then flags broken access control (anonymous writes, IDOR fetching another user's record by id, missing role checks, unthrottled login/OTP). Use when auditing endpoint authorization pre-release.
---

# API Auth Auditor

Build a table of every route with who can call it, agree with the user which routes are meant to be public, then fix the gaps with code and a test for each fix. This skill covers the OWASP API Security Top 10 (2023) items that come down to "who may call this": API1 object-level authorization (BOLA/IDOR), API2 broken authentication, API5 function-level authorization, and API4 for the rate limits on login and OTP routes.

Static analysis can't prove that authorization is correct. It can only show where authorization is visibly missing. Say this to the user once, plainly, and never present a clean run as "the API is secure".

## 1. Map the routes

```bash
python3 scripts/audit_routes.py .                    # table + findings
python3 scripts/audit_routes.py . --md > routes.md   # route inventory for docs or the PR
python3 scripts/audit_routes.py . --json             # everything, for tooling
python3 scripts/audit_routes.py . --csv              # one row per route
python3 scripts/audit_routes.py . --fail-on high     # CI gate
```

Exit codes: `0` nothing at or above `--fail-on` (default `medium`) · `1` findings at or above it · `2` no routes found. The script is stdlib-only and read-only. It never runs the app or imports project code.

For each route it records the method, path, handler `file:line`, whether auth is required and how that was decided, the roles or permissions, the id parameters, and whether a rate limit applies.

| Framework | What counts as auth |
|---|---|
| Express / Fastify / Koa | Middleware in the route call, `router.use()`, `app.use('/x', auth, router)` mounts (followed across files), `addHook('onRequest')`, `preHandler`, `.unless({path})`. **Order matters:** a route registered before `app.use(auth)` is public, and the finding says so. |
| Next.js | `app/**/route.ts` handlers, `pages/api`, `middleware.ts`/`proxy.ts` with its `matcher`, and in-handler `auth()` / `getServerSession()` |
| NestJS | `@UseGuards` on the class or method, `APP_GUARD` / `useGlobalGuards`, `@Public()`-style decorators (any `SetMetadata` key with public/skip/anonymous in its name), `@Roles`, `applyDecorators` wrappers, `ThrottlerGuard` / `@Throttle` / `@SkipThrottle` |
| FastAPI | `Depends`/`Security` in the route, `Annotated` aliases such as `CurrentUser`, `APIRouter(dependencies=)`, `include_router(dependencies=)`, `FastAPI(dependencies=)` |
| Flask | `@login_required`, `@jwt_required`, role decorators, `before_request` on the app or blueprint, Flask-Limiter |
| Django / DRF | `login_required`, mixins, `permission_classes`, `DEFAULT_PERMISSION_CLASSES` (DRF defaults to `AllowAny`), `LoginRequiredMiddleware`, routers, throttles |
| ASP.NET Core | `[Authorize]`/`[AllowAnonymous]` on the action, controller and **base classes**, custom attributes derived from `AuthorizeAttribute` (such as `HasPermission`), global `AuthorizeFilter` / `FallbackPolicy` / `RequireAuthorization()`, minimal APIs and `MapGroup`, `[EnableRateLimiting]`, `GlobalLimiter` |
| Spring | `@PreAuthorize`/`@Secured`/`@RolesAllowed`, `SecurityFilterChain` matchers (first match wins). Best effort only. |

Auth is `yes`, `public` (explicitly marked or allowlisted), `NO`, or `?` (`unknown`: the router is mounted somewhere the script couldn't follow, such as a dynamic import). Never report a `?` route as unauthenticated without finding where it is mounted.

| Rule | Severity | Fires when |
|---|---|---|
| `unauthenticated` | high (low for login/signup/webhook/health-style paths, or when the handler checks a signature) | a POST/PUT/PATCH/DELETE route has no visible auth and isn't allowlisted |
| `public-sensitive` | high (medium if explicitly marked public) | a public route's path or handler touches admin, users, payments, exports, delete and similar |
| `inconsistent` | high / medium | a write route lacks the auth (high) or the role/permission (medium) that most of its sibling writes in the same controller/router have |
| `no-role-check` | medium | an admin-style route (`/admin`, `/internal`, `superuser`...), a write to roles/permissions/tenants, or a DELETE on users needs login but no role |
| `no-rate-limit` | medium | a public login/signup/password-reset/OTP/verify/token write has no visible rate limit. Signed-in routes are flagged only for login, password, reset and OTP/2FA words. |
| `idor-risk` | medium, confidence low or medium | an authenticated route with an id parameter loads a record by that id in the handler, and the handler never mentions the current user, owner or tenant |

`idor-risk` only reads the handler's own body. Handlers that hand off to a mediator or service are counted under "id routes not checked for IDOR" at the end of the output, so a quiet IDOR section doesn't mean those routes were checked. The output also lists guard, middleware and attribute names it didn't recognise. If one of them is the project's auth, say so, because every route behind it will look unauthenticated.

## 2. Review the table with the user

Before triaging anything, show the routes marked `NO` and `public` (for big APIs, the `--md` file) and ask which are meant to be public: login, signup, webhooks, health checks, public catalogues. Write the confirmed ones to `.api-auth-public` in the project root:

```
# Confirmed public with <name>, <date>
POST /auth/login
POST /webhooks/stripe        # signature checked in handler
GET  /health
GET  /catalog/*
```

One route per line, method optional, `*` wildcards, and any param syntax matches any other (`:id`, `{id}`, `<int:pk>`). Allowlisted routes only keep the rate-limit check. Re-run after saving.

## 3. Triage

Start with high findings. For each one, **open the handler and read the code path** before you report it:

- `unauthenticated` / `public-sensitive`: is there auth the script can't see (an API gateway, a mesh, a custom wrapper)? Check where the router is mounted and what runs before it.
- `idor-risk`: **never report an IDOR without reading the code path**: the handler, the service or repository it calls, and the query. It's real only when the query is filtered by the id alone and nothing compares the record's owner/tenant with the caller. Admin consoles that are meant to reach every tenant aren't IDOR. Confidence `low` means the load goes through a service that might check.
- `no-rate-limit`: ask whether the gateway or WAF limits it. Account lockout helps against guessing one password, but not against credential stuffing across many accounts.
- `inconsistent`: siblings are a hint, not proof. A POST used as a read may be deliberate.

Report each confirmed issue as one line: what an attacker does, for example "any signed-in user can DELETE /api/projects/42 for a project in another org". Group the rest by rule with counts.

## 4. Fix (with the user's OK)

Prefer **deny by default plus an explicit public allowlist** over adding guards one route at a time:

- **Express:** `app.use(requireAuth)` before all routers, with public routes mounted above it on purpose. Use `express-rate-limit` on auth routes.
- **NestJS:** register `{ provide: APP_GUARD, useClass: JwtAuthGuard }` and use a `@Public()` decorator. Add `ThrottlerGuard` globally and a tighter `@Throttle` on login and OTP routes.
- **FastAPI:** put `dependencies=[Depends(get_current_user)]` on the `APIRouter`. Keep public routes on a separate router.
- **Django/DRF:** set `DEFAULT_PERMISSION_CLASSES = [IsAuthenticated]` and add `AllowAny` only where it's needed. Use `LoginRequiredMiddleware` for plain views.
- **ASP.NET Core:** set a `FallbackPolicy` that requires an authenticated user, or put `[Authorize]` on a base controller. Put `[AllowAnonymous]` only on actions that need it, and remember that `[AllowAnonymous]` on a controller disables every `[Authorize]` inside it. Add `[EnableRateLimiting("login")]` with `AddRateLimiter`.
- **Spring:** end the chain with `.anyRequest().authenticated()` (or `denyAll()`) and use `@PreAuthorize` for roles.
- **IDOR:** scope the query to the caller (`WHERE id = :id AND org_id = :callerOrg`) and return 404 for records that aren't the caller's, rather than load-then-compare in some places and not in others.

**Every fix gets a test** in the project's own test framework that calls the route as the wrong person:

- anonymous → expect 401
- signed in without the role → expect 403
- user of tenant B asking for tenant A's id → expect 404 (or 403)
- 6 rapid login attempts → expect 429

## 5. Re-run

Run the script again and show the before and after counts per rule. Anything left should be on the allowlist or written down as a deliberate decision.

## Rules

- Read-only until the user approves a fix. Don't commit, push or change deployment settings.
- Never report an IDOR, or a route as unauthenticated, without reading the handler and how it is mounted.
- Treat `?` routes and unrecognised guard names as questions, not findings.
- Say plainly that the scan shows missing checks, not correct ones. Gateways, service meshes and checks inside services are invisible to it.
- See `references/sources.md` for the OWASP and framework docs behind each rule, and for which thresholds are this skill's own heuristics.
