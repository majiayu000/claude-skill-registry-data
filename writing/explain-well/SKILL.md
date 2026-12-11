---
name: explain-well
description: Runs the whole explain set, in order, on one text someone will rely on - keep-sources, skimmable-writing, deslop-prose, check-sources, cold-read, then draw-figures for the figures the text marks and render-page when a page is asked for. Called by the user only.
argument-hint: "[what to write, or the file to finish]"
disable-model-invocation: true
---

# explain-well

One command for a text someone will rely on: a report, findings, a write-up, a README. What was asked for: $ARGUMENTS

**This skill owns the order, when a step is skipped and when to stop, and nothing else.** The rules of each step are in that step's skill. Load the skill when you reach its step and follow it. Nothing of it is repeated here.

## The order

| Step | When | Skill | Done when |
|---|---|---|---|
| 1 | While the work runs | `keep-sources` | the last line of `sources.py check` starts with `OK` |
| 2 | Writing | `skimmable-writing`, and `draw-figures` for which claims get a `Figure:` line | the last line of `skim_check.py` starts with `OK` |
| 3 | After writing | `deslop-prose` | the last line of `prose_check.py check` starts with `OK`, and so does that of the check of step 2 |
| 4 | Before showing | `check-sources` and `cold-read`: two fresh readers of the same final text | the last line of `check_sources.py quotes` starts with `OK`, and none of the four conditions of `cold-read` holds |
| 5 | After the readers, when the text has a `Figure:` line | `draw-figures` | the last line of `figures.py check` starts with `OK`, and each picture was looked at |
| 6 | Last, only when a page is asked for | `render-page` | the last line of `page_check.py` starts with `OK` |

**One command runs the checks of steps 1 to 3:** `python3 ${CLAUDE_SKILL_DIR}/scripts/explain_check.py TEXT --sources FOLDER`. It prints what each check lists and a last line that starts `OK` or `FIX`. Run it after the sentence pass, fix what it lists, and run it again until that line starts `OK`. Leave `--sources` out when there is no folder.

With `--sources` the command also lists as `WARN no-pointer` each fact that the text states with no link or path to its source: add the one it names, where the fact stands.

**Every edit comes before the readers.** They read the text as it will be shown, `Figure:` lines included, so the two can be dispatched at the same time. Steps 5 and 6 add no sentence: a figure's labels come from the text, and the page is the text.

## Where to start

- **Nothing is written yet:** start at step 1, and keep rows from the first fact on.
- **The work is done and no record was kept:** start at step 2. Do not rebuild a record from memory. In step 4 give `check-sources` the files, the transcript or the notes the text was written from, and say in the report that no record was kept.
- **A draft exists:** start at step 2, as a rewrite that keeps every fact.

## When a subagent writes

The writer reads the skill and the sources itself. So **the brief hands both over by path and adds no rule of its own:** it is these lines, filled in, and nothing more.

```
You write one text. The reader: <who they are and what they will do with it>. They were not in this work.
Asked for, in the user's words: <the request, copied>
Read to the end, then follow: <the path of the SKILL.md of each step you hand over>
Write from all of these: <the path of every source: the keep-sources folder, the files, the notes. A folder stands for all its files>
Write to: <path>
Reply with the path, the last line the step's check printed, and each kind of fact the sources hold that the text leaves out, with the reason.
```

What only this chat holds goes into a notes file first, and that file is one of the sources. The steps you keep run on the text as it comes back.

## After a read

1. Fix what blocks: a counted contradiction from `check-sources`, or a condition of `cold-read` that holds.
2. Run the one command again with `--after-read`. It leaves the comparison of `deslop-prose` out: that compares with the copy from before the sentence pass, and a fix for a reader adds what that pass may not.
3. Dispatch a new reader for each read that blocked. Dispatch a new `check-sources` reader as well whenever a fix added or changed a statement of fact.
4. **Two reads at most for each reader,** four in all. Stop then, whatever the second read says.

A fix made after the last read has been read by no one. List it as open.

## What to skip

- **A text under about 300 words, or one nobody will rely on:** this command is too much. Write it with `skimmable-writing` alone.
- **No sources at all,** as for an opinion or a plan from scratch: skip step 1 and `check-sources`, and say so.
- **No tool that starts a subagent:** the writer is the reader, which is weaker. Say so.

## The report

The reader of the report asks two things: can the text be trusted, and is anything left to do. Show the text, then:

- **One sentence on what stands behind it,** in plain words and from what happened: that it was compared with its sources, and how many, and that a reader with no context read it. A read that did not run is said here, with the reason.
- **What a reader found and what you changed for it,** in a sentence, when a read blocked.
- **What is still open,** when something is: a blocking finding left after the second read, a fix no reader has seen, a statement with no source, a step that did not run.

**The report is these and nothing more.** It is written in the reader's words: it names no skill and no script, and holds no line a check printed. A step that ran and found nothing to fix goes unsaid.
