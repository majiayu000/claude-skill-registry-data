---
name: worklog
description: Writes a day's work log from tasks, calendar and chat, or turns logs into accomplishments for a review or CV. Triggers - "/product:worklog", "일지 써줘", "업무 일지 작성", "성과 정리해줘", "빠진 날 채워줘", "이번 분기 뭐 했는지 정리", "이력서용으로 뽑아줘", "write today's work log", "fill in the days I missed", "turn last month's logs into highlights", "what did I accomplish this quarter".
allowed-tools: AskUserQuestion, Read, Write, Edit, Bash, Glob, Grep, mcp__claude_ai_Notion__notion-fetch, mcp__claude_ai_Notion__notion-query-data-sources, mcp__claude_ai_Notion__notion-search, mcp__claude_ai_Notion__notion-get-users, mcp__claude_ai_Slack__slack_read_channel, mcp__claude_ai_Slack__slack_read_thread, mcp__claude_ai_Slack__slack_search_public_and_private, mcp__claude_ai_Slack__slack_read_user_profile, mcp__claude_ai_Google_Calendar__list_events
---

# product:worklog — one day, one file; and a period of them, summed up

**Part of a plugin.** The scripts this skill runs ship beside it under `${CLAUDE_PLUGIN_ROOT}`. If that path does not resolve, this file was installed on its own: stop and say the whole plugin is needed, rather than improvising what the scripts do.

Two modes. **Daily** gathers what a day held and writes it as one markdown file. **Review** reads a period of those files and turns them into a short list of what you accomplished. It reads other systems and writes only local files.

**It records; it does not appraise.** The daily file keeps what cannot be rebuilt months later: who said what about your work, what was decided and why, and the link that proves a piece of work existed. What mattered, and how much of it was yours, only you can say, and the review asks.

## Which mode

| Asked for | Mode | Read |
|---|---|---|
| Nothing, a day, or missed days to fill | daily | [`daily.md`](daily.md) |
| `review`, or a period together with "review", "highlights" or "accomplishments" | review | [`review.md`](review.md) |

A request that fits neither is daily. **Never ask which**: a scheduled run has nobody to answer.

## When to invoke

- At the end of a working day, by hand or from a scheduler
- After days away, to fill the gaps
- Before a self-review, a promotion case or a CV update

## When NOT to invoke

- Writing down a task, or filing one in a tracker. This only reads them
- Writing a spec, or a report for other people
- Rating someone's work

## Settings

**Nothing has to be connected.** What stands in for a connection that is not there, and what to do where the settings name one that does not answer: `${CLAUDE_PLUGIN_ROOT}/_common/connections.md`.

```bash
python3 ${CLAUDE_PLUGIN_ROOT}/_common/scripts/lib/resolve-config.py
```

It works with no settings file: the tasks in `./tasks`, a file under `./logs`, and no calendar or chat until you name one. Paths are relative to the folder it runs in, so **a scheduler changes to the project's folder first**, or the files scatter.

| Setting | What it does | Null |
|---|---|---|
| `worklog.enabled` | `false` stops at once and says so. That is a correct outcome, not an error | stops |
| `worklog.out.dir` | where the daily files go | stops, naming the setting |
| `worklog.sections`, `worklog.review.sections` | the headings, each under a fixed key. **Find a section by its key's heading, never by an English name** | that section is left out |
| `worklog.empty_line` | what a section with nothing in it says | left blank |
| `meta.language` | the language of the prose | as `auto` |

The rest are named where they are used.

## Rules of both modes

- **Never invent.** Every line traces to something a source returned or the person said. An empty section gets `worklog.empty_line`, not a plausible sentence.
- **Quote, do not characterise.** Praise, criticism and decisions stay in the words they were said in, with their link.
- **A source that fails does not stop the run.** Write from what did come back, and say what did not.
- **What the person wrote is theirs.** A line typed by hand is never removed, reworded or moved.
- **No path, exit code or setting name where a sentence will do.** Name the setting only where changing it is the fix.

## Ends with

The file is gone through by `${CLAUDE_PLUGIN_ROOT}/_common/hand-over.md` first: counts, dates and names against the sources.

A few lines: the file, how many items went in, what was filled for earlier days, each source that was skipped and why, and anything read incompletely. For a scheduled run this is the only trace it leaves, so it has to be enough to understand a bad day from.
