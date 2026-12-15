---
name: version-bump
description: Use when cutting a release or bumping the version in this workspace, "npm version minor", "npm version patch", "npm version major", "bump the version", "cut a release", "tag a new version", "release a patch/minor/major", "tag v1.2.0". Every app, lib and API shares one semver version; bumps all of them, makes a "Release vX.Y.Z" commit and puts an annotated vX.Y.Z tag on that commit. CI tags each merge between releases as a vX.Y.Z.N build.
---

# Version bump

The workspace follows [semver 2.0.0](https://semver.org) with one version for everything: every app, lib and API (sparrow, raven, `@raven/core`, and any project added later) carries the same number. Every release is one commit, `Release vX.Y.Z`, carrying an annotated tag that is exactly `vX.Y.Z`. A tag never names a product: no `sparrow-v0.4.0`, no `raven-v1.0.0`.

`scripts/bump_version.sh` does the whole thing. `npm version` does not work here (the root `package.json` has no version and does not know about the Python projects), so when asked for `npm version <bump>`, run this script instead. Never edit versions or create release tags by hand.

Older `maester-vX.Y.Z` tags stay as they are; the line continues from the latest `vX.Y.Z` tag.

## Builds between releases

Every merge into `main` is a build. `main-smoke-test.yml` works out the next one with `scripts/bump_version.sh --print build`, bakes it into the images (raven's side menu shows it), and once they pass the smoke test tags the merge `vX.Y.Z.N`, the Nth build of `X.Y.Z`, where N is the number of commits on `main` since `vX.Y.Z`. Runs for different merges overlap and none is ever cancelled, so a skipped number just means that merge's run has not finished or failed. It then publishes a GitHub Release titled `vX.Y.Z.N (<short sha>)` and pushes raven's image as `:X.Y.Z.N`. Builds write no files and make no commit: four numbers are not semver, so every `package.json`, `VERSION` and `pyproject.toml` stays at `X.Y.Z`.

`build` and `--print` are CI's. Never run `scripts/bump_version.sh build` by hand. Patch, minor and major stay the user's, through the steps below. A build tag counts as its `X.Y.Z`, so the next bump drops the build number: after `v0.5.3.4`, `patch` gives `v0.5.4`, and the merge after that is `v0.5.4.1`. CI recognises the pushed `Release vX.Y.Z` commit, gives it no build number, and publishes its tag as the GitHub Release.

## Pick the bump

| Change since the last tag                                                    | Bump          |
| ---------------------------------------------------------------------------- | ------------- |
| Breaking: removed or renamed a tool, env var, command, endpoint or API shape | `major`       |
| New tool, command, endpoint or behaviour that stays backward compatible      | `minor`       |
| Fixes, prompt tweaks, docs, dependency bumps                                 | `patch`       |
| A prerelease or a specific number                                            | `X.Y.Z[-pre]` |

While the version is `0.y.z`, breaking changes may go in a `minor`. A literal request such as `npm version minor` already names the bump; use it. Otherwise read `git log $(git describe --tags --abbrev=0 --match 'v[0-9]*')..HEAD --oneline -- apps libs` to decide, and say which bump you chose and why.

## Run it

1. Be on `main`, up to date, with a clean tree and the tags fetched: `git switch main && git pull --rebase --tags`.
2. Preview: `scripts/bump_version.sh --dry-run <major|minor|patch|X.Y.Z>`.
3. Release: `scripts/bump_version.sh <bump>`. Add `--push` only when asked to push; it pushes the branch and the tag in one atomic push, so CI never sees the Release commit without its tag. The pushed tag runs `.github/workflows/release.yml`, which publishes its GitHub release, `.github/workflows/desktop-release.yml`, which builds Raven for macOS and Windows and Wren for macOS and, once the builds, audits and smokes pass, attaches the dmgs, the setup exe, the zips, the sources and one `SHA256SUMS` to that release and points the Raven cask in `maester-tv/homebrew-tap` at the new dmg, and `.github/workflows/device-release.yml`, which attaches the Android APKs of raven and Wren; a tag that never reaches origin gets none of them. The macOS builds fail fast when the tag is not `apps/raven/desktop/package.json`'s (or `apps/wren/wren-desktop/package.json`'s) version, which the script has just set.
4. Verify: `git show --stat HEAD` shows every `package.json` under `apps/` and `libs/`, `bun.lock`, each `apps/<product>/VERSION`, each `pyproject.toml` and its `uv.lock`, and nothing else; `git describe --exact-match HEAD` prints `vX.Y.Z`.

## What the script guarantees

- The current version is the latest `vX.Y.Z` tag reachable from HEAD, less any build number (`v0.5.3.4` is `0.5.3`); it refuses to run when there is none.
- Every tracked `apps/*/*/package.json` and `libs/*/*/package.json` gets the new top-level `version`, and its workspace entry in `bun.lock` follows, so `bun install --frozen-lockfile` still passes. A project whose version had drifted is pulled onto the shared version.
- Every `apps/<product>/VERSION` gets the new version (the sparrow smoke test reads it).
- Every `pyproject.toml` under `apps/` and `libs/` gets its first `version = "..."` line (the `[project]` table) updated, and the project's own entry in the `uv.lock` beside it. The sparrow image reads its version from that metadata, so `--version` and `/health` follow.
- `patch` on a prerelease (`1.2.0-rc.1`) releases it (`1.2.0`) rather than skipping to `1.2.1`.
- It refuses a dirty tree, an invalid version, a version that does not move forward by semver precedence, and a tag that already exists. Nothing is written when it refuses.
- `build` refuses a commit that already has a version tag, and a prerelease, which gets no builds.
- `build` skips a number whose tag sits on a commit HEAD does not contain, which a force push to `main` leaves behind: the rewritten merge counts to the same N, so it takes the next free one.
- It warns when the branch is not the remote's default branch.

## Undo before pushing

```bash
git tag -d vX.Y.Z && git reset --hard HEAD~1
```

After a push, do not delete or move the tag; release the next patch instead.
