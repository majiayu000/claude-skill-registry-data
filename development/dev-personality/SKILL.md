---
name: dev-personality
description: Gives a developer a 4-letter coding-style type (Tidy/Chaotic, Documenter/Silent, Guarded/Wild, Early/Night) computed from their code and git history, with a shareable card. Use when asked what kind of coder they are or for a dev personality type.
---

# Dev Personality

A personality-test feel, but every letter is computed from the user's own commits and the code they touched. Each axis is one number with a fixed cut-off, printed next to the letter so people can argue with it. It describes habits, not people, and it is not a psychometric instrument.

This is about coding style. For a yearly recap (streaks, busiest month, top languages) use `dev-wrapped`; for judging commit messages use `commit-roast`.

## 1. Find the repos and the emails

Ask where their code lives and which emails they commit with: work, personal, and the GitHub noreply address (`<id>+<user>@users.noreply.github.com`). Without `--email`, each repo's own `git config user.email` is used, which misses commits made under an old address. Only commits whose author email matches exactly (case-insensitive) count.

## 2. Run it

```bash
python3 scripts/personality.py --repos ~/code --email me@home.dev --email me@work.com
python3 scripts/personality.py --repos ~/code --since "1 year ago" --json        # every raw metric
python3 scripts/personality.py --repos ~/code --svg type.svg                     # 1200x630 card
python3 scripts/personality.py --repos ~/code --svg type.svg --square --theme light   # 1080x1080
python3 scripts/personality.py --repos ~/code --svg type.svg --no-credit         # no "made with agent-skills" line
python3 scripts/personality.py --repos ~/code --md                               # short summary for a post
```

Folders are searched 4 levels deep (`--depth`). Merge commits are skipped, and lockfiles, vendored, minified and generated files are ignored. Exit codes: `0` report written · `1` git missing or the card could not be written · `2` no repos, or no commits by these emails.

## 3. How the letters are decided

Each axis score runs 0-100 toward the first letter; 50 is the cut-off and the first letter wins a tie.

| Axis | Raw number | Cut-off |
|---|---|---|
| **T**idy / **C**haotic | messiness = % of indented files mixing tabs and spaces + 3 × % of lines with trailing whitespace + (median per-file line-length standard deviation − 30, if positive) + % of identifiers in the minority naming style (snake vs camel) per language | Tidy at 20 or less |
| **D**ocumenter / **S**ilent | comment and docstring lines % + 0.25 × % of definitions with a doc comment + 0.25 × % of commits touching README or docs | Documenter at 20 or more |
| **G**uarded / **W**ild | mean of: test files among all files touched (per commit), and % of commits touching a test | Guarded at 20 or more |
| **E**arly / **N**ight | % of commits made 22:00-04:59 in the commit's own timezone | Night above 25 |

T/C and D/S read the code files their commits touched as those files are at HEAD (up to 400 per repo), so a shared file includes teammates' lines. Axes with little data (under 200 code lines, or under 10 commits) are marked "treat as a guess". Details and caveats: `references/sources.md`.

## 4. Present it

Open the card for the user. Lead with the type and its name, then the four axes with their raw numbers and cut-offs exactly as printed, never rounded in their favour. Give the strength and the growth tip from the output; both quote a real metric. Then the flavour stats: average message length, favourite commit verb, biggest refactor (line count), emoji rate.

If an axis sits near 50, say it could flip, and what would flip it ("two more test commits a week would make you a G"). If an axis is marked a guess, say so before celebrating it. If a big vendored folder or someone else's project dominates, rerun with fewer repos.

## 5. Privacy

The card and `--md` show the type, scores, cut-offs and flavour numbers only. Repo names appear only with `--show-repos`. Emails, file paths and commit subjects never appear on the card or in `--md`. The text and JSON output stay local and do include repo names and the biggest refactor's subject. Ask before adding repo names to anything shared: client and employer repos are often confidential.

## 6. Caption for X or LinkedIn

Offer one or two short drafts in the user's own voice, built from the type and one specific number:

> Apparently I'm a TSWN, "The Ghost": tidy code, few comments, 41% of commits after 10pm. The script also says 3% of my files are tests. Working on that one.

Keep it plain: no "thrilled to share", no stacked emoji, at most one or two hashtags. Let the user pick and edit.

## Do not

- Present the type as a measure of skill, seniority or character. It counts four habits.
- Change cut-offs or formulas to land a nicer type; if the user disagrees, show the raw number and let them argue with it.
- Use or mention any commercial personality test or its type names; this skill has its own 16 types.
- Count a repo or an email the user didn't confirm as theirs.
- Post or publish anything yourself. Hand the user the card and the caption.
