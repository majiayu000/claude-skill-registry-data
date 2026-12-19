---
name: xcode-cloud
description: Use when setting up, simplifying, or auditing Xcode Cloud workflows, writing ci_scripts, adding TestFlight What to Test notes, or fixing a failed Xcode Cloud build. Plans a minimal workflow set — archive from main, fixes from release branches, optional pull request tests — for apps on Apple platforms.
license: MIT
compatibility: Requires an Xcode project or workspace built with Xcode Cloud on an Apple Developer Program team. Workflows live in App Store Connect, so the skill plans their settings for the user to apply in Xcode or App Store Connect, or through an App Store Connect API tool when one is available.
allowed-tools: Read Glob Grep Edit Write Bash(git status *) Bash(git ls-files *) Bash(chmod +x *ci_scripts/*)
metadata:
  short-description: Plan simple Xcode Cloud workflows.
  title: Set up Xcode Cloud builds
  goal: ship-code-safely
  audience: developers
  illustration: a small cloud-shaped workshop on a desk beside a navy potted plant, a short conveyor carrying sealed phone-shaped parcels out of its door towards a mailbox, all in bold solid navy shapes. The mailbox is the cobalt accent.
---

## The Shape

Keep Xcode Cloud small: two workflows every app has, and a third the user opts into. Fewer workflows mean fewer settings to drift apart, and every build from `main` is one you could ship.

| Workflow | Starts on | Does | When |
|----------|-----------|------|------|
| **Main → App Store Connect** | Push to `main` | Archives for TestFlight and App Store; sends to internal testers | Always |
| **Release Fix → App Store Connect** | Push to `release/*` | Same archive as Main, for a fix cut from a release branch | Always |
| **Pull Request → Tests** | Pull requests into `main` | Runs the unit tests | Asked at setup |

[rules/workflow-set.md](rules/workflow-set.md) explains each one, the names and descriptions, and when a project needs something different.

## Mode Detection

- **Set up**: no Xcode Cloud yet, or the user asks to create or simplify workflows. Plan the set above.
- **Audit**: workflows exist and the user asks to review them. Compare them against every rule below and report.
- **Fix a build**: a build failed. Follow [rules/failed-builds.md](rules/failed-builds.md).

When the ask is unclear, audit and report first.

## Where Things Live

Workflows are stored in App Store Connect, not in the repository: the skill cannot edit them as files.

- **Workflow settings**: give the user the exact settings to apply in Xcode (Report navigator → Cloud → Manage Workflows) or in App Store Connect's Xcode Cloud tab. If the session has a tool that reads or changes workflows through the App Store Connect API, read with it freely, but change, start or delete a workflow only after the user confirms the exact change: builds use the team's compute hours, and a deleted workflow loses its history.
- **Repository files**: the skill writes these itself — `ci_scripts/` next to the project or workspace, `TestFlight/WhatToTest.<locale>.txt` when testers need notes on every build, `.gitignore` entries for generated secrets, and the project's docs on how it builds.

## Set Up

1. **Find the project**: the `.xcodeproj` or `.xcworkspace` path, its shared scheme, the platforms it archives, and whether the repository holds other apps (a monorepo).
2. **Ask the user**, in one go:
   - Add **Pull Request → Tests**? Recommend it once the app is live on the App Store; before that, most changes go straight to `main`.
   - Send **Main** builds to **external testers** too? This adds Beta App Review and needs clean builds ([rules/deployment-preparation.md](rules/deployment-preparation.md)).
   - Does the build need **secrets** (API keys, tokens)? Only then write a script ([rules/build-scripts.md](rules/build-scripts.md)).
3. **Plan each workflow** with every rule below, and hand the user the settings as a short list per workflow.
4. **Write the repository files** the plan needs, and record the workflows in the project's docs, so the next person does not have to open App Store Connect to learn how the app builds.
5. **Delete the old workflows** the plan replaces, once the user agrees.

## Audit

Read each workflow's start conditions, actions, Deployment Preparation, environment and post-actions, plus `ci_scripts/` and the docs that describe the workflows. Report each finding as workflow or `path:line` — what is wrong → the fix, grouped by impact, and close with the count per impact. Flag docs that no longer match the workflows.

## Rules

| Rule | Impact | File |
|------|--------|------|
| Workflow set | HIGH | [rules/workflow-set.md](rules/workflow-set.md) |
| Deployment preparation | HIGH | [rules/deployment-preparation.md](rules/deployment-preparation.md) |
| Start conditions | MEDIUM | [rules/start-conditions.md](rules/start-conditions.md) |
| Build scripts | MEDIUM | [rules/build-scripts.md](rules/build-scripts.md) |
| Tests | MEDIUM | [rules/tests.md](rules/tests.md) |
| Failed builds | MEDIUM | [rules/failed-builds.md](rules/failed-builds.md) |
| Environment | LOW | [rules/environment.md](rules/environment.md) |
