---
name: wrapup
disable-model-invocation: true
description: Deprecated; the user's own, typed by the user only. A curia sitting closes with /lastword. Close a session logged by request — write the narrative log to the state repo and list the issues the session opened or labelled. The agent cannot invoke it. A plain hand-off is the user's /handoff, not this.
---

# Wrapping up

The Stop hook (`stop-continuity.sh`) already writes the session record, the
typed decision log and an auto-checkpoint, then commits and pushes the state
repo — every Stop, unprompted. Don't redo any of that by hand and don't wait to
be asked. This skill covers what only you can write: what the session meant,
what is still open, and how the next one starts.

## 0. Should this session wrap up at all

Check first, every time. A wrap-up costs a log and a prompt, and it was being
paid every session — including sessions whose work already had a home, where all
it produced was a second copy of what GitHub held.

Read the verdict line at the top of this session's auto-checkpoint
(`state/global/log/auto/<first two of id>/<date>-<repo>-<id>.md`, written by the
Stop hook):

- **`archivable`** — the branch has a PR or a pointer, the worktree is clean,
  nothing is unpushed, this session's state committed (pushed too, in the cloud)
  — **and** every open loop has a home (an issue, a PR or a card): say so in one
  line, name where the work lives, and **stop**. No log, no hand-off prompt.
  Archivable means archive; it does not mean silent: if a next session should
  continue there, write the five-line block (spec in step 2b) with `link` =
  where the work lives and `next` = the one thing that session does there first.
  There is no step-2 prompt on this path to derive from, and none is needed.
- **`not archivable: <reasons>`**, or a loop with no home: continue below. The
  reasons name what to fix; fixing them is usually cheaper than the wrap-up and
  sometimes turns it into an archive.

If the session's only remaining need is "the next session should start here",
that is `/handoff`, not a wrap-up.

## 1. Narrative log

Write `log/YYYY-MM-DD-<slug>.md` under the state directory (the state repo's
`state/global/`). The auto-checkpoint records what happened; only you can record
what it meant and what should happen next. The machine one is evidence, not a
substitute. Put in it:

- what was decided, and why — as a link to where each decision landed (the Q-nn
  footnote, the ADR, the `docs/decisions.md` line, the closed issue, the PR),
  including calls that reversed or narrowed an earlier one. The log holds the
  link, not a copy;
- what was tried and abandoned, so the next session doesn't retry it;
- what comes next: the hand-off prompt from step 2, verbatim;
- `## For next time`: the questions and threads this session opened and did not
  close, one line each. This list is the only place a closing message may point
  at (step 5); anything not on it is not carried;
- stamp the memos that argued a question when it's ruled — a dated one-line
  annotation under the memo's H1 naming what settled it, per `/reconcile`'s
  convention. Bodies stay as evidence, never reworded;
- observations worth keeping. They go here, silently — never as an aside in
  chat.

## 2. Hand-off prompt

**Look for the home first.** Before writing anything, find the PR or issue that
already carries this work — the PR on the branch, the issue the session was
working, the card that pointed at it. If there is one:

- the hand-off is one line, `continue <link>`, and nothing else. A fresh prompt
  restating what the PR body and the issue already say is a second copy of both,
  and the copies drift;
- what the session *learned* — what was tried and abandoned, what the next
  reader would otherwise redo — goes as a **comment on that PR or issue**, where
  the person who picks it up is already looking. Not in a prompt they would have
  to be handed separately.

A fresh prompt is for work with **no home**: nothing on GitHub carries it. If
that is the case, ask why not first — a pointer card or an issue is usually the
right artefact, and then the hand-off is `continue <link>` again.

When you do write one, it must:

- be **ready to paste** — no "as discussed", no context the reader has to
  supply;
- name the **branch, PR, file, card, etc.** it acts on;
- carry **links, not state adjectives** — `#42`, not "PR #42 (merged, CI
  green)". State is read live at the other end; written down it is stale by the
  time it's read;
- **never ask the user to review or merge.** The PR is where that lives, and
  `worklist` shows them when it is their turn;
