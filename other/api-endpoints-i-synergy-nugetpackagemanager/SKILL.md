---
name: api-endpoints
description: API endpoint creation, OpenAPI configuration, Kiota client generation, and API security hardening. Use when creating Minimal API endpoints, setting up API projects, generating Kiota clients, configuring OpenAPI/Swagger, or hardening API security (rate limiting, CORS, validation, HTTPS).
requires:
  - security
---

# API Endpoints Skill

Expert for creating and configuring .NET Minimal API endpoints with full OpenAPI, Kiota client generation, and security hardening.

## When to Use

- Creating a new API endpoint (CRUD, search, download, etc.)
- Setting up a new API project from scratch
- Generating or regenerating a Kiota client from an OpenAPI spec
- Adding OpenAPI configuration (transformers, document generation)
- Hardening API security (validation, rate limiting, CORS, HTTPS, auth)
- Auditing existing endpoints for compliance with patterns

## Workflows

### New API Endpoint

1. Read `references/endpoints.md` for the complete pattern
2. Create the endpoint class with `MapGroup`, version set, and auth
3. Use named static methods (never inline lambdas) with `[FromServices]`, `[FromBody]`, `[FromRoute]`, `[FromQuery]`
4. Return `Results<T1, T2>` with `TypedResults.*` factory methods
5. Declare all produces metadata: `.Produces<T>(statusCode)` for success + `.Produces(statusCode)` for errors
6. Add `.WithValidation<T>()` on POST/PUT routes + `.ProducesValidationProblem()`
7. Register the endpoint in Program.cs via `.Map{Entity}Endpoints()`; the group carries `RequireRateLimiting(RateLimits.Api)`

### New API Project

1. Configure `.csproj` with OpenAPI document generation properties and Kiota MSBuild target (see `references/openapi.md`)
2. Add `Microsoft.Extensions.ApiDescription.Server` package reference
3. Set up `Program.cs` with combined document + schema transformers in a single `AddOpenApi()` call (see `references/openapi.md`)
4. Configure security middleware in order: `EnsureSecureStartup()` after `Build()`, then `UseTrustedForwardedHeaders`, `UseSecurityHeaders`, `UseExceptionHandler`, `UseHttpsRedirection`, `UseCors` (only when a browser calls the API directly), `UseAuthentication`, `UseRateLimiter`, `UseAuthorization` (see `references/security.md`). Map OpenAPI in Development only
5. Pin Kiota version in `.config/dotnet-tools.json` with `rollForward: false`

### New Kiota Client

The solution has one client project, `{ApplicationName}.Clients`. A new API does not add a client project: the existing one regenerates `Api/` from the API's document.

1. Keep the client flat: `src/{ApplicationName}.Clients/` with `Api/` for generated source (see `references/kiota.md`)
2. The client `.csproj` references `Microsoft.Kiota.Bundle` and `Microsoft.Extensions.Http`, and references the API with `ReferenceOutputAssembly="false"` for build order only
3. Registration lives in `{ApplicationName}.App.Shared` (`HostApplicationBuilderExtensions`), not in the client project
4. Commit the generated source: `Api/` (including `Models/`), and `kiota-lock.json` if the generator wrote one
5. The API's Debug build regenerates `Api/`; Release builds never do. Pass `-p:{ApplicationName}GenerateApiClient=false` to skip regeneration

### Security Hardening

1. **Validation**: Data Annotations on request models + `.WithValidation<T>()` filter on every POST/PUT route (see `references/security.md`)
2. **Rate limiting**: the named `RateLimits.Api` policy (`AddApiRateLimiting()`), partitioned per caller (subject, else IP; IPv6 at /64), fixed window 1000 req/min, 429 with `Retry-After`, attached to every route group with `RequireRateLimiting`
3. **CORS**: Explicit origins (never `AllowAnyOrigin` in production), call `UseCors` before `UseAuthorization`
4. **HTTPS**: `UseHttpsRedirection` for all environments
5. **Auth**: No scheme is scaffolded. Outside Development the host refuses to start unless `AllowedHosts` lists the real host names, and `AuthorizationOptions.FallbackPolicy` is set with a usable scheme or `Security:AllowAnonymous` is `true` (`EnsureSecureStartup`)

## Key Rules (non-negotiable)

- Named static methods — never inline lambdas
- `TypedResults.*` — not `Results.*`
- Explicit `.Produces<T>()` on every route (success + errors)
- `.WithValidation<T>()` + `.ProducesValidationProblem()` on POST/PUT
- `[FromServices]`, `[FromBody]`, `[FromRoute]`, `[FromQuery]` on all parameters
- `CancellationToken cancellationToken = default` on all async methods
- Individual command parameters — never pass model objects to commands
- Document + schema transformers in a single `AddOpenApi()` call — no document name parameter
- `Microsoft.Kiota.Bundle` — not individual Kiota packages
- API `.csproj` writes the OpenAPI document on Debug builds only (rule 19); Release never writes it
- Rate limiting and HTTPS middleware must be present; CORS only when a browser calls the API directly
- Middleware order: probes → Authentication → RateLimiter → Authorization (after HTTPS)
- Paged lists take `page` and `pageSize`, bounded by `PagingLimits` (never `GenericConstants.MaxPageSize`)
- Refusals: only `DomainRefusalException` reaches the caller (rule 32)

## References

- `references/endpoints.md` — Complete endpoint code patterns, route metadata, TypedResults
- `references/openapi.md` — .csproj configuration, document/schema transformers, build-time generation
- `references/kiota.md` — Client naming, project setup, DI registration, MSBuild target
- `references/security.md` — Validation filter, rate limiting, CORS, HTTPS, auth patterns

## Templates

- `.ai/reference/templates/endpoint.cs.txt` — Endpoint class template
- `.ai/reference/templates/command-handler.cs.txt` — Command handler template
- `.ai/reference/templates/query-handler.cs.txt` — Query handler template

## Patterns

- `.ai/patterns/api-patterns.md` — Full API endpoint patterns reference
- `.ai/reference/critical-rules.md` — Non-negotiable critical rules (rules 16-21 for API)
