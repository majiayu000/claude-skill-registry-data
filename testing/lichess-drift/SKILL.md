---
name: lichess-drift
description: Check what Lichess changed in its markup since the last review (lila's source against our selectors), fix what it breaks before users see it, then mark it reviewed. Use when the user asks whether Lichess broke something, for a weekly check, or when a page loses its look after a Lichess release.
---

Lichess renames classes, rotates the game's move list tags, wraps boxes in new
ones, and our rules miss them silently. `pnpm lichess:drift` holds our selectors
against lila's `master`, a few days ahead of lichess.org, so a change shows
before a page breaks. lila is cloned beside the main checkout (`../lila`);
`--lila <dir>` points elsewhere. A daily workflow (`.github/workflows/lichess-drift.yml`)
runs the same check and keeps an issue labeled `lichess-drift` open while there is
something to review: its body is the report, and it closes itself on the first clean
run after the review is marked.

## 1. Run it

`pnpm lichess:drift` fetches lila, then reports two things:

- **Names gone from lila.** Each class, id or Lichess tag our selectors use
  that lila's sources no longer hold, with our files that use it and lila's
  commit that removed it. The command fails on any.
- **Commits to review.** lila's commits since the one marked reviewed
  (`scripts/lichess-drift.json`) whose changed lines hold one of our names, or
  a name of the same BEM block. That's how a structure change shows (a box
  wrapped in another, a part moved), which no vanished name says.

## 2. Fix each name gone

Read lila's commit (`git -C <lila> show <sha>`) to find what replaced it.

- **Renamed or rotated.** Put the new name first and keep the old one beside
  it (`:is(new, old)`), so tabs on Lichess's former release keep working. Add
  the old name to `allowed` in `scripts/lichess-drift.json`, with the commit
  and "drop it in <month two months on>".
  The game move list's tags are also in `ROUND_TAGS` (`#shared/lichess-dom/round-tags.ts`):
  new names first there too. Users have the list styled meanwhile
  (`content/round-tags` heals it), but the first game page after a rename
  draws it unstyled for a moment.
- **Gone with nothing in its place.** Drop the rule: it's dead.
- **Not lila's.** A name from a package lila bundles (multiple-select,
  flatpickr, lichess-pgn-viewer) or one lila builds from a prefix the check
  can't see goes in `allowed` with that reason.

Also drop the `allowed` entries whose date has passed, with their old names.

## 3. Review each commit listed

For each, read its diff against our rules for the names it shows. Most only
restyle Lichess's own look and need nothing. A commit that moves, wraps or
adds markup we style gets checked live: build into a folder of its own
(`pnpm build --out /tmp/<name>`), then a one-off Playwright check of the page
(`AGENTS.md`'s "Testing on lichess.org") at the viewports there, with
screenshots looked at. lila's `master` may run ahead of lichess.org: if the
page doesn't show the change yet, read it from lila's source and fix it so
both markups work.

## 4. Fix, then mark

Each break goes the `/issue` way: a GitHub issue, a draft the user sees, then
tests and a ship. Once every listed commit has been looked at, run
`pnpm lichess:drift --mark` and commit `scripts/lichess-drift.json` with the
fixes (or alone, when nothing needed one). Once that's on `main`, the next daily
run closes the `lichess-drift` issue; reference it in the commit (`Refs #<n>`), not
`Fixes`, as the run closes it. Tell the user what changed on
Lichess's side, what broke, and what you fixed.
