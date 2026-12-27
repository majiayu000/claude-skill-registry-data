---
name: git-livraison
description: Prepare a clean release with Git - status check, logical commits in Conventional Commits format, branch, pull request, changelog and version - without pushing or merging without agreement. Use at the end of a task.
---

# Git and release

## Goal
A readable history and a verified release, with no unauthorised remote action.

## Before committing
1. `git status` and `git diff`: only the intended changes; no generated file, unexpected binary, `.env`, key or database dump.
2. Lint, types, tests and build pass; results noted.
3. Security gate: `node .kit/kit.mjs gate`. If it blocks, the release stops.

## Commits
Conventional Commits format:
```
type(scope): imperative summary, 72 characters maximum

Why this change, what it changes for the user,
and any deployment precaution.

Refs: #123
```
Types: `feat`, `fix`, `docs`, `refactor`, `test`, `perf`, `build`, `ci`, `chore`, `security`. Add `!` and `BREAKING CHANGE:` for a breaking change.
One commit = one coherent goal that compiles and passes the tests.

## Branches and pull requests
- Branch named `type/short-topic` (`feat/order-cancellation`).
- PR description: context, changes, screenshots, how to test, risks, migration, rollback, checklist (tests, docs, security).
- Small, focused pull requests preferably.

## Version and changelog
- SemVer: MAJOR (breaking), MINOR (feature), PATCH.
- `CHANGELOG.md` in Keep a Changelog format, with an `[Unreleased]` section filled in as you go.

## Actions requiring explicit agreement
`git push`, `git push --force` (discouraged), merge, creating a tag or release, publishing a package, deploying. The kit's hook refuses `git push --force` and applies the security gate before any `git push`.

## Rules
Never rewrite a history that has already been shared. Do not bypass hooks (`--no-verify`) without agreement.
