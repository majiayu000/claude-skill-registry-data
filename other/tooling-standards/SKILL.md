---
name: tooling-standards
description: Apply the owner's repository tooling standards when configuring or changing Mise tasks, Hk hooks, GitHub Actions, containers, Renovate, ignore rules, service addresses, tests or version pinning. Exclude Home Assistant integration or personal app scaffolding where their own skills already cover the conventions.
---

# Tooling Standards

## Addresses

- Prefer configured DNS, then Tailscale IP, then local hostname, then raw IP,
  honouring explicit endpoints and client reachability.
- Keep real scheme, port and path (HTTPS only where supported) and use the
  format each consumer requires.

## Containers

- Take OCI labels from `docker/metadata-action`.
- Gate image publishing by building with `load`, smoke-testing and pushing from
  builder cache (no candidate tags, no image vulnerability scan).
- Cross-compile multi-arch images with `--platform=$BUILDPLATFORM` or native
  runners, not QEMU.

## GitHub Actions

- Run independent jobs in parallel, set per-workflow/ref concurrency
  (cancelling superseded runs, never release tags) and avoid running the same
  validator twice.
- Scope secrets to steps that need them and set `persist-credentials: false` on
  checkout.
- Prefer always building or `paths-ignore` over custom change detection; split
  or shard suites only when they exceed a few minutes.
- Add caches only when they measurably shorten runs.

## Hk

- Use Hk in `hk.pkl` with builtins where available (backed by Mise tools); skip
  hooks in small static repos unless they prevent a realistic error.
- Match step file patterns to formatter coverage and ignore files.

## Ignore Rules

- Ignore only generated, secret, cache, state or local-config paths the project
  produces (narrow patterns, trailing slashes for directories), skipping global
  excludes. Do not ignore artefacts the project should not produce.

## Mise

- Inherit global Mise tools and tasks; declare only project-specific tools,
  overriding a global tool only for real compatibility (`system` preferred).
- Use a small task vocabulary (`check`, `fmt`, `setup`), adding tasks only when
  shared tasks do not cover them.

## Renovate

- `dotfiles/renovate/default.json5` owns shared presets and pin comments. Use
  the hosted Renovate app (no local update tasks).
- Pin release-less source to an immutable revision without checksums.
- Use native and shared managers; add a local regex manager only for values
  they cannot update with the version (such as a required checksum). Group pins
  that must move together, keep compatibility holds and validate with
  `check:updates`.

## Tests & Dependencies

- Use the smallest test framework the tests need; keep a larger one only for
  concrete value (such as fixtures or integration tests).
- Trace vulnerable transitive dependencies to their owning tool and remove
  unneeded tools completely (declarations, lockfiles, CI).

## Versions & Pinning

- Use major tags for GitHub Actions (or default branch if none), `latest` for
  CI and Mise tools unless held back (comment why in one line) and exact
  versions for deployed images, charts and providers (lockfiles may pin
  provider ranges).
- Never pin digests or Action SHAs, except `latest@sha256:` for images that
  publish only `latest`.
