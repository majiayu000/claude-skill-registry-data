---
name: dependabot-sweep
description: Daily merge or close of Dependabot PRs across the org's repos — merges trusted bumps (GitHub-owned actions, hassfest/HACS actions, the shared admin workflows in <org>/hq, Astral and oxc tooling) once CI is green, and closes bumps of dependencies inherited from Home Assistant or SignalK.
context: fork
agent: infra-lead
---

# Daily Dependabot sweep

The maintainer has given this process standing approval to merge and close the Dependabot PRs
described in `policies/dependabot_merges.md` (see "Issues and PRs" in `AGENTS.md`). Read it first, and leave
anything outside it open for the weekly `/pr-report`. Never merge a major version bump, trusted or not. Silence is the
expected outcome.

## Gather, per repo in `products.toml`

- Open PRs by `dependabot[bot]`: `gh api 'repos/<org>/<repo>/pulls?state=open&per_page=100'`.
- For each: `gh api repos/<org>/<repo>/pulls/<n>` (`head.sha`, `mergeable`,
  `mergeable_state`), `.../pulls/<n>/files` (changed files), and the PR body, which lists every
  dependency and its from/to version (grouped PRs list several).
- CI on the head commit: `gh api repos/<org>/<repo>/commits/<sha>/check-runs` and
  `.../commits/<sha>/status`.

## Classify each dependency in the PR

As trusted, inherited, raising a support floor or other, by `policies/dependabot_merges.md`. WebFetch the github.com
pages of the files it names for what Home Assistant and the test harness pin.

For one that raises a support floor, comment why, and check the repo's `dependabot.yml` has
`versioning-strategy: increase-if-necessary`; if not, add it in the same `dependabot.yml` PR as any `ignore` entries.

## Act

**Merge** a PR when it meets every condition under "Merging" in `policies/dependabot_merges.md`
(a check still pending → leave for tomorrow).

Leave majors open and file an hq issue (labels `prs` + area) per dependency, e.g. `homeassistant: decide on pytest 9
bumps (3 repos)`, listing its PRs with a one-line summary of the breaking changes from the release
notes, so the maintainer can decide. If one is already open for that dependency, add the new PRs and
post a flagged comment.

Merge with a squash, pinned to the head you checked:
`gh api -X PUT repos/<org>/<repo>/pulls/<n>/merge -f merge_method=squash -f sha=<sha>`.
If the PR is behind or conflicting (`mergeable_state` `dirty`/`behind`), comment
`@dependabot rebase` and leave it for tomorrow. Never use admin bypass.

**Close** a PR whose dependencies are all inherited. Comment first, e.g. "Closing: `zeroconf` is
pinned by Home Assistant, so we follow the platform's version rather than bumping it here.", then
`gh api -X PATCH repos/<org>/<repo>/pulls/<n> -f state=closed`. If the repo's
`.github/dependabot.yml` doesn't already `ignore` that dependency, add it in one PR per repo
(reuse an open one), so Dependabot stops raising it; if the same ignore belongs in the shared
template in `<org>/hq` (`admin/templates/`), say so in the PR.

**Not merged** despite the rules (CI failing for 2+ days, merge refused by branch protection):
file an hq issue for it (labels `prs` + area), e.g. `homeassistant: fix CI on supernotify#318
(ruff 0.15 bump)`, with the reason in a few words. A merge refused because branch protection
requires checks that no longer run is a settings fix: file or update an hq issue (labels
`github` + area) naming the stale check names.

## Output

Rewrite `hq-private/reports/dependabot/current.md` (see "Rolling reports" in `AGENTS.md`), short (see "Working rules" in `AGENTS.md`):

```
# Dependabot sweep YYYY-MM-DD
Merged N · closed M · waiting K · [hq#N](link)

| PR | Deps | Action | Why (only for closed or not merged) |
```

Nothing to do → a one-line report. Left-open "Other" PRs get a count only, not a table row.
