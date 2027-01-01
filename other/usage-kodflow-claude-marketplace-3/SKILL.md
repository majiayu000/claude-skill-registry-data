---
name: usage
description: 'Price this machine''s past Claude Code sessions from their transcripts: per
  week, main thread versus subagents, model and effort, expired caches, costliest windows.
  Local only. Use when a week felt expensive and nobody can say why, before or after changing
  the default model or effort, to size what subagents actually cost, or to find the sessions
  that keep reloading an expired cache. Local workstation only — never in CI.'
metadata:
  short-description: 'Price this machine''s past Claude Code sessions from their transcripts:
    per week'
  generated-from: plugins/*/skills/usage
  argument-hint: '[--since YYYY-MM-DD] [--until YYYY-MM-DD] [--project FRAGMENT] [--json]'
---
> Paths below are rooted at `${CODEX_HOME:-$HOME/.codex}/plugins/cache/kodflow/kodflow-devops/0.0.0-rebc7b72a1977`, where Codex installs this plugin. If that directory is missing, the plugin root is the directory two levels above this SKILL.md.


# /usage — what the sessions cost

Claude Code's own /usage shows plan limits and this session; this one prices past weeks from the transcripts.

the arguments

Claude Code writes every response it receives to `~/.claude/projects`, token
counts included. This skill prices those counts and aggregates them. It is
arithmetic over local files: no API key, no request, no upload, no account
needed — and nothing it prints came from anywhere but this disk.

```bash
python3 "${CODEX_HOME:-$HOME/.codex}/plugins/cache/kodflow/kodflow-devops/0.0.0-rebc7b72a1977"/skills/usage/scripts/usage_report.py
```

Pass `--since <Monday four weeks ago>` when the question is about recent weeks.

Options: `--since YYYY-MM-DD`, `--until YYYY-MM-DD` (inclusive), `--project
FRAGMENT` (substring of the project directory name), `--json`, and `--projects
DIR` when the transcripts are not in the default place. `CLAUDE_CONFIG_DIR` is
honoured.

## Where its output may go

**Never run this in CI, and never paste its output anywhere public.**

The report names session ids and project directory names, and a project
directory name is the working directory with the slashes swapped — it carries
the client, the repository and the branch of everything worked on. That is the
point locally: it is what makes a spike attributable to an afternoon. It is
also why the output belongs in a terminal and not in a PR comment, an issue, a
Slack channel or a CI log.

In CI it is worse than indiscreet: a runner has no transcripts, so the run
proves nothing, and the one place it would find some is a workstation image
that should not be reading them.

Aggregates only. The script reads the usage counters and the timestamps; it
never reports what was in a message.

## What the numbers mean

**List price, not an invoice.** Every figure is what the observed tokens would
cost at the public per-token rates, so it is an order of magnitude and a
comparison between weeks, not a bill. A subscription, a discount, a partner
endpoint (Bedrock, Vertex) or a free tier all make the real number different.

**The four columns.** Cache read is usually the largest and should be: it is
the discount working. Cache *write* growing faster than cache read is the
signal to look at — something is invalidating the prefix.

**Model and effort drift.** Flagged when a second `(model, effort)` pair carries
at least 10% of the main thread's cost in a week, or when a subagent pair
worth at least 1% of the week's subagent cost is outside `_shared/tier-table.tsv`
(its `exempt`, `fork` and `mode` rows are never a drift). Several pairs across subagents is the policy
working. A main-thread drift is rarely deliberate: a model pinned in one skill,
an effort raised for one task and left there.

**Re-primes.** A main-thread request that rewrites more than half its own
context after more than an hour of silence in the same session. That is a
session resumed once its cache had expired: the entire context is billed as a
write, at 1.25x or 2x input, to buy back what a read would have cost: 0.1x input on
Haiku 5.5 and on older models, 0.05x on Opus and Sonnet 5.5 and 5.6, 0.025x on
Fable 5.1 and 5.2.
A handful per week is normal. A column of them means sessions are being left
open and returned to, and starting fresh would have been cheaper.

**Context bands.** Main-thread requests under 150k tokens, 150k–400k, and over
400k, with the cost each band carries. A small band carrying most of the cost
is the case for compacting earlier.

**Five-hour windows.** A fixed grid aligned to the epoch, not a window per
session, so that sessions running at the same time land in the same bucket —
which is what makes the parallel-session count mean anything. The ten most
expensive windows, with how many sessions were active in each.

**Dispatches.** Agent calls per week, and where model and effort came from: the
call, the agent definition, or unresolved. Unresolved is the figure to reduce.

**Tier judge.** What the hooks' policy would have refused. `would_refuse`
rising means briefs ignore the tier table.

**Workflow runs.** The ten costliest, with model and effort per phase.

**Sequential repetitions.** The same agent type and description started again
after the first one ended: a prompt to look, not proof of rework.

**Re-primes total and rtk.** After the windows, one line sums the re-prime cost over
the whole range, and one reports the tokens rtk saved (`rtk gain --all --format json`,
filtered to `--since/--until` by day). If rtk is absent or fails, that line says so and
the exit code stays 0.

## Reading it back to the user

Lead with the week total and the split. Name the one thing that would change
it — usually drift, re-primes, or a subagent type nobody expected to be
expensive — and say what it would save when the report gives that figure. Do not narrate every line; the table is
already on their screen.

## From figure to action

- Re-primes are a visible share of the week: finish the session or `/clear` before a break; start fresh rather than resume a large one.
- The `>400k` band carries most of the main-thread cost: compact earlier, move reading to subagents.
- One agent type leads the subagent cost: read its runs; lower its tier in the tier table only after a week kept as a baseline.
- Cache write grows faster than cache read: something changes the prefix, such as a model or effort switch, or tools or plugins changed mid-session.
- Unresolved model on dispatches: pass model and effort on the call.
- Large skill or instruction cost: `/skill-doctor`.

Give the saving as the report's own figure, never an estimate. When the report gives none, say that the saving is not known.

If the report prints `UNKNOWN MODEL IDS`, say so first: those requests are
counted in tokens and priced at zero, so every total under it is an
understatement until that model gets a price row. The same holds for transcripts
that `could not be read`.

## Keeping the prices honest

The price table is at the top of `skills/usage/scripts/usage_report.py`, one row per model
id, each carrying the date it was verified. Prices move and models are
released; a row whose date is older than the model it prices is wrong. Re-check
it against the current published rates before trusting a total, and update the
date when you do. The report prints the oldest of these dates among the models it
priced, and asks for a re-check after 60 days.

## Tests

`tests/run-tests.sh` runs the assertions, on synthetic transcripts written into
a temporary directory. It never reads real sessions.
