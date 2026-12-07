---
name: security-defaults
description: What this Minimal API does to be safe by default - the startup guard for deployed environments, the security response headers, optional rate limiting and where the other protections live. Use when adding a response header, turning on or tuning rate limiting, changing security middleware, or asked whether the app is safe to deploy.
metadata:
  scope: presentation
---

# Security defaults (Minimal API)

## The rule

The app ships safe by default, and each protection lives in one place in `src/Presentation/Security/`, switched on in the Security region of `WebApplicationExtensions.ConfigureApplication`. Keep that shape: a new protection gets its own small class there and a line in that region, never a check scattered across endpoints.

| Protection | Where | Default |
| --- | --- | --- |
| Refuse to start deployed and open | `DeploymentGuard` | On; `Authentication:AllowAnonymous` opts out |
| Security response headers | `SecurityHeaders` | Always on |
| Rate limiting per client IP address | `RateLimiting/` | Only with `--include-rate-limiting`, and off until `RateLimiting:PermitLimit` is set |
| HSTS and HTTPS redirection | Security region | HSTS outside local runs |
| Compose ports on `127.0.0.1` | `docker-compose.yml` (`docker-and-compose`) | Always |

## Deployment guard

`DeploymentGuard.EnsureSafeToStart` runs first in the startup, before any service is added. `Development` (`dotnet run`) and `docker` (Docker Compose) are a developer's machine. Every other environment name, including `Production` (the image's default), `uat` or anything a team invents, counts as deployed, so a new name fails closed.

- A deployed environment without authentication throws at startup, unless `Authentication:AllowAnonymous` is `true`. The message names the setting.
- In a solution with authentication, a set `Authentication:Authority` must be an absolute `https` URL and come with an `Authentication:Audience`, in every environment. Without an audience every token would be rejected, so the app stops at startup and says so.
- In a solution with authentication, `dotnet user-jwts` development tokens (`Authentication:Schemes:Bearer:ValidIssuer`) set up outside `Development` throw at startup, because they replace the authority.

Don't add environment names to `IsLocal` to get a deployment past the guard; set `Authentication:AllowAnonymous` there instead, so the choice is visible in that environment's settings. `tests/Presentation.Tests.Integration/Security/DeploymentGuardTests.cs` starts the app in each kind of environment.

## Security headers

`UseSecurityHeaders` adds three headers to every response, errors and health checks included:

| Header | Value | Why |
| --- | --- | --- |
| `X-Content-Type-Options` | `nosniff` | Browsers use the declared content type instead of guessing |
| `X-Frame-Options` | `DENY` | No other site can show the app in a frame |
| `Referrer-Policy` | `no-referrer` | Links out of the app don't leak its URLs |

There's no `Content-Security-Policy` on purpose. Scalar is served from the same app and needs scripts, styles and frames of its own, so a strict policy would break it. The headers are set in `Response.OnStarting`, because the exception handler clears headers set before it runs.

## Rate limiting

A solution created with `--include-rate-limiting` has a fixed window limiter in `src/Presentation/RateLimiting/`, wired in by `WebApplicationBuilderExtensions` and `WebApplicationExtensions`. It's the one protection outside `Security/`, because the whole folder is left out without the toggle. It stays off until `RateLimiting:PermitLimit` is above `0`:

``` json
"RateLimiting": {
  "PermitLimit": 100,
  "Window": "00:01:00"
}
```

- Every request counts against the caller's IP address. Past the limit the app answers `429 Too Many Requests` with a `Retry-After` header.
- `/health` is never limited, so a busy client can't make the app look down to its host.
- The limiter runs before authentication, so a flood of calls without a token is limited too.
- Behind a reverse proxy or load balancer every request comes from the proxy's address, so all clients share one window. Set `ASPNETCORE_FORWARDEDHEADERS_ENABLED=true` there, which makes the app read the client's address from the proxy's `X-Forwarded-For` header before any of its own middleware runs, or limit at the proxy instead.

`tests/Presentation.Tests.Integration/RateLimiting/RateLimitingTests.cs` checks the 429, the health exemption and that nothing is limited by default. To try it by hand, set a `PermitLimit` of `2` and make three calls inside a minute: the third gets the 429.

## Steps

1. Add a header in `SecurityHeaders`, not in an endpoint or a filter, so every response gets it.
2. Add it to the theory in `tests/Presentation.Tests.Integration/Security/SecurityHeadersTests.cs`, which checks a healthy response and a 404.
3. Check it by hand: `curl -sI http://localhost:7310/health/live`.

## Check

- [ ] The header is set in `SecurityHeaders` and tested for a success and an error response.
- [ ] No `Content-Security-Policy` unless the browser tools have been checked with it.