- rate every item it puts in front of the user **twice** — difficulty for the
  user, and difficulty for an agent with full permissions and high stakes — and
  answer `could an agent do it: yes/no`. Low for an agent means do it, not ask;
- name a **recommended model and difficulty (effort) setting** — both, every
  time, e.g. `Model: opus · Effort: high`. A hand-off prompt missing either is
  not finished;
- name `/curia <id>` only for an id whose folder already exists. A hard question
  the session left open is a `## Needs ruling` card, never a proposed new curia
  — only the user opens one, through the curia skill's gates;
- be written so somebody who was not in this session can act on it.

Put it in the narrative log as well as the chat. The log survives; the chat does
not.

## 2b. Write the hand-off into the work item — always

`/pickup` reads nothing from the log and nothing from the chat. It reads one
thing: the brief of this session's own work item. A hand-off prompt that is not
also there is a hand-off to nobody — the next session runs `pickup-list`, does
not find it, and truthfully reports nothing was handed off. That is the amnesia
this step exists to prevent.

So every wrap-up that produced a hand-off in step 2 — the one-line
`continue <link>` form included — also writes the item, before the closing
message. **Push the branch first** (`git push -u origin <branch>`): the item
points at a branch, and a `/pickup` on another machine fetches a branch that is
not on origin and finds nothing. Same five lines as `/pickup`'s spec; `title:`
names the session the user's `/handoff` later launches. `link` is the home step
2 found and the first line is the prompt's first action — one derivation, not a
second one that can drift from the prose. Write it with
`~/.claude/bin/pickup-list handoff`, the five lines on stdin, which prints the
item's id; one hand-off per item, never two:

```
<one sentence, imperative — the prompt's first action>
link: <the branch, PR, issue or card the prompt names>
model: <fable | opus | sonnet | haiku>
effort: <low | medium | high>
title: <a few words a person would name the session by>
```

Then check it landed:

```
~/.claude/bin/pickup-list
```

Your item must be in the list by its id, and `pickup-list show <id>` must print
the lines above. If it is not, the hand-off is missing, malformed or the item is
already claimed — fix that before you close. Don't wait for the Stop nag: it
arms on a context, clock or friction crossing, not on a wrap-up, and a session
that wraps up cleanly is exactly the one it never asks.

## 3. No board sweep here

`/sweep` is a standalone command, run on request. Not a wrap-up step.

## 4. Release the branch

`~/.claude/hooks/claim-stamp.py release -C . --scan <this session id>` — it
deletes this session's claim stamp from the card, drops any board card it took,
and costs nothing when there is none. Skip it only when the session is *pausing*
mid-work and keeping its worktree; then the branch is still held and the stamp
should say so.

The Stop hook does this by itself whenever the verdict is `archivable`, so a
session that archived in step 0 has nothing to do here.

## 5. The closing message

Not before step 2b has passed its check. The closing message holds exactly two
things: the hand-off prompt, and links to the `## Needs ruling` and `## Human's`
cards this session wrote. Nothing else. If nothing hit a one-way door, that half
is simply absent — a question you worked around is reported in the PR body, not
here.

It **opens nothing**: no new question, no doubt, no hint, no "one thing to
consider". A closing message may say *"next time we discuss X"* — with X already
in the log's `## For next time` list — and never *"hold this in your head"*. If
something is still uncaptured when you reach this step, it goes into that list
first. A session is easy to park only when all useful work has landed and the
close opens no new question, line of inquiry, doubt or hint of a pending
judgement call.

## 6. The user's final word

The user speaks last. Whatever they reply after the closing message — a
goodnight, a correction, a stray idea — append it verbatim to the narrative log
under `## Final words (verbatim)`, dated, and answer with **one line** naming
where it landed. A session that archived in step 0 has no log yet: write one
holding only that section. Not the checkpoint — the Stop hook rewrites it every
Stop. No summary, no new item, no question, no second hand-off. If the words
change the next action, write the hand-off again with its new first line and say
so inside that same one line. Then stop, and stay stopped: a Stop-hook block
that fires after this point is answered with the block it asks for and the same
one line, nothing more.
