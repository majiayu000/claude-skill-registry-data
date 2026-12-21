---
name: release
description: Prepare and carry out a release with a version, changelog, go or no-go checks, staged rollout, verification and a tested way back. Use only when the user asks to release, deploy, publish or roll back.
disable-model-invocation: true
metadata:
  stage: operate
---

# Release

Preparing is safe. Tagging, publishing and deploying are not. Each needs the user's yes in this
session, with the target named.

## 1. Prepare

- Find how this project releases: scripts, workflows, docs, the last tag. Use that way.
- List what changed since the last release, from commits and pull requests.
- Choose the version. With semantic versioning: breaking is major, new is minor, fix is patch.
- Write the changelog for users: added, changed, fixed, removed, and what they must do.
- Name the rollback: the exact command or steps, how long it takes, and what it cannot undo.

## 2. Go or no-go

- Checks are green on the exact commit that ships.
- The built artifact was started and its main path works (`drive-app`). Test the artifact, not
  the source.
- Migrations are compatible with the version now running (`db-migrations`).
- New settings and secrets exist in the target environment.
- Errors and key numbers are visible (`observability`).
- No open blocker. Someone is available to watch.

Show this list with evidence. Any "no" goes to the user.

## 3. Ship

Staging first, then a small share of users or one machine where possible, then everyone. One
release at a time. Confirm account, project and environment right before each command.

## 4. Verify

Check the live version number, the main user path, the error rate and the key numbers against
before. "The deploy command succeeded" is not verification.

## 5. Roll back

Agree on the trigger beforehand, such as a broken main path or a doubled error rate. When it
fires, recommend the rollback first and look for the cause afterwards.

Desktop and mobile apps cannot be recalled. Check signing, the updater and the upgrade from the
previous version, and stage the rollout.

## Output

Version, commit, what shipped, evidence that it works, and the rollback command.
