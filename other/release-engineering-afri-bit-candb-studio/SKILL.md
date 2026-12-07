---
name: release-engineering
description: Release checklist for CANdb Studio - versioning, CHANGELOG, packaging a .vsix, dependency audit, SBOM, provenance and verification of the packaged extension. Use when preparing or reviewing a release. Never publish or tag without explicit user instruction.
---

# Release engineering

## Versioning
Semantic Versioning. While `0.x`: minor = features or breaking changes (call them out), patch = fixes. Moving to `1.0.0` requires the "automotive-grade baseline": correctness corpus, traceability report, threat model, signed releases (see `automotive-standards-and-process`).

## Checklist
1. `main` is green in CI (compile, lint, unit, integration, `spec:validate`).
2. `CHANGELOG.md`: move Unreleased to the new version; Added / Changed / Fixed / Security; link issues and OpenSpec changes.
3. Archive finished OpenSpec changes (`openspec-archive-change`) so `openspec/specs/` matches the release.
4. Bump `package.json` version (and lockfile) - release branch `release/vX.Y.Z` per existing practice.
5. `npm ci && npm run package && npm run vsix`; install the `.vsix` into a clean VS Code profile; smoke test: open a DBC, edit and save, connect virtual bus, charts update.
6. `npm audit --omit=dev` - record result; no unaddressed High/Critical.
7. SBOM (`npx @cyclonedx/cyclonedx-npm --omit dev`) attached to the release; vendor SDK versions listed.
8. Tag and GitHub release only on explicit user instruction; attach `.vsix`, SBOM, checksums.
9. Post-release: bump to next dev version, open follow-up issues for deferred items.
