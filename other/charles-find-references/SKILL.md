---
name: charles-find-references
description: "Finds real, human-made references online for an aesthetic given in words, photos or both: works out what the look is and what it's called, searches Cosmos, archives of named aesthetics and open museum collections, drops AI pictures, and returns a wall of 12 to 16 credited pieces with what they share. Use for references, inspiration, a moodboard or 'more like this'. Recreating a look goes to charles-extract-aesthetic."
compatibility: "macOS or Linux, python3 with Pillow. Best with a browser signed in to Cosmos: Aside's command line (aside), or any browser tool that can run a script in a page. Without either, Cosmos is searched signed out through Google Chrome."
---

# Goal

A wall of 12 to 16 finished pieces, made by people, that share one look, each with its link and credit, and one page that
says what the look is, what it's called and what to search next. It's what a designer opens before starting. The pieces
are other people's work, kept on this computer to look at.

`R` below is `python3 -I <skill>/kit/refs.py`, written out in full in each command (`R -h` lists every job). Work in
`references/<look>/` in the current project, or where the person or the project's instructions say: that's `DIR`.

# Before searching: what may it use?

```
`R sites` says.
├── Cosmos signed in → go
├── Cosmos signed out → ask once, with the line it prints: may it read Cosmos in the browser they're signed in to?
│     ├── Yes → `R allow cosmos`
│     └── No, or nobody there to answer → go on signed out: every Cosmos job is a search, with no `like:` or `photo:`
├── Pinterest on → three of round one's five jobs are `pin:`
└── Pinterest off → leave it off and don't offer it. Only when the person asks for Pinterest: show them the line it
      prints, and `R allow pinterest` on their yes to that
```

Why ask: both sites restrict automated tools, so it's the person's account and the person's call. Why Pinterest starts
off: its terms forbid automated searching, and it can suspend the account. Why it leads round one when it's on: in blind
tests a `pin:` search gave 1.9 good pieces a sheet to a `cosmos:` one's 0.9, and far fewer came back with none.

# Who searches

One fresh agent, on the strongest model the session has (Opus in Claude Code, which the tests ran on), does steps 1 to 7.
Give it this file's path, the request word for word, the photos' paths and `DIR`. It replies in under 100 words, and you
open only `wall.jpg`. Never use a cheaper model, and never split the search between agents. Without an Agent tool, do the
steps here.

Why: quality is decided by whoever looks at the sheets, and cheaper models kept under half as many good pieces on the same
steps. The sheets also stay in the conversation that opened them, and are paid for again at every later message.

**Take each step in one message**, and open a round's sheets together. The whole conversation is read again at every
step: searching in thirty small steps cost nearly twice as much as ten and found no more.

# Steps

## 1. Settle the look

Open the photos once. Before any search, settle these in writing. They open `LOOK.md` at the end:

- **Five things you can see** that make it this look: what the colour does, what the type does, the texture, the layout,
  how pictures are treated. In a look with no type (rooms, clothes, film), use light, material and framing instead.
- **What it's made for:** three to five kinds of thing that usually wear it, like robotics brand guidelines,
  lighting-design competitions or trip-hop sleeves. Why: a search finds things. It can't find a mood.
- **What it isn't:** what shares its subject but not its look.

When the words could mean two looks, write both and split round one between them. The sheets settle it, so don't stop to
ask.

```
Does the look have a name?
├── It sounds like consumer design of an era, 1950s to now (old ads, packaging, record sleeves, toys, software,
│     anything nostalgic) → `R names`. One whose dates and definition both fit → `cari:<slug>` and `boards:<name>` are two
│     of round one's jobs. A near miss → skip it
├── They want pieces from a movement or period before about 1950 (Art Nouveau, Bauhaus, WPA posters) → `open:` jobs are two
│     of round one's jobs. "Like old Danish paintings, but photographs" isn't this: the name finds the paintings
├── They want pictures to publish, whatever the look → every job in both rounds is `open:`
├── It's a style people search for today ("brutalist typography") → the name goes in `pin:` jobs, and Cosmos still gets a
│     description. Pinterest off → describe it
└── None of these → describe it, and never invent a name for it
```

For websites and app screens, one of round one's jobs is a `web:` list from a gallery or archive of real ones
([references/sources.md](references/sources.md), "By hand"), because Cosmos holds mostly details and concepts of them.

Why the name comes first when there is one: a named aesthetic's own archive gave four times the good pieces a description
did, already credited and dated.

## 2. Round one: five jobs in one command

`R go --run DIR "cosmos:..." "cosmos:..." "cosmos:..." "cosmos:..." "cosmos:..."`

Each `cosmos:` job describes one piece you could picture: first the thing it's made for and its scene or decade, then the
two or three visible decisions that matter most.

| Brought the look | Brought something else |
|---|---|
| a black and white architecture exhibition poster, thin black grid lines crossing the whole sheet and running off its edges, large light sans serif title and dates sitting on the lines | logo construction grid poster with huge white squared letters → logo construction sheets |
| a 2000 magazine advertisement, person alone in a modern glass interior, pale cyan daylight, small white sans serif headline | 1990s trip hop album cover, lonely photograph → anything with the word "lonely" on it |
| futuristic sci-fi game branding, matte charcoal and orange, huge squared letters, tiny coded text, schematic lines | octagonal cut-corner typeface specimen, white letters on charcoal → type samples and packaging |

- Five different things it's made for, never five wordings of one. Why: for one look, five wordings of "album cover" found
  nothing, and the first "magazine advertisement" found four.
- No mood words and no bare "texture" or "grunge". They're taken literally.
- No lists of designers on Cosmos: every search naming two or three came back empty. One name works once a caption on a
  sheet has given it to you (`cosmos:Koichi Sato poster`).
