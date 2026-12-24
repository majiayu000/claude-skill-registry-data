---
name: code-confessions
description: Ranks a repo's most desperate code comments (sorry, no idea why this works, don't touch, here be dragons, prayers, swearing) and turns the risky ones into fixes. Use when asked for code confessions or the funniest comments in a codebase.
---

# Code Confessions

Developers confess in comments: "sorry", "I have no idea why this works", "do not touch", "here be dragons". This skill finds those confessions, ranks them by a desperation score anyone can recompute, and then takes the ones that point at real risk seriously. Laugh with the comment, never at the person who wrote it.

## 1. Run the script

```bash
python3 scripts/confessions.py                         # current repo, top 10 in the booth
python3 scripts/confessions.py path/to/repo --top 20
python3 scripts/confessions.py . --json                # every confession with score breakdown and actions
python3 scripts/confessions.py . --md                  # markdown table
python3 scripts/confessions.py . --svg confessions.svg # 1200x630 card, dark theme
python3 scripts/confessions.py . --svg confessions.svg --square --theme light --no-credit
python3 scripts/confessions.py . --exclude 'docs/*' --exclude '*.sql'
python3 scripts/confessions.py . --show-names          # authors, @handles, file names on the card: only if asked
python3 scripts/confessions.py . --uncensored          # profanity as written: only if asked
```

Offline and read-only. Inside a git repo it scans `git ls-files` (so `.gitignore` holds) and ages each confession with `git blame` (date only); outside git it walks the folder and every confession is "undated". It skips node_modules, vendor, dist, build, dot-folders, lockfiles, minified and generated files, and files over 2 MB.

What it reads: comment text only, for `#`, `//`, `/* */`, `--` and `<!-- -->` languages. String literals are skipped, and so are quoted text, code spans and URLs inside a comment, so `// show "Sorry, try again"` is not a confession. Consecutive comment lines are read as one comment. Identical comments are listed once with a copy count. Python docstrings count as strings and are missed.

| Category | Examples | Risky |
|---|---|---|
| warning | don't touch this, here be dragons, you have been warned, hours wasted | yes |
| bewildered | no idea why this works, nobody knows, black magic, should never happen | yes |
| hack | ugly hack, quick and dirty, I know this is wrong, kludge | yes |
| temporary | I'll clean this up later, I promise, it's only temporary (when old) | yes |
| apology | sorry, forgive me, not proud of this | no |
| prayer | please work, fingers crossed, dear god, we pray | no |
| despair | WTF, send help, I give up, sigh, this is fine. | no |
| profanity | censored by default: `s**t`, `d**n` | no |

**Desperation score** = the strongest phrase weight in each category, summed, + 1 per extra category + 1 if it shouts (`!!`, `?!`, an ALL-CAPS phrase) + 1 per full year since the line last changed (max 5). A comment is listed when its phrase points reach 3, or reach 2 and it is at least 2 years old. Age amplifies a confession; it never invents one. Every line of the report shows the breakdown. Weights are heuristics, listed in `references/sources.md`.

Out of scope on purpose: a bare `TODO`/`FIXME`/`HACK`/`XXX` marker scores nothing and lint suppressions are ignored; counting and pricing those is `tech-debt-receipt`. Function metrics and naming are `roast-my-code`; commit messages are `commit-roast`.

Exit codes: `0` booth printed, even if empty · `1` the SVG could not be written · `2` path missing or no files with a known comment syntax.

## 2. Read the output before writing anything

Open the top three confessions in their files. If one is a false positive (a comment that quotes a user-facing message, a data table, a word used literally), say so and leave it out, or rerun with `--exclude`. If the booth is empty, say so plainly: "Not one sorry, dragon or prayer in 412 files." Do not invent confessions.

## 3. Hear the confessions

1. The headline exactly as printed: count, files scanned, verdict.
2. The top 5, each as: rank, score, age, `file:line`, the quote as printed (censored), and one line of commentary. Keep every number exact. Example: "#1, score 9, 6.1 years old: *'I have no idea why this works. Please don't touch it.'* Six years of nobody touching it. The prayer worked."
3. The oldest confession if it is not already in the top 5, and the category tally in one line.

Tone: a friendly confessional. The joke is the comment and the situation, never the person. No guessing at who wrote it, why, or how good they are. Authors stay hidden unless the user passed `--show-names` or asked; even then, never rank people by confessions.

## 4. But seriously: the fix list

Take the confessions marked `RISK` (`"risk": true` in `--json`), highest score first, at most five. For each, open the code around the line and write one short item:

```text
1. src/sync/merge.ts:88  "no idea why this works" (6.1y)
   Risk: nobody can say why the retry loop exits; a change here is a blind change.
   Fix: write a characterisation test for the three inputs it handles, then find the reason
   and replace the comment with it.
```

| Category | What to do (`actions` in `--json`) |
|---|---|
| warning (don't touch) | find out what breaks if it changes, write that in the comment, and pin it with a test |
| bewildered (no idea why) | characterisation test first, then work out why it works and replace the shrug with the reason |
| hack | replace the workaround, or write down the constraint that forces it (version, upstream bug, ticket) |
| temporary | it outlived its promise: make it permanent properly or delete it |

Apologies, prayers and swearing are not risks on their own; leave them off the list unless the code next to them is a warning or a hack. Offer to do the first fix, tests before code. Do not edit without a yes.

## 5. Card and caption (optional)

If a card was written, give its path and look at it before suggesting it be shared. It shows the top 3 quotes (5 with `--square`), censored, with score and age; file names only with `--show-names`; authors never. Comments can mention customers, internal hosts or colleagues: if a quote on the card does, rerun with `--exclude` or skip the card. @handles and e-mail addresses are masked by default.

```text
Our codebase has 23 confessions. The oldest says "temporary, I promise" and is 6 years old.
We are fixing the scary ones first.
```

## Do not

- Name, guess at or rank the people behind a confession, or run `git blame` yourself to find them.
- Uncensor profanity or show names unless the user asked for `--uncensored` or `--show-names`.
- Quote code or comments from a private repo in anything meant for posting without the user checking the card first.
- Invent, round or "improve" a score, or present a confession the script did not find.
- Count plain TODO/FIXME markers or lint suppressions as confessions; point to `tech-debt-receipt` for those.
- Delete or rewrite a confession comment as "the fix": the fix is the code and the reason, then the comment can go.
