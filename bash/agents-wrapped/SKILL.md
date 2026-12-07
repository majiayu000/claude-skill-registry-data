---
name: agents-wrapped
description: Builds a person's "Wrapped", an interactive year in review of how they worked with Claude and every other coding agent on their computer (Claude Code, Codex, Cursor, Copilot, Gemini CLI, OpenCode, Cline and more), like Spotify Wrapped. Use it whenever someone says "claude wrapped", "my wrapped", "/agents-wrapped", "my year with Claude", "my AI year in review", "how much did I use Claude or Codex this year", or wants fun stats, a recap or a share card about their own agent or chat history, even if they don't say Wrapped. It first shows what it found so they can change things, then makes a private interactive page, a 9:16 MP4 video with music, and pictures to share. Nothing is uploaded and no history is changed.
argument-hint: "[--year 2026] [--name Nilu] [path to a chat export]"
---

# Agents Wrapped

Makes an interactive HTML page that tells someone the story of their year with their coding agents: 366 strips of paper, one for each day, that turn into a spark, a clock, a pack of cards and a picture of who they are. It is a tall 9:16 story, and its paper pictures answer when touched. The same run also makes a video and a picture of every chapter, for posting.

A script does all the reading. You only ever see a short table and a file of numbers, so a year of history costs almost no tokens. Keep it that way: don't open session files, `history.jsonl` or exports yourself. Those are private, and the script already has what the page needs.

Work in two steps, because people like to see what was found and change something before the page exists.

`SKILL` below is the folder this file is in.

## 1. Look

Check that Node 18 or newer is there with `node --version`. If it isn't, tell them to install the LTS from nodejs.org, and stop.

```bash
node "SKILL/scripts/wrapped.mjs" --look
```

Pass on anything they already gave you: `--year`, `--days`, `--chat <export>`, `--also <folder>`. It usually takes a few seconds and can take a minute on a very large history. It prints a table of every agent it found, with prompts and dates, plus what is missing.

Show them the table as it is. Then ask, in one message:

- Is anything to leave out? (an agent, or work they don't want counted)
- What first name should be on the cover, if any?
- Is the period right? Offer an earlier year if the table shows one.
- Do they want to add something from the "you could add" line? Only mention what could help them. The section below says how.

If they asked you to just make it, skip the questions and go on with sensible choices.

## 2. Wrap

Build from the look, without reading everything again:

```bash
node "SKILL/scripts/wrapped.mjs" --again --name "Nilu" --skip "Cursor"
```

Leave out the options they don't need. If they added a source after the look, run `--look` once more with it first, then `--again`.

It prints the paths of what it made: the page, the track (`.wav`), the video (`.mp4`, 9:16, about 50 seconds, with music) and the folder of pictures. They are saved in a folder on their Desktop, such as `Agents Wrapped 2026` (or in `--out` if you gave one). The diary and the numbers stay in `~/agents-wrapped`. The page opens in their browser first, and the video is ready up to a minute later, so give the command at least three minutes. Tell them where everything is and what each is for: the page to play with, the video and pictures to post. Tell them to turn the sound on and to pull the bow. Every chapter asks them to do something first, and then the button turns into Next. Give a teaser of one or two lines, and don't spoil the big reveals (the guess, the top model, the chapters only they get, who they are).

### The note from Claude

A short note near the end makes the page feel personal. Offer it, or just do it if they said to go ahead. Read only `~/agents-wrapped/stats-<year>.json`, which holds numbers and no prompts. Write two to four short sentences to them as yourself: something specific that the numbers show, something kind that is true, and a look ahead. No flattery, no guesses about their work or life, and no dashes. Save it as a plain text file outside the skill folder, then build again with `--note <file>`. While you are still changing things, add `--no-video` so each build takes a second, and leave it out for the last one.

## When history is missing

Claude Code deletes session files after 30 days by default. The script makes up for that in several ways, so check the table before you apologise for anything:

| Source | What it adds | How |
|---|---|---|
| Prompt history and daily totals | Every prompt, often for a year or more | Always read |
| The diary in `~/agents-wrapped/diary.json` | Days it counted on earlier runs | Automatic. Suggest running this again every few weeks |
| claude.ai or ChatGPT export | All chats in those apps | They ask for it in the app (claude.ai: Settings, Privacy, Export data), get a zip by email, then use `--chat <zip>` |
| Another computer or a backup | Sessions from there | Copy its `.claude` folder somewhere and use `--also <folder>`. Copies aren't counted twice |
| Git | Commits that credit Claude, for as long as the repo exists | `--git`. It runs `git log` in folders where they used an agent, so ask first |
| Any other agent | Its whole history | `--import <file>`. Read `references/import-format.md`, then write a small converter that runs on their computer |

Work with what is there, and never change anyone's settings on your own. There is one exception they can choose: Claude Code deletes sessions after 30 days by default, so if they want next year's story to have every month, tell them that and offer `--keep-sessions`. It sets `cleanupPeriodDays` to 400 in their own `~/.claude/settings.json`, keeps every other setting, and saves a copy of the file first. Pass it only after a clear yes from them in this conversation. Otherwise, running this again every few weeks is enough, because the diary keeps the numbers.

If they run the command themselves in a terminal, it asks these questions itself: name, older history to add, music, dates, agents, keeping sessions longer and where to save, then shows a review. When you run it, it asks nothing. Plugin users can also let the diary fill itself in after each Claude Code session; the terminal setup offers it, and `--no-auto-diary` turns it off.

## What it promises

People will ask whether this is safe. The answers, and why they are true:

- It opens history for reading only. SQLite files are opened in a mode that can't create lock or journal files. It refuses to save inside any agent's own folder.
- It makes no network requests. The video is drawn by a hidden window of their own browser, with a fresh empty profile and no internet, which is deleted afterwards. The page has a security policy that blocks them too.
- The page holds numbers, dates, and names from fixed lists (agents, models, languages, common words). No prompts, replies, file names, project names, skill names or paths.
- The diary is numbers per day. They can delete it at any time, or use `--no-diary`.
- It changes no settings, with one exception the person chooses: `--keep-sessions` (or yes in the terminal setup) sets how long Claude Code keeps sessions, after saving a copy of the settings file.

## If something goes wrong

- **No video:** it needs Chrome, Edge, Brave or Chromium on the computer. `CHROME_PATH` can point to one in an unusual place. Without one, they can open the page, go to the last chapter and press Save video. Don't install a browser without asking.
- **No history found:** they may mostly use the app. Explain the export.
- **An agent they use isn't in the table:** see the import row above. Run `--help` for the built in list.
- **"couldn't read its history" for one agent:** the rest still works. SQLite based agents (Cursor, OpenCode, Goose) need the `sqlite3` command or Node 22.5 or newer.
- **The numbers look low for models and tools:** those come from session files, so older months may be missing. The page says so where it matters.

Run `node "SKILL/scripts/wrapped.mjs" --help` for every option, and `--demo` to show the page with a made up year.
