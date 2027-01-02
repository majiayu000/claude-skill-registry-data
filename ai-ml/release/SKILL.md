---
description: Use to cut a release with release.sh (changelog, tag, GitHub release).
argument-hint: "<X.Y.Z>"
disable-model-invocation: true
---

# Release

1. Stop unless on `main` with a clean tree and content under `## [Unreleased]` in `CHANGELOG.md`.
2. The version is `X.Y.Z`, without `v`. Ask when it is missing.
3. `./release.sh <version> --dry-run` and show the result. The real run pushes and publishes: wait for the user's go.
4. `./release.sh <version>`.
5. Check with `gh release view v<version>` and report the URL.
