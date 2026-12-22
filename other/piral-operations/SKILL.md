---
name: piral-operations
description: "Use when deploying or operating a Piral product, covering shell release hosting, the pilet feed, versioning and rollback, authentication and bundle trust, performance, SSR limits, Module Federation, and monorepo portability."
metadata:
  author: "devcui"
  version: "1.0.0"
---

# Piral Operations

This skill covers what happens after a shell and pilet build successfully: serving the shell, running a feed, publishing artifacts, controlling authentication and caching, and rolling out or back. It targets the official Piral 1.13.0 documentation and published runtime behavior checked on 2026-12-18/19. Mark recommendations that come from evidence gaps as engineering precautions, not as built-in Piral guarantees.

## Release artifacts and hosting

- The app shell build is a static single-page application. Serve `dist/release` behind HTTPS with an SPA history fallback, typically `try_files $uri $uri/ /index.html;` in nginx. Without that fallback, deep links such as `/orders/42` return 404 because only the shell server owns routing.
- Cache content-hashed assets as immutable for a year. Serve `index.html` with `no-cache, no-store, must-revalidate` (or a comparably short, revalidating policy) so a new deployment can point at new assets. The official deployment guide gives this split; browsers and CDN behavior still need verification in the real host.
- Build with a fixed, known CLI and package version. Keep pilet bundle URLs versioned and immutable; a new pilet release should not overwrite the bytes behind a URL that an old feed entry still references. Old shell/pilet versions must remain fetchable during rollout and rollback.
- Do not ship the emulator folder or local debug feed as the production shell. Build the release artifact separately from the emulator artifact used by pilets during development.

## The feed contract

The shell requests pilets with `requestPilets(): Promise<PiletMetadata[]>`. The common HTTP contract in the Piral feed docs is a JSON response with an `items` array; the custom-feed sample exposes `GET /api/v1/pilets` and returns entries with fields such as `name`, `version`, `spec: "v2"`, `link`, `dependencies`, `config`, and optional `custom` or `basePath`. The feed URL is application-defined (`requestPilets` performs the fetch); the endpoint path is not imposed by the browser runtime.

- Each item must satisfy the runtime contract for its `spec`. Use generated `pilet build` output rather than hand-authored metadata for normal releases. `spec: "v2"` metadata requires `name`, `version`, `spec`, `requireRef`, and `link`; `spec: "mf"` is a Module Federation transport variant accepted by the CLI.
- Treat the feed as executable-code selection: whoever controls the feed chooses which JavaScript the shell runs. Use HTTPS, an authenticated same-origin endpoint or tightly scoped bearer auth, strict response validation, and server-side authorization. Do not trust feed content from query parameters or third-party origins.
- The custom-feed code in the docs (API-key verification, multipart upload, CDN upload, database activation) is an illustrative starting point, not a secure production implementation. It lacks substantive upload size/type/archive validation, signature/integrity verification, and replay protection. Add those controls and audit who can publish or promote versions.
- `pilet publish` uploads a pilet package to a feed; `piral publish` publishes shell build artifacts (release or emulator) to a configured service URL. Both accept `--url`, `--api-key`, and authorization-mode flags; publish API keys belong in CI/server secrets, never in the shell bundle or browser-visible configuration. The 1.13.0 CLI does not expose the documented `--registry` flag for either command; check the installed publish help before scripting uploads.

## Authentication and authorization

The documented default is a backend-for-frontend: a same-origin browser call uses `credentials: "include"`, the server holds the session cookie (`HttpOnly`, `Secure`, `SameSite`), acquires the token, and requests the user's feed. The alternative for direct cross-origin APIs is a browser-held OIDC access token sent as `Authorization: Bearer ...`; JavaScript-accessible tokens increase XSS exposure and need careful refresh handling.

- The trusted server's per-user feed filtering and the business API's authorization checks are the security boundaries. A route guard or hidden page is not authorization. A filtered feed reduces which bundles a user downloads, but bundle URLs on a public CDN are forwardable and not a secret. If the code itself must be confidential, use authenticated or properly signed delivery for bundles; Piral's default public-bundle guidance does not provide that.
- With cookie auth, protect state-changing endpoints against CSRF (for example a synchronizer token or strict SameSite plus origin checks) and make the CORS boundary deliberate. The official authentication guide has no substantive CSRF recipe; this is an application responsibility. `HttpOnly` prevents script from reading a cookie, not from making authenticated same-origin requests.
- Do not let arbitrary pilets read tokens. The shell can expose a narrow authenticated fetch method through a plugin. API handlers still authorize each operation and resource; the pilet's identity is not a trust credential.
- Publish credentials are separate from user credentials. Restrict who may publish or activate versions; log those actions. Uploaded archives must be validated before storage and before activation.

## Integrity and the limits of signed metadata

Do not claim that Piral 1.13.0's v2/v3 builds provide enforced subresource integrity:

- The 1.13.0 CLI's v2 and v3 specs do not include an `integrity` field (v1 computes one). The inspected v2 loader loads the bundle through `System.import(meta.link)` and has no integrity check on that path.
- A feed item containing an `integrity` property is therefore not proof that the browser verifies the bundle. If content integrity is a requirement, put an explicit signing/verification mechanism in the feed server, gateway, or delivery layer and test that tampered bundles are rejected. Do not claim the built-in loader enforces it.

## Rollout, rollback, and caching

