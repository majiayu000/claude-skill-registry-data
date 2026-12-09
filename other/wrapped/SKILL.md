---
name: wrapped
description: Your year with Claude Code as a vertical video, Spotify Wrapped style. Reads your own logs (and your GitHub if you want), never typed in numbers, and plays a two minute story with a soundtrack made from your data that you save as an mp4 to post. Invoke on "/wrapped", "claude wrapped", "my wrapped", "my year with claude", "make my wrapped video".
---

# wrapped

your year with claude code, as a 1080x1920 video. claude narrates your numbers over a song built from your own data, and you save it as an mp4.

the one rule: **every number comes from the person's own logs or their own github.** never type a number in, never round one up past what it reached, never copy a number from someone else's wrapped. when a source is missing, the scene drops out. it is never estimated.

## run it

needs node 20 or newer. nothing to install.

```
node $HOME/.claude/skills/wrapped/wrapped.mjs --github
```

without the workflow installed: `npx github:gntrs/workflow --github`.

it reads `~/.claude`, writes `claude-wrapped-<year>.html` in the folder you run it from and opens it. sound on, hit play. at the end, "Save video" plays it once more and records the mp4. keep the tab in front while it records.

| flag | what it adds |
|---|---|
| `--github` | your github year through the `gh` cli: contributions, repos started, your org's commits and its logo, your first commit co-authored by claude or cursor, lines added as novels |
| `--totals <file>` | another machine's counts (repeatable). see below |
| `--merge <file>` | another machine's full records from `--export` (repeatable, holds prompt text) |
| `--claude-ai <zip>` | your claude.ai export: phone, web and desktop chats |
| `--top "a,b,c"` | the project names the closing card shows. the rest of the five show as stars |
| `--private` | no prompt text, no top words, folder names become project A, B, C |
| `--year`, `--out`, `--no-open` | the year, where the html goes, do not open it |

`node wrapped.mjs --help` lists everything.

## more than one machine

claude code keeps its logs on each computer, nothing syncs to your account. a year spread over a laptop and a desktop needs both.

on every other machine, with this skill installed there too:

```
node $HOME/.claude/skills/wrapped/aggregate.mjs --out laptop.totals.json
```

that file is counts only (prompts per day, hours, projects, typos, swears, tokens per model, tool and agent counts, the little receipts), no prompt text. move it over however you like and add `--totals laptop.totals.json`. a file made on the same machine is recognised and never counted twice, and each machine counts once, whether it arrives through `--totals`, `--merge` or `--device`. anything that is not what `aggregate.mjs` wrote is refused, and hand added fields are dropped.

## what it reads

- `~/.claude/projects/**/*.jsonl`, the session transcripts: prompts, tools, models, tokens, agents
- `~/.claude/history.jsonl`, your prompt history, which outlives the transcripts

claude code deletes transcripts after 30 days unless `cleanupPeriodDays` is set higher, so older months may count prompts without tools or tokens. the run says where your logs start.

## when the user asks for it

1. the video gets posted, and project names come from folder names, client work included. before the first run, ask which project names may show and pass them with `--top "a,b,c"`. the rest show as stars. if they say show everything, run without it.
2. run it with `--github` if `gh auth status` passes, else without, and say which.
3. say the window it found (`data from <date>`) and whether other machines are missing. offer the `aggregate.mjs` line for each one. never fill a gap with a guess.
4. open the html. the user records the video themselves: recording needs a click in the tab, and the file is theirs.
5. the video is the user's to post. it is a fan project, not made by anthropic or spotify, and the closing card says it was made with /cook.

## design choices

the video is the product, so these hold whenever the template changes.

- **a flex, never a roast.** it shows what got built: sessions, the main build, a best streak, agents in parallel. no "you said please twice", no first prompt quoted, nothing that reads as a weak dev. the quirky bits (the signature typo, the swear count) land as charm, with no line explaining them.
- **the hook is the title.** "Claude Wrapped" is on screen inside the first beat, no greeting first. it is made for a feed, where the first second decides.
- **claude narrates, in plain lines.** one kicker, one big thing, one short note per scene. no labels, no ui chrome, no outline boxes.
- **what the year shows.** sessions or minutes, prompts, best streak, your main build or org, the tool you leaned on, your signature typo, the swears when there are any, your top model with its share, the receipts (esc mid answer, commits i made, please, thanks, times you said i was wrong, each only at 10 or more), your year at list api prices, your type (four letters: builder or reader, crew or solo, night or day, quick or long), your claude clock (30% or more of prompts between 10 pm and 5 am makes a night builder in both), agents, novels of added lines, then the card.
- **the price is a floor.** every token the logs record (input, cache writes 5 minute and 1 hour, cache reads, output) times that model's list price, from anthropic's pricing page on the date in `lib/prices.mjs`, rounded down. us only routing, bedrock and vertex are not counted, so it can read low, never high. a model with no known price adds nothing. tokens live only in transcripts, kept 30 days by default, so the per day figure and the crew letter divide by the days and sessions the transcripts cover, not the whole year.
- **no ranking against other people.** there is no data on anyone else, so there is no "top 1%".
- **honest numbers, shown big.** big numbers slam in digit by digit. a number rounds only down (10,412 is "10K+", 9,991 stays 9,991). added lines show only as novels (9,000 lines each, rounded down), and the scene says they are github's count, generated files included, so it never reads as hand written code. active days are a union of each machine's days, so a day used on two machines counts once. minutes are one timeline per machine, so parallel sessions never stack, and each machine's minutes add up. all of them round down.
- **spotify style motion, kept clean.** every line rises out of a mask with a small overshoot, kicker words pop in one by one, a unit sits on a color block that wipes in, a repeating word band runs behind the big scenes. the punch on a reveal is 2.5% and settles slowly. scenes leave with a short ease in and a 50 px lift, never a snap back.
- **one font, loud colors.** allo (ofl) from jsdelivr, falling back to the system face offline. five palettes (coral, mint, lime, sun, lav), one per scene, on a dark ground with a soft topographic background that moves with the music.
- **sound made from the data.** the key comes from your busiest month, the chords from your month curve, the hook from your hours. on top: a dry snap per word, a whoosh into every scene, an 808 hit with the music ducking under it on each reveal, a riser before the biggest ones, a tape stop at the end. no samples, all synthesized, so it records into the mp4.
- **memes are clean images, no baked in text.** the video's words carry the joke, the meme backs it up. a scene without a strong meme has none.
- **your org's real logo, never a made up initial.** fetched from github at build time, never stored in the repo.
- **1080x1920, about 100 to 125 seconds, scenes without data drop out, 128 bpm.** every reveal lands on a beat.

## files

`wrapped.mjs` the cli. `lib/` reads the logs, github and other machines' totals. `template.html` the player and the scenes. `audio.js` the soundtrack and effects, synthesized live. `aggregate.mjs` the counts only script for other machines. `assets/` the chef and three memes. `test/` run with `node --test ~/.claude/skills/wrapped/test/`.
