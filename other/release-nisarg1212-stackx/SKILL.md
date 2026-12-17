---
name: release
description: Prepare and verify a release tag and changelog
---

# Release Skill

1. Run `pnpm test` and `pnpm typecheck` to confirm green status.
2. Run `pnpm build` and verify bundle output.
3. Update `CHANGELOG.md` and tag the release commit.
