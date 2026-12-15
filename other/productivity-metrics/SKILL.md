---
name: productivity-metrics
description: Use when the user wants delivery measured from the repo's real git/GitHub history — full reports or one casual question — "how productive is our team", PR cycle time, review wait, how often we release, "feels slower lately", DORA metrics, whether the codalio-blueprint skills changed delivery, or a breakdown of my own work. Writes one report across team, blueprint-impact and individual lenses. Not for OKRs without data, product analytics, single-PR review, line counts, or architecture reviews.
---

# Productivity Metrics

## Overview

Measure how a team actually delivers, whether the codalio-blueprint skills
changed that, and what one developer's own work looks like — from the
repository's real history, not from recollection or a survey. Three lenses run
over the same collected data, then get synthesized into one report.

The hard part is not computing numbers. It is keeping them honest: small
samples, bot activity, and metrics that reward the wrong behavior make a
confident-looking report wrong. Every number in the report must trace back to
the collected data, state its sample size, and state its time window.

**Announce at start:** "I'm using the productivity-metrics skill to measure delivery from your repository's history."

## Process Flow

1. **Scope.** Confirm the repository (the current one unless the user names
   another), the time window (default: last 90 days), and which lenses the
   user cares most about. Run all three regardless — a single lens without
   the others' context misleads — but weight the report toward what was asked.
2. **Collect.** Follow `references/collecting.md`. It says what to read
   from git and the GitHub CLI, read-only, and the exact rules that turn it
   into the collected data the lenses read:
   - merged PRs, each with cycle time, time to first review, size, files,
     reviews, conventional-commit type, bot flag and in-window flag;
   - releases, reverts and skill artifacts;
   - the invoking user;
   - a `summary`;
   - `control_charts`: weekly limits for merged PRs, cycle time, review wait
     and PR size, with any signals of real change.

   The GitHub CLI is used when it is signed in, and git history otherwise.
   Note the `source`: the git-only fallback has no PR open time, so cycle
   time and review latency aren't available. Say so in the report instead of
   estimating them. The `summary` numbers are the source of truth for
   headline figures. Compute anything extra from the PR list with the same
   rules (in-window, bots excluded).

   Accounts that look like one person are merged and listed in
   `identity_groups` with the evidence (`linked_by`). These are logins or
   emails whose commits share a git author name or email, after the repository's mailmap.
   Every PR and review carries a `person` field, so group by `person`, not
   `author`. A merge linked only by a short or common name is a guess:
   - state it in the report;
   - show the figures it changes;
   - quote the group's `suggested_mailmap` lines verbatim so the user can
     confirm it.

   If the user says a merge is wrong, collect again without merging
   identities.
3. **Run the three lenses** (see below).
4. **Synthesize.** Merge the lens outputs into the report template in
   `references/lenses.md`. Cross-reference where lenses touch: the impact
   lens's before/after comparison must use the team lens's metric
   definitions; the individual lens is read against the team baseline, not
   in isolation. Don't concatenate raw lens output.
5. **Write the report** to
   `docs/productivity/YYYY-MM-DD-<repo-slug>-productivity-report.md` in the
   user's project (create the folder if missing).
6. **Self-review.** Check every figure against the collected data. Check
   every metric names its window and sample size. Check every claim that
   something rose or fell has a `control_charts` signal behind it. Remove any sentence that
   ranks people or presents commit or line counts as productivity.
7. **User review gate.** Point the user to the file and ask them to review
   before treating it as final. Wait for their response.

## Running the Three Lenses

Each lens is independent — all three read the same collected data. Check once,
silently, before starting:

**Do you have a tool that dispatches an isolated agent/sub-task — with its own
context window, that you hand a prompt to and that returns a result — whatever
it is called in your environment?**

- **Yes → dispatch the three lenses as separate calls, issued together so
  they run concurrently.** Give each the collected data (or its file path),
  the user's question, and that lens's prompt from `references/lenses.md`,
  with an instruction to return only that lens's findings.
- **No → run all three yourself, one after another, in this conversation.**
  Finish one lens before starting the next. Don't skip a lens.
- **Either path produces the same three write-ups** before synthesis.

## Guardrails

- **No leaderboards.** The individual lens covers the invoking user by
  default. Cover someone else only when the user explicitly asks, and never
  rank or compare named people against each other — that turns a reflection
  tool into surveillance and makes the numbers get gamed. This covers
  reviewers too: describe review wait as a property of the process ("reviewed
  PRs waited 5.8 days for a first review"), not as a named person being the
  bottleneck.
- **Stay inside the repository's history.** Don't read local agent session
  history, editor data, or other private files to infer skill use — only
  committed evidence counts.
- **Activity is not productivity.** Commits, lines changed, and PR counts are
  context, never a verdict. Pair any volume figure with a flow or quality
  figure (cycle time, review latency, change-failure proxy).
- **Correlation is not causation.** The impact lens compares periods; it
  cannot prove a skill caused a change. Say so, and say how small the sample is.
- **Exclude bots and release automation** from delivery figures, using the
  bot rule in `references/collecting.md`. It covers automated reviewers too,
  which are also left out of review latency. Mention how many were excluded.
- **Say when history is cut off.** If `history_truncated` is true, the
  oldest PRs are missing, so the impact lens's "before" period is incomplete.
- **Noise is not a trend.** Every week differs from the last, so a number
  going up or down proves nothing by itself. Call something a change only
  when `control_charts` shows a signal for it, and name the rule that fired
  (a week outside the limits, eight or more weeks in a row on one side of
  the average, or three of four weeks near one limit). With no signal,
  say no change was detected, and that this is inconclusive, not proof
  that nothing changed: the rules only catch large or lasting shifts, so a
  real change can pass without a signal. Compute the limits exactly as
  `references/collecting.md` says, and show them in the report's appendix.
  Never adjust or estimate them. `not_enough_prs` (for
  all charts) and `not_enough_weeks` (for one chart) mean no data: make no
  trend claim, either way.
- **"Not enough data" is a valid finding.** Under ~10 PRs in a window, report
  the raw values and skip percentiles and trend claims.

## Lenses and Report Template

See `references/lenses.md`: Team Delivery, Blueprint Impact, Individual
Developer, and the final report template. See `references/collecting.md` for
the commands and the rules behind every figure.
