---
name: release
description: Use when releasing a new version — starting a version, bumping the version or build number, writing release notes, What's New or TestFlight What to Test, cutting a release branch, shipping a hotfix or patch, tagging a release, or publishing a GitHub or GitLab release. For apps on the App Store, also covers the store listing, submitting for App Review, resubmitting after a rejection, expedited review, and manual, scheduled or phased release.
license: MIT
compatibility: Requires git. App Store releases need an app on App Store Connect built with Xcode Cloud, and use the asc CLI when it is installed.
allowed-tools: Read Glob Grep Edit Write Bash(git status *) Bash(git log *) Bash(git diff *) Bash(git tag --list *) Bash(git branch --list *)
metadata:
  short-description: Release every version the same way.
  title: Release a new version
  goal: ship-code-safely
  audience: developers, founders
  illustration: a desk with a navy potted plant and a short ramp, three parcels of rising height lined up at its foot and the tallest rolling up the ramp towards a plain flag on a pole, all in bold solid navy shapes. The flag is the cobalt accent.
---

## The Release

Every version moves through the same steps, whatever the project ships to. Only the **Ship** step differs by project type.

| Step | Where | What happens |
|------|-------|--------------|
| **Start** | `main` | One commit raises the version and adds what changes once per version |
| **Build up** | `main` | Each user-facing change adds its line to the notes in the same commit |
| **Ship** | Depends on the type | The version goes out from a tested build of `main` |
| **Record** | git and the forge | Tag the shipped commit, publish the forge release with the notes |
| **Patch** | `release/X.Y` | Fixes for `X.Y.Z`, shipped the same way, then merged back into `main` |

## Project Type

Detect how the project ships, then load its reference for the Ship step and for where the version and notes live:

| Project | Signs | Reference |
|---------|-------|-----------|
| App on the App Store | `.xcodeproj` or `.xcworkspace`, an app record in App Store Connect | [references/app-store.md](references/app-store.md), with [references/asc.md](references/asc.md) for the `asc` CLI |

For any other project, apply the shared rules below and ask the user how it ships; do not guess a registry or store.

## Mode Detection

- **Set up**: the project has no release process yet, or a different one. Adopt [The Release](#the-release) ([Set Up](#set-up)).
- **Start a version**: the user asks to begin the next version. Follow [rules/version-numbers.md](rules/version-numbers.md).
- **Note a change**: a commit is about to land that users would notice. Add its notes line in the same commit ([rules/release-notes.md](rules/release-notes.md)). This often comes up in the middle of other work.
- **Ship**: a version is ready. Follow the project type's reference.
- **Patch**: a fix must ship before the next version. Follow [rules/release-branches.md](rules/release-branches.md).
- **Audit**: the user asks whether the process is followed. Check every rule and the reference, and report.

When the ask is unclear, report where the current version stands, in git and wherever it ships, and name the next step.

## Changing Things

The skill edits the repository itself: the version, the notes, the docs on how the project releases. Anything that leaves the repository — pushing a tag, publishing a forge release, sending a version to a store or registry, releasing it to users — happens only after the user confirms the exact action. A shipped version cannot be taken back; the only way back is a new version.

## Set Up

1. **Read the project**: where the version and build number are set, the latest tag, the release branches, and any notes, changelog or release tooling already there.
2. **Read where it ships**, through the reference: the live version, the one in progress, and the latest builds.
3. **Move the version** to one place, in three numbers ([rules/version-numbers.md](rules/version-numbers.md)).
4. **Give the notes one source** ([rules/release-notes.md](rules/release-notes.md)), where the reference says users read them.
5. **Write the process down** in the project's docs, with the steps from [The Release](#the-release), so the next person follows it without this skill.
6. **Name what it replaces**, such as a second notes file or another release tool, and remove it once the user agrees.

## Audit

Compare the version settings, the notes, the tags, the release branches and what has shipped against every rule and the reference. Report each finding as `path:line` or the store or registry field — what is wrong → the fix, grouped by impact, and close with the count per impact. Notes that differ between their source and where they are published are always a finding.

## Rules

| Rule | Impact | File |
|------|--------|------|
| Version numbers | HIGH | [rules/version-numbers.md](rules/version-numbers.md) |
| Release notes | HIGH | [rules/release-notes.md](rules/release-notes.md) |
| Release branches | MEDIUM | [rules/release-branches.md](rules/release-branches.md) |
| Tags and forge releases | MEDIUM | [rules/tags.md](rules/tags.md) |
