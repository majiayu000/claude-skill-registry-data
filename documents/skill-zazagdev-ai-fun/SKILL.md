---
name: review-cycle
description: Use when building something big enough to split into steps, or when asked for a staged build, a plan with chunks, or a review cycle. Writes a five-heading plan, builds it in stages of one to three chunks, has a fresh read-only architect check each stage before the next starts, and ends with a full review. Also use when writing such a plan, to place the chunk and stage boundaries.
---

# Review cycle

Build a stage (one to three chunks), have the `architect` agent check it, act on its
answer, then the next stage. Whoever runs the build starts the check: the session doing
the building, or the session that started a separate builder agent. The architect answers
whoever runs the build, not the user. The fixes get made and the build carries on. The
user hears nothing between stages, unless the build stops (see "When it stops").

## Writing the plan

A plan lives in `docs/plans/YYYY-MM-DD-slug.md` and has five headings:

- **Goal.** One or two sentences. What is true afterwards that is not true now.
- **Out of scope.** What not to touch. The most useful heading and the one most often
  left out.
- **Files.** Which files are expected to change, and roughly how.
- **Verification.** Commands that can be run, with what a pass looks like.
- **Risks.** What could go wrong, and anything already known to be unclear.

When the work is more than one chunk, add a sixth heading, **Chunks**, after Files. Each
chunk is a numbered item with:

- a short name;
- **After:** what is true once it is done;
- **Check:** the command or look that proves it (a test, a run, a headless screenshot).

A chunk leaves the project working and checkable on its own: you could stop after it
without a half-built mess. Usually a few files, up to a few hundred lines. Keep chunks few
and big within that, most plans one to three. Order chunks so each later one builds on
settled ground. One chunk only: leave the heading out; the work is one stage with one
review at the end.

Chunks are grouped into stages of one to three. A plan of more than three chunks ends each
stage with a line `Check after chunk <n>`. A plan of three chunks or fewer with no such
line is one stage; a plan of more than three with none ends a stage after every third
chunk.

Whoever implements the plan does not redesign it. If the plan turns out to be wrong, stop
and say which part, rather than working around it.

## The loop, per stage

1. Build the stage's chunks one at a time, and only those. After each chunk run its check
   and the project's tests yourself, and commit it.
2. At the stage's end, run the `architect` agent with: the plan path, the stage's chunks,
   the stage's commit range (`<first>..<last>` or one hash), the check number (1 for a
   first look) and, after a REFINE, the earlier check file. After the last stage also give
   it the whole plan's commit range and the "Later" lists of the earlier stages.
   If the `architect` agent is installed but not loaded yet (agents load at session start), run a
   general-purpose agent told to read `~/.claude/agents/architect.md` and follow it word
   for word.
3. Commit the architect's check file (in `.claude/reviews/`), or name it to the next
   builder to commit with its first commit; the last one goes in with the Outcome.
4. Read the first word of its answer:
   - **CONTINUE**: next stage. Keep its "Later" list for the review after the last stage.
   - **REFINE**: apply each numbered fix, commit, and ask again with the next check number.
     Do not argue a fix in your head and skip it; if a fix is wrong, say why in the next
     request and let the architect drop it.
     A fix marked **PLAN** is not yours or the architect's to settle: stop and say which
     part of the plan is wrong, as below.
   - **LIMIT**: the fourth check still wants fixes. Stop building. Report as below.

Never take the builder's word that tests pass. The architect runs the checks itself, and a
check that crashed, timed out, was skipped or could not be found is reported as "not run"
with the reason, never as passed.

## A fresh builder per stage

When a separate builder agent does the building, each later stage gets a fresh builder,
started with the plan path and the chunk to start at. It reads the plan and the commits
rather than carrying the earlier stages' whole conversation. Fixes go to the builder that
built the stage while it is less than about two thirds of the way through its context window; past that, a fresh builder
gets the plan path, the numbered fixes and the chunk they belong to. A session that builds
its own plan just carries on.

## When it stops

LIMIT, or a PLAN fix: stop, build nothing more, and ask the user the actual question: the
PLAN question, or which fixes will not converge and the options, with the one you would
pick. Do not write "there is a decision to make"; write the decision. Note it under
`## Outcome` in the plan. After the user answers, carry on with the next check number for
that stage; never reuse one.

## At the end

The review after the last stage is the end review: it reads the whole plan's diff, not
only the stage, and settles the earlier "Later" lists. Then:

- Anything visible also goes to the `design-reviewer`, with the visible items of the last
  check's `Later:` line.
- A flow someone uses goes to the `qa-tester`.
- A fresh `reviewer` can read the whole diff too, when the change is risky.

Then append to the plan's `## Outcome` one line per stage: its checks and verdicts, e.g.
`Stage chunks 1-2: REFINE (2 fixes), CONTINUE`, and copy the last check's `Later:` line
there under `Left open:`.

If a problem shows up in a third review, it is no longer a code problem. Turn it into a
rule in `.claude/review-criteria.md` (or a hook) and log it under "Rules promoted from
reviews".