- Version every pilet and shell artifact. Feed-side version selection lets you change which pilet version is served without rebuilding the shell. Rollback is another feed change that activates the prior version.
- Rollback is not instantaneous. Feed caching (the guide suggests 30 seconds plus stale-while-revalidate; treat as guidance, not a guarantee), CDN caches, and already-loaded browser sessions delay when users see the change. Verify the actual policy and say "takes effect on a later fetch/reload," not "immediate".
- Cache pilet bundles as immutable when URLs are content-hashed. Avoid caching authenticated feed responses in shared CDN caches; if caching is desired, partition by user/tenant or keep it private. A public feed can be cached at the edge only when its contents are truly public.
- Activate the shell and pilet versions in a deliberate order: publish immutable assets first, then switch the feed/shell entry. Old assets must remain available until sessions using them have drained.

## Performance

The default startup path fetches the feed, downloads every returned non-lazy pilet in parallel, then calls each `setup`. Optimize the amount of executable code selected for the first screen, not just bundle minification.

- Filter eager versus deferred pilets in the trusted feed or `requestPilets()`. Load a deferred pilet later with the shell context's `addPilet(meta)` operation; do not return all pilets and hide most of them with CSS.
- Split heavy screens inside a pilet with `React.lazy`/`Suspense`. Keep shared singletons such as React, ReactDOM, the router, and the design system as shell import-map externals; list only truly pilet-owned libraries as side-bundles.
- Cache hashed assets for a year; keep `index.html` fresh. Optionally inline a small trusted feed list into server HTML to avoid a request round trip, but then ensure it matches the active release and user.
- The docs' example budgets (about 100 KB shell gzip, 60 KB pilet JS, 5 KB feed, roughly two seconds to first pilet render; "30 pilets × 80 KB") are illustrations, not benchmarks. Measure the real shell, pilet count, network, compression, device, and startup time before setting budgets; the stock Vite template's bundle size also varies with the generated project and CLI version.

## SSR, Module Federation, and portability

- Server-side rendering of pilet content is not first-class in 1.13. The docs describe pre-rendering only a static shell skeleton and loading pilets on the client; the initial HTML lacks pilet content, so do not promise full SSR or strong SEO from it. Island rendering is a v2 direction/experimental, not the default supported path.
- Module Federation is a complementary transport, not a replacement for Piral's feed, typed pilet API, extension slots, and build tooling. Piral supports an `mf` schema; Native Federation interoperability was not found in the inspected runtime inspector and should be treated as unverified. Do not present one as the other.
- In a monorepo, the development link between a pilet and its shell emulator is a dev-time relationship, not the production contract. Runtime portability depends on the Pilet API methods in use, centrally shared externals, shared data/events, extension slots, and other explicit cross-pilet contracts. Keep new API additions additive and verify compatibility before assuming old pilets work unchanged with a new shell.
- The docs mix older `piral.name`/`piral` package metadata with generated `pilet.json` fields (`schemaVersion`, `importmapVersions`, `remoteTypesTarget`, `piralInstances`). Treat the generated 1.13.0 files as the working shape; do not hand-build monorepo metadata from an old example.

## Operational checklist

1. Pin Node.js 22+, Piral packages, CLI, and bundler plugin. Build shell and pilet with the same intended contract.
2. Run pilet `validate`, build all artifacts, record their versions and hashes, and store them under immutable URLs.
3. Upload only from CI with a publish secret; validate archive contents before activation. Publish the new pilet(s), then activate the intended versions in the feed.
4. Verify the real hosting setup: SPA fallback for deep links, fresh `index.html`, immutable assets, HTTPS, cookie attributes/CORS/CSRF for the chosen auth, and feed caching rules.
5. Smoke-test the new shell plus old and new pilet versions. Confirm pilet rollback by switching the feed only; verify shell rollback separately by restoring the previous shell entry and accounting for cached HTML. Account for feed/cache delay and report it honestly.
6. Measure startup with the real feed; defer non-critical pilets and share libraries before promising a speed target.

## Sources

- [Building the app shell](https://docs.piral.io/guides/building-app-shell), [deployment guide](https://docs.piral.io/guides/deployment), [feed service](https://docs.piral.io/concepts/feed-service), [custom feed](https://docs.piral.io/advanced/custom-feed), [feed API specification](https://docs.piral.io/specs/feed-api-specification), [authentication](https://docs.piral.io/guides/authentication), [performance](https://docs.piral.io/advanced/performance), [SSR](https://docs.piral.io/advanced/ssr), [Module Federation](https://docs.piral.io/advanced/module-federation), [monorepo](https://docs.piral.io/advanced/monorepo), [pilet portability](https://docs.piral.io/advanced/pilet-portability), [migration](https://docs.piral.io/advanced/migration), and [CLI reference](https://docs.piral.io/reference/cli).
- Runtime and CLI checks: `piral-base@1.13.0` loader/inspector, `piral-cli@1.13.0` build and publish definitions, and the generated 1.13.0 scaffold, inspected on 2026-12-18/19. Claims about missing v2/v3 integrity, loader behavior, feed example gaps, and stale docs were confirmed from source rather than copied from the prose docs.

## Related skills

- `piral-architecture` for trust boundaries, ownership, and package design.
- `piral-development` for build commands and direct project-local CLI usage.
- `piral-pilets` for the pilet code being released.
- `error-handling-and-diagnostics` for upload/feed failures, `async-state-and-retries` for retry/unknown-outcome handling, `testing-strategy` for release verification, and `web-permissions-and-trust` for Web permission UX.
