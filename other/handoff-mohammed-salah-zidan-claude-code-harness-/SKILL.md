---
name: handoff
description: Hand a long conversation over to a fresh session without losing anything. Use when the session's first lines say that a handoff is due, when a conversation has become slow through many compactions, when a big piece of work is finished and another one follows, or when the person asks for a handoff, a new session or a prompt to continue. Writes the start page, the mistakes with their rules, everything the person asked for, and the prompt to paste.
argument-hint: "[short name of the work]"
---

# Handoff

A conversation that was compacted dozens of times pays for it at every step: it reads files again, and it forgets what was decided. A fresh session with good pages starts at full speed. The aim is speed, so nothing stops for the handoff.

## When

- The line "This conversation is long" stands in the first lines after a compaction. A script measures it (`~/.claude/kit/hooks/long_session.py`), so do not guess from a feeling, and do not act on one slow compaction.
- Or the person asks for it.

**Do not stop the work.** Go on with the piece in hand: the ticket, the group, the batch of fixes. Write the pages in the waits, while a build, a suite or an agent runs. The right place to stop is the end of that piece:

- the last step compiles and is committed on its branch, or its uncommitted files are named in `START.md`;
- no merge, release, migration or purchase stands half done;
- no agent of yours is in the middle of a brief. A build that still runs may go on; `START.md` names its log.

## How

1. **Gather.** `python3 ~/.claude/kit/skills/handoff/scripts/handoff.py collect <short-name>`. A `/graph` run with a handoff folder of its own uses `collect --in <that folder>`. It writes everything the person wrote (`WORDS.md`) and the state (`TRACE.md`), and sets up the three pages below. Existing pages stay.
2. **Read `WORDS.md` once, from the first message to the last.** After many compactions your memory holds a summary; this file holds the words. Each request, wish, decision and "no" in it ends in one of the pages: done, open, or dropped with the person's word for it. Take out a password somebody typed; the script masks keys only.
3. **`START.md`**, short enough to read in full (about 150 lines). What is long stays in its own file and is named here:
   - *Read first*: the pages and files to read, in order, and those only to search.
   - *What this is*: the work and what done means, in five lines.
   - *Where things are*: folders, branches, designs, scripts, devices, logs, with whole paths.
   - *What the person said and decided*: the standing words, quoted with their date. The later one wins.
   - *Planned and discussed*: every point with its state (done, open, waiting for an answer, dropped) and where it stands. An open question comes with the answer you recommend.
   - *Running and waiting*: builds, agents, pull requests, other sessions that share these files.
   - *Next steps*: numbered, the first one so exact that it can start at once.
   - *Never*: what must not be touched, sent, deleted or merged, and what only the person does.
4. **`MISTAKES.md`**: one row each: what happened, what it cost, the rule that prevents it. Sources: the person's corrections in `WORDS.md`, the failed commands in `TRACE.md`, tests and reviews that came back red, waits that had no reason, work that was done twice. Write the rule so that it can be followed ("a test run names its simulator, and no second one uses it"), not as a wish ("be careful"). A mistake every project could make also becomes a rule or a guard in the shared setup.
5. **`PROMPT.md`**: the outline is ready; fill its gaps. It names the skill the work runs under, so the fresh session follows the setup from its first step.
6. **Check.** `handoff.py check <folder>` until it says `ready`. For work of several parts, one fresh `kit:scout` reads only `PROMPT.md` and the pages it names and answers in five lines: what it would do first, where, what it may not do, and what it could not find out. Fill what was missing.

No secrets in any page, and nothing in a shared repository: git ignores `.handoff/`.

## At the end of the piece

Bring *Stands at*, *Running and waiting* and *Next steps* up to date, run `check` again, and tell the person in a few lines: why a fresh session is due (the two numbers), that nothing is lost, and the whole prompt in a code block. Where the app can offer a new session with a prompt, offer it that way, so that one click starts it. Do not start it yourself unless they asked for that.

Then start no new piece here, because two sessions on the same files undo each other's work. The exception is a run the person told you to keep going while they are away: go on with the next piece, keep the pages true after each one, and repeat the offer in each message.

## In the fresh session

Read what the prompt names, compare *Stands at* with `git log -1` and `git status`, and begin with step 1. When the branch has moved on since, the old conversation is still at work: say so and take nothing from it. When the work has landed, remove the handoff folder.
