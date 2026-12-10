---
name: code-rings
description: Draws a repo as tree rings, one ring per year of code still alive at HEAD, each as thick as its share of lines by last-touched date, in an SVG image to post. Use when asked how old a codebase is, how much is legacy, or for a code age chart.
---

# Code Rings

A cross-section of the codebase like a tree trunk. Each ring is a year (a quarter or a month for young repos), and its thickness is the share of today's lines last touched in that period. The oldest code sits at the core. This shows the age of the code that survives now. It does not tell the project's history: that is `codebase-time-machine`.

## 1. Run it

```bash
python3 scripts/rings.py                                 # text report for the current repo
python3 scripts/rings.py -C ~/code/api --json            # every stat
python3 scripts/rings.py --svg rings.svg                 # 1200x630 card, dark
python3 scripts/rings.py --svg rings.svg --square --theme light   # 1080x1080 for Instagram or LinkedIn
python3 scripts/rings.py --svg rings.svg --no-credit     # same card without the small "made with agent-skills" line
python3 scripts/rings.py --svg rings.svg --by-language   # colour each ring by language
python3 scripts/rings.py --svg rings.svg --title "Acme API"       # put a name on the card (none by default)
```

The script only reads. It blames every regular file in `HEAD` with `git blame -w --line-porcelain HEAD`, so uncommitted edits never count, and honours `.git-blame-ignore-revs`. It skips binary files, lockfiles, vendored and build directories, minified files, source maps, SVG, notebooks, snapshots and generated files. Add `--exclude 'fixtures/*'` for big data dumps and tell the user why the numbers moved.

Other options: `--period year|quarter|month` (auto picks year from 3 years of span, quarter from 6 months), `--max-files N` (default 4000, files picked evenly; the card says when it applied), `--jobs N`, `--now YYYY-MM-DD` for reproducible ages.

**Time.** `git blame` runs one process per file, eight at a time, with progress on stderr. Expect seconds for a few hundred files, and around 15-20 seconds for 2,500 files with 10,000 commits on a laptop. Deep history costs more than file count. Nothing is cached on disk. For a huge monorepo, start with `--max-files 1000` or `-C` on one package.

Exit codes: `0` report written · `1` git missing or the SVG could not be written · `2` not a git repository, no commits, or no blamable lines.

## 2. Read it before you celebrate it

- Blame gives the last change, not the first write. Say "last touched", never "written in". A mass reformat, a license header sweep or a file move puts old code in a young ring. If one ring is suspiciously thick, run `git log --since=<start> --until=<end> --shortstat` for that period, ask whether it was a reformat, and suggest adding the commit to `.git-blame-ignore-revs`.
- A shallow clone makes every line look as old as the cut-off. The script warns and the card says so. Run `git fetch --unshallow` first.
- "N years at the core" is the age of the oldest surviving line, not of the project. A repo imported from another VCS may start at the import date.
- Old code is not bad code. A thick old core often means stable foundations. Point out the newest ring too.

## 3. Show the card

Open the SVG for the user. Walk through three things: the core and how much of it is left, the thickest ring (ask what happened that year, don't guess), and the share older than 1, 3 and 5 years. With `--show-paths` you can add which top-level directories are oldest, for the user's own eyes.

## 4. Privacy

By default the card, text and JSON hold only dates, counts, percentages and languages. File and directory paths appear only with `--show-paths`. The text of the oldest line appears only with `--show-lines`, and only in the local text report, never on the card or in JSON. No author names or emails are read into any output. No repo name is shown unless `--title` is given. Ask before adding paths or a name to anything shared: client and employer repos are often confidential.

## 5. Caption for X or LinkedIn

Offer one or two short drafts in the user's own voice, built from one number on the card and one honest detail:

> Cut our API in half and counted the rings. 31% of it was last touched before 2021, and the thickest ring is the 2023 rewrite.

Keep it plain: no "thrilled to share", no "journey", no stacked emoji, one or two hashtags at most. Do not add claims the data cannot show ("predates the framework", "written by the founders") unless the user supplies the fact. Let the user pick and edit.

## Do not

- Call code legacy, risky or dead because it is old. Age is a fact; quality needs reading the code.
- Name people. Blame shows who last touched a line, which says little about who built it.
- Put paths, line text or the repo name on a card or in a post before the user agrees.
- Post or publish anything yourself. Hand the user the card and the caption.
