---
name: kid-news
description: This skill should be used when writing or checking an entry in apps/porthole/news.toml, when a feat PR needs its "Kid news" section, or when someone asks what kids will see after an update, "New for you", or the red dots on games and buttons.
---

# Write a Kid news entry

After an update each kid sees one card for every game that has something new, and a red dot stays on it until they look.
The dots work only while they are rare and always lead to something.

## Does it earn an entry?

Ask whether a kid would notice it and want to go and find it. A new game, a new thing to do, or new things to find do. A
fix, a speed-up, a setting, anything for grown-ups, or a change they will see anyway does not. When in doubt, leave it
out and write `none: <why>` under `## Kid news` in the PR body.

## Write it

Copy the shape of the last entry in `news.toml`; its header explains each field.

- `size`: `game` for a new game, `big` for a new thing to do, `new` for more things to find.
- `spot`: only when the new thing starts from a button. The game must ask for the dot by that name, or lint fails.
- `text`: what the kid can now do, in two to four plain words a six-year-old reads alone. One `!` at most, no emoji.
  "Puzzles win hats!", not "Added a puzzles mode". Never "update", "fix", "new version" or other words about software.

**Append only.** An entry's place in the file is its number on every board. To take one back, add `gone = true`. Its
text may be reworded; nothing else may change.

Run `python3 tools/news.py` in `apps/porthole`, then `make lint` there.
