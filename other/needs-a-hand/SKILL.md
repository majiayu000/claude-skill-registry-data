---
name: needs-a-hand
description: Triage everything on this machine that needs a hand — failed or stale jobs, hook errors, state-repo rescue branches, clone backups, failing workflows and security alert counts. Fixes what is toil through a two-way door, cards the rest once per cause, and ends with a digest. Use on "/needs-a-hand", "what needs a hand", "triage the warnings"; a scheduled task may run it daily. Not for pruning cards (/sweep) or writing one by hand (/card-write).
---

# Triage what needs a hand

Errors and warnings land where nobody reads them. `needs-a-hand` gathers them
into one list; this skill works the list down so each item ends fixed, carded,
or waiting on the user, never just seen again tomorrow. Any session runs it on
request; a scheduled task may run it daily, unattended. Either way, ask nothing
mid-run: every call below is either inside the fix boundary or a card.

## The daily run starts small

Most days nothing is new, so the daily task runs on Haiku, and a run on Haiku
does only the first pass: §1, then §4's card lookup for each item. When every
item already has a card, it writes the digest, each row "carded" or "waiting on
the user" with the card's link, and stops. Anything new goes to one Opus
sub-agent, given the new items' lines from the JSON and briefed
`Model: opus · Effort: medium`; it works them through §2 to §4 and returns
digest rows, and Haiku writes one digest from both. A run on any other model,
that sub-agent aside, does every step itself.

## 1. Read the list

```sh
~/.claude/bin/needs-a-hand --github --json
```

GitHub's half of the list is the same from every machine, so one host reads it
and the rest read only their own. With the argument `local`, drop `--github`.

Each item has `id`, `source`, `text`, `first_seen`, `age_days`, and `url` where
one helps. Lines from one job that share an error arrive as one item with a
count; the other lines are in `~/.local/state/jobs/<job>.log`. A job's line has
`ids` too: every id that names it. Exit 0 means an empty list: say so in one
line and stop. Exit 2 means the tool broke: that is the digest's first row,
still broken.

## 2. Sort each item by kind

- **Toil** — how to make it right is clear and belongs to an agent: a job that
  fails on a bug in its own script, a rescue branch that merges cleanly, a
  workflow that failed once on a flake.

- **Judgment** — whose edit is this, is this work wanted, how severe is a
  security alert, anything about people, money or direction. A clone's
  uncommitted hand edits, an alert of any kind, a repo the list names but this
  machine has no clone of: judgment.

- **A refusal** (the `refusals` items) is neither, and never fixed: nothing here
  retries, rewords or routes around one. The day's count is a digest row,
  outcome **recorded**; the weekly digest item is one `human-click` card holding
  `refusal-digest`'s paste.

Group items by cause before acting: ten lines from one job that all say a clone
is behind are one cause.

## 3. Fix toil only through a two-way door

A fix here is a change whose undo is one command, that deletes nothing and
overwrites no uncommitted work. For example:

- merging a state-repo `rescue/*` branch into main when it merges cleanly (undo:
  `git revert -m 1 <merge>`; the branch stays);
- re-running a failed scheduled workflow once (`gh run rerun <id>`);
- fast-forwarding a clone whose only changes are regenerated, tracked outputs,
  after saving them:
  `git update-ref refs/clone-sync/<stamp> $(git stash create)` (`stash create`
  saves no untracked file, so a clone with one is not this case).

Never: delete a branch, ref, stash or directory; force anything; touch a clone
with hand edits; dismiss an alert; merge a PR past `~/.claude/rules/code.md`,
"PR ownership" (`~/.claude/bin/prt queue <ref> --merge` queues a finished one or
says why not). Anything past the boundary is a card, however obvious the fix
looks.

Check a fix the way the list does: rerun `needs-a-hand` (no `--github` unless
the fix was on GitHub) and see the item gone.

## 4. Card the rest, once per cause

Route through `/card-write`: toil that needs a full session goes to the agent
queue (owner `agent`); judgment goes to the user's decisions (owner
`human-ruling`). One card per cause, not per symptom; its brief names the item
ids it covers as `needs-a-hand:<id>`, every one of `ids` where the item has
them.

Before writing one, look for a card already covering it, once for `id` and once
for each of `ids`; a hit on any of them covers the item:

```sh
~/.claude/bin/work-item list | grep -F 'needs-a-hand:<id>'
```

That lists open cards. A finished one covers nothing, since the fault is back or
its fix did not hold: write a new card that links it (`list --all` finds it).
The exception is a card the user closed as not planned (`reason=not-planned`),
or a `human-ruling` card whose `done` evidence is the user's word to leave it;
that choice still covers the item.

Also read the board for the same cause in other words. A hit gets no second
card; it is "carded" in the digest, with that card's link. A security alert's
card lives in the state repo and carries counts only: no package, path, rule or
secret type.

## 5. Digest

The final message is one table, oldest first, with anything older than 7 days at
the top:

| age | item | outcome | where |
| -- | -- | -- | -- |
| 35 d | state repo: 7 rescue branches | carded | card link |
| 7 d | job prune-scratch failed (exit 1) | fixed | commit or PR link |
| 1 d | github owner/repo: open security alerts: 2 dependabot | waiting on the user | card link |

Outcomes: **fixed**, **carded**, **waiting on the user** (a card already sat
with them), **recorded** (a refusal, counted and left), **still broken** (no fix
inside the boundary and no card written, with why). Nothing else after the
table.
