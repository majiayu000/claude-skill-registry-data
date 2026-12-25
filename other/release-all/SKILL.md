---
name: release-all
description: Prepare and run one release train for Flowplan – server, desktop app and iPhone/Android app together. Checks what changed in each since its last release, proposes version numbers, waits for the maintainer's OK, then releases each product with its own skill and workflow and drafts the announcements. Use when the user types /release-all or asks to "alles releasen", "Release für Server, Desktop und App".
---

# /release-all – one release train for server, desktop and app

The maintainer is Yannic Schuller. Talk to him in **German**. Nothing is published before he
confirms the plan in step 2 (`.claude/rules.md`).

## 1. Look (read only)

For each product, in parallel:

| Product | Repo | Last release | Changes since |
|---|---|---|---|
| Server | `/home/user/flowplan` | newest `vX.Y.Z` tag (remote) | `git log <tag>..origin/main --no-merges`, `release-notes/unreleased/*.json` |
| Desktop | `/home/user/flowplan-desktop` | newest non-pre-release tag | `git log`, `release-notes/<next>.json`, open betas (`vX.Y.Z-beta.N`) |
| App | `/home/user/flowplan-app` | newest `v` tag; is it live in the App Store? | `git log`, `store/app-store/*/release_notes.txt` |

Also check per repo: `main` green (required checks on the head commit), no open PR that the
release should wait for, release notes present and not stale.

## 2. Propose and ask

One `AskUserQuestion` round (max 4 questions):
- per product with changes: the proposed version (patch by default; minor when the notes have
  `features` worth it or a beta line like `1.5.0-beta.N` exists), "(Recommended)" first, plus
  "nicht jetzt". Products without user-facing changes: say so, don't offer a release.
- the order: server first (desktop and app features often need the new server), then desktop,
  then app.

## 3. Release, in that order

- **Server** → follow `.claude/skills/release/SKILL.md` with the chosen bump.
- **Desktop** → `flowplan-desktop` `release.yml` (`bump`, `beta: false`); watch the run; GitHub's
  macOS runners sometimes aren't acquired – the infra-retry workflow re-runs once, else rebuild
  with `rebuild: <version>`.
- **App** → follow `.claude/skills/app-release/SKILL.md` (release notes in all store languages,
  `release.yml` with a new build number, then `ios-setup.yml` with `submit: true`).

After each: check the published release (tag, assets, notes), then continue with the next.

## 4. Afterwards

- Issues waiting for these releases (`status: awaiting release`): short English note "released in
  …" and `status: done` (close), hosted users pointed to app.flowplan.org, not `:beta`.
- Desktop issues closed with the release.
- Offer `/announce` for each product (English for Discord; betas are never announced).
- Report in German: versions and links, main changes per product, run results, what Yannic does
  by hand (e.g. App Store review questions, Coolify pulling `:latest`).
