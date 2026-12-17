---
name: npm-package-release
description: "Use when publishing or migrating an npm package, wiring GitHub Packages for a scope, or debugging pnpm/npm registry auth in CI, Docker or Fly builds."
version: 1.0.0
license: MIT
platforms: [macos, linux]
metadata:
  hermes:
    tags: [npm, pnpm, github-packages, node, release, ci, docker, fly]
---

# npm package release (GitHub Packages)

The ponti-studios org runs **one registry**: `https://npm.pkg.github.com`. Every
`@ponti-studios/*` package publishes there with the repo's own `GITHUB_TOKEN`; npmjs is
retired (no account, no tokens, deprecation notices only).

## When to Use

- Publishing a new `@ponti-studios/*` package or wiring its release workflow
- Adding a consumer repo that installs org packages
- "pnpm install fails in CI/Docker/Fly but works locally" for org packages
- Migrating a package between registries

## When NOT to Use

- Python/PyPI packages → `python-package-release`
- Public open-source npm packages meant for anonymous installs (GitHub Packages
  requires auth for **all** reads, public or not — see gotchas)

## Rules

1. **One registry for the org.** New packages publish to GitHub Packages. Consumer
   `.npmrc` needs exactly two lines, written for CI by the setup action or step:

   ```ini
   @ponti-studios:registry=https://npm.pkg.github.com
   //npm.pkg.github.com/:_authToken=<token>
   ```

2. **GITHUB_TOKEN is a context, not an env var.** `${GITHUB_TOKEN}` in a shell or
   `.npmrc` interpolates to nothing. Always bridge it: `env: GH_PACKAGES_TOKEN:
   ${{ github.token }}`, then use `${GH_PACKAGES_TOKEN}` in the run step. This applies
   to npmrc lines, docker secrets, everywhere.

3. **A repo's GITHUB_TOKEN needs the package granted to the repo** — org package
   Settings → "Manage Actions access" → Add Repository (Read for consumers, Write for
   the publishing repo). Grants apply to public packages too, and to tarball downloads
   even when metadata resolves anonymously.

4. **Use `gh:`-prefixed specifiers for org packages** — `"@ponti-studios/ui":
   "gh:@ponti-studios/ui@^3.0.1"` in package.json (or the catalog). Built-in pnpm
   alias, needs no config. It gives the lockfile a **registry-qualified key**
   (`@ponti-studios/ui@gh:3.0.1`) that records the working `/download/` tarball URL
   and survives dependabot/renovate re-resolutions — integrity-only entries make
   pnpm construct `/-/` URLs, which GitHub Packages mishandles (redirects to the
   unscoped name on npmjs → 404). Requires pnpm ≥11.1, where the alias landed (pnpm 10 treats `gh:` as a
   link: — hand-record the tarball URL in the lockfile instead, or bump pnpm).
   Keep the `.npmrc` scope mapping as a safety net for transitive org deps.

5. **"Works locally" is a cache lie.** The pnpm store serves previously-fetched
   tarballs by integrity, so local installs pass while CI cold-installs fail. Verify
   registry changes with a cold store, a CI run, or `npm pack <pkg>@<ver>` — never by
   a local `pnpm install` alone.

6. **Never verify a tarball without following redirects.** `curl` gets a 302 from
   GitHub Packages and reports success while the redirect target 404s. Use
   `curl -sL` and assert the final status.

7. **Docker and Fly builds are consumers too.** When a repo sets
   `trustPolicy: no-downgrade` (off by default), pnpm fetches packuments for the whole
   lockfile — including entries outside `--filter` graphs — so image builds need the token via
   `--mount=type=secret` (Dockerfile) fed by `--secret id=…,env=…` (CI) and
   `--build-secret` (Fly remote builder). Never a `--build-arg` (bakes into history).

8. **Publishing is idempotent or it's broken.** Every publish step checks
   `npm view <name>@<version> --registry …` first and skips when the version exists.
   Re-running a release must never be the thing that fails a deploy.

9. **Backfilling a registry? Publish under a non-`latest` tag** for historical
   versions (`--tag backfill`); npm refuses to move `latest` backwards. Only the max
   version publishes untagged.

10. **workflow_dispatch only runs workflows that exist on the default branch** —
    dispatching a one-off on a fresh branch 404s until it merges. Plan the merge first.

11. **Trust the packument, not `npm view`'s cache.** npm caches packuments locally;
    a version can be live for months while `npm view` 404s it. Check
    `curl https://registry.npmjs.org/<pkg> | jq .time` (or pass `--prefer-online`)
    before believing a version is missing.

12. **Deprecating on the old registry needs a live login there.** CI OIDC publishing
    means local tokens rot. If a deprecation can't be automated, name it as an
    explicit leftover for the user with the exact command ready — don't let it
    silently drop.

## Procedure

1. **New package**: set `publishConfig.registry` to `https://npm.pkg.github.com` in
   `package.json`, copy `templates/release-gh-packages.yml`, ensure the workflow has
   `packages: write` + the env-bridged token, merge to main, cut a release.
2. **New consumer repo**: add the two npmrc lines (setup action or inline step with
   `packages: read` permission), grant the repo Read on every org package it
   installs, re-resolve once so lockfiles record `/download/` URLs, wire the docker
   secret if it builds images.
3. **Registry migration**: see `references/gh-packages-gotchas.md` for the full
   sequence and the failure catalog from the 2026-11 ui/auth migration.