- **`pin:` jobs take keywords,** never a description: 6 to 12 of them, the format, what it's made for and the visible things
  (`pin:robotics brand guidelines black orange monospace typography isometric line drawing`). Designers' names do work there
  (`pin:Kazumasa Nagai Mitsuo Katsui poster 1980s glowing light gradient`).
- With photos, one job is `photo:<the most typical one>`, if the person is happy for it to be uploaded to Cosmos.
- `open:` jobs match titles and subjects, so they take plain nouns, never a description: the movement or period, the
  format, and a different subject each time (`open:WPA poster wildlife`, `open:See America travel poster`).

## 3. Look once

Open the five sheets in one message. For each, note the numbers that belong, and the word that took the sheet over when
few do.

## 4. Round two: five jobs built on round one

- **Two searches** rebuilt from the words that worked, on the site where they worked, aimed at what the set still lacks: a
  format, a decade, one of the five decisions.
- **Three `like:<sheet>:<n>`** from your best three finds, on any sheet: each a different kind of piece, each with type,
  layout and a picture in it (for rooms, clothes or film: a whole scene, never a detail). Between equals, a Cosmos one: a
  pin's came back with nothing half the time. Why those: it follows the strongest shape. An abstract one brought phone
  wallpapers, a poster of one big word brought more of that word, and a carousel frame brought grids of thumbnails.
- With a named aesthetic, `cari:<slug>@2` takes the place of one search: page two gave 3 more of one set of 16.
- Websites and app screens: five searches or galleries and no `like:`, which drifts to magazines, type samples and home
  screens.
- Signed out, all five are searches.

Open these five in one message too.

## 5. Shortlist

`R final --run DIR` with your best 20 to 24, which makes two sheets large enough to read the type. Look at each once,
beside the photos or the five decisions, with the size, average colour, credit and link (when it has one) the command
prints, and score each piece:

- **3** belongs. Hang it beside the photos and nobody asks why it's there.
- **2** the same look with one of the five decisions off.
- **1** a neighbour: two or more of the five off, or another look that shares a trait.
- **0** not it.

Drop every 0 and 1. A piece whose reason names two of them off is a 1, even when it's the nearest you found. Drop these
whatever their score:

- **Anything that reads as AI-made:** garbled small type, melted hands or edges. The tool drops what admits it and what
  has ChatGPT's exact picture sizes, and most of it shows neither. An invented event is no tell: designers make posters for
  nothing real all the time.
- **What isn't the piece itself:** a mockup, a print photographed in a room, a grid of several works, a bare wallpaper or
  texture, a type specimen, a tutorial. A real screen in a plain phone frame is fine.
- **What isn't what they asked for:** a painting when they said photographs, a template or a concept when they said real.
  The link usually says so.
- **A remake of someone else's piece.** Keep the original.
- **A fourth piece by one maker,** so one person's habits don't pass for the look. It doesn't apply when the look is one
  maker's or one series.

`R see --run DIR s03:12` opens one picture at full size, when a sheet can't settle it. Three at most in the whole run.
`SMALL` (under 900 px) is no reason to drop a piece: it's still good to look at.

Fewer than eight 3s? One more `go` of three jobs, worded from the captions and formats of the 3s you have (`pin:` ones when
Pinterest is on), and one more `final` for what they bring. Then stop, whatever the count. Never pad: nine that belong beat sixteen with seven that don't. Nothing scores 2 or more?
Save the three nearest as 1s, and say plainly that the look didn't turn up.

## 6. Save

`R save --run DIR "s03:12=3: one glow on black, tiny type, by Koichi Sato" "s07:4=2: right type, too clean" ...`

The 3s, then the 2s, best first, 16 at most unless the person asked for more. A 2 says what's off. End with "by ..." only
when the caption or the piece names its maker. Each `save` writes the whole set, so a second one names every piece again
(`ref` in `refs.json`).

## 7. Finish LOOK.md

Under 40 lines, written once, from the pieces you saved and what the tool printed. Look nothing else up: runs that did
cost nearly twice as much.

- **Name:** the name people search for, or "no settled name", and the nearest ones with how they differ.
- **What holds:** each decision with its count ("one hue plus black: 14 of 16"). Keep the ones in at least two thirds, and
  list what varies. Why: a count shows which part is the look and which was one piece's idea.
- **Who makes it:** the designers and studios named in captions or on the pieces, each with its piece's link.
- **Searches that worked,** word for word, and what it isn't.

# Deliver

Show `DIR/wall.jpg`, then at most five lines: the look and its name, how many 3s and 2s, the three to open first and why,
what was hard to find, and the folder's path. `refs/` holds the full-size files and `refs.json` (score, maker, who posted
it, link, date, licence).

To make a poster in the look, hand over to charles-create-graphics. To learn it well enough to make new pieces, hand
its 3s to charles-extract-aesthetic as its set.

# Rules

- **Credit only what's shown.** `posted_by` is the account that posted a piece, often not its maker. Name a maker only when
  the caption, the piece or its source page does.
- **Never sign in, answer a bot check, or read what a site blurs or hides.** The site has said no. Ask the person to sign
  in, or go elsewhere.
- **Never upload a photo without the person's yes,** or one the project's instructions keep on this computer.
- **Never commit, post or publish the pieces, or train a model on them.** For pictures to publish, use `open:` jobs only
  and give each one's licence.
- **The tool stops at 16 site pages a run.** Pass `--more` only when the person asked for more.

[references/sources.md](references/sources.md) says what each source is best at, how to read a site with a browser tool
when there's no Aside, and where to look by hand for websites, app screens and historical originals.
