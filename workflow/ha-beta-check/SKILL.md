---
name: ha-beta-check
description: Daily check of the Home Assistant components' ha-beta issues (tests failing on the newest Home Assistant, beta included) — once one has had more than two red runs, fixes it in a PR or raises it with the maintainer.
context: fork
agent: architect
---

# Daily Home Assistant beta check

Carry out the process in `processes/daily.md` and the rules in
[Platform betas](../../../policies/hass-alignment.md#platform-betas): the one-off guard (act only after more than
two red runs), when a fix is a PR and when it's an hq issue. Silence is the expected outcome; most days there's
no open `ha-beta` issue anywhere.

## Gather

For each repo of a product on the `homeassistant` line in `products.toml` (its slug, unless it lists `repos`):

- Open `ha-beta` issues: `gh api 'repos/<org>/<repo>/issues?state=open&labels=ha-beta'`. The workflow keeps at
  most one open per repo.
- Its red-run count: the last comment carrying `<!-- ha-beta:red -->` says `Red run N`; with no such comment it's
  1 (the issue body). Comments: `gh api --paginate repos/<org>/<repo>/issues/<n>/comments`.
- Skip an issue with 2 red runs or fewer. Skip one already handled: an open PR in the repo whose body names the
  issue (`gh api 'repos/<org>/<repo>/pulls?state=open&per_page=100'`), or an open hq issue whose body links it
  (`gh api 'repos/<org>/hq-private/issues?state=open&labels=platform&per_page=100'`). If it's handled but a newer
  beta fails differently, add that to the existing PR or hq issue instead of starting another.

## Diagnose

- The failing run's log: the run URL is in the issue or its last red comment;
  `gh api repos/<org>/<repo>/actions/runs/<id>/jobs`, then `.../actions/jobs/<job_id>/logs`.
- What changed in Home Assistant: the beta's release notes and breaking changes
  (WebFetch `https://rc.home-assistant.io/blog/` and the `home-assistant/core` release page for the version), and
  the core PR that touched the failing API. Check `reference/hass_platform_changes.md` for a change already known.
- Same failure in several repos (a shared helper, a test-harness change): one cause, so one hq issue listing the
  repos, and one PR per repo.

## Act

- **Fix PR** when the cause is clear and the change works on every supported Home Assistant version (the floor in
  `hacs.json` up to the beta): branch from `main`, make the change, PR with `Fixes #<n>` and the evidence (failing
  test, the HA change behind it), review requested from the maintainer. The PR's own CI covers the locked and
  older versions; prove it on the beta by dispatching the workflow on the branch:
  `gh api -X POST repos/<org>/<repo>/actions/workflows/ha-beta.yml/dispatches -f ref=<branch> -f 'inputs[ha-version]=<version>'`
  (runs on branches never touch the issue). Link the run in the PR.
- **hq issue** (labels `platform` + `homeassistant`, assigned to the maintainer) when it needs a decision: a
  breaking change that drops support for older versions, a deprecation with more than one way out, or a Home
  Assistant bug to report upstream (draft the upstream report in the issue). Title with the deadline, the release
  day: `homeassistant: <repo> breaks on HA <version> (<cause>) by <first Wednesday>`.
- A failure that's ours but not about Home Assistant (a flaky test, an expired fixture): fix PR as above, saying so.
- Never comment on, label or close the `ha-beta` issue itself; the workflow closes it on the next green run.

## Report

No report file. If this run opened PRs or issues, say which in the routine's output; otherwise one line.
