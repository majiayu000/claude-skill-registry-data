---
name: motion-deck
description: Use when asked to make a talk, keynote, presentation or slide deck to present - especially an animated, impressive or "wow" one - or to turn notes, documents or data into one; not when a PowerPoint, Keynote or Google Slides file is wanted, new or existing. Builds a self-contained web deck that runs on localhost - choreographed motion on every slide, 3D turns between acts, a three.js background, presenter keys and a synced presenter window, PDF and offline copies - checked with headless-Chrome stills and films.
---

# Animated web decks

The deliverable is a deck folder:

- **The deck:** `index.html`, the engine, `deck.css` and `deck.js`.
- **Sources and outline:** `facts.json` (every number with its source) and `outline.md`.
- **Evidence:** `shots/`.
- **Fallbacks:** `deck.pdf` and an offline copy.

It is served on localhost, with libraries pinned on jsDelivr: nothing to install, nothing to build. The model is Brandon Thomas's ArtCraft talk deck (AI Engineer CODE Summit 2026):

- every slide moves, and the motion has a job;
- each act has its own world;
- the deck turns in 3D between acts;
- real artefacts appear in windows and cards;
- presenter keys are on screen.

`<skill>` below means this file's folder. Its parts:

- `scaffold/`: the starter deck;
- `engine/`: the runtime, copied into every deck;
- `patterns/`: a working gallery of 21 slide patterns, which doubles as the engine self-test;
- `tools/`: `new_deck.py`, `shoot.py`, `serve.py`, `vendor.py`, all Python 3.8+ standard library, and their tests in `test_tools.py`;
- `references/`: the details, one file per phase.

## Ask only what you can't work out

Settle three things before building:

- the audience and the length in minutes;
- where the facts come from (files, URLs, notes) and anything that must be shown;
- where to put the deck.

Ask only for what the request and its sources don't answer. When told not to ask, or when no one can answer (an unattended run), use the defaults and keep going:

- a technical audience;
- 12 minutes;
- a new folder named for the talk in the current project.

Write the defaults at the top of `outline.md` and list them in the report.

## Non-negotiables

1. **Facts before slides.** Every number and named fact on a slide comes from `facts.json`, with its source (`file:line`, or a URL and the date read) and a tag: STATED, INFERRED or ASSUMED. Each slide repeats the source in a `.src` line. Never invent a number; leave out what you can't source. `--check` warns on a figure it can't find in `facts.json`.
2. **One claim per slide, written plainly.** The headline states it in 10 words or fewer, as a fact with its number where there is one. Banned on slides:
   - slogans and rhetorical triplets;
   - "X, not Y" taglines;
   - metaphors;
   - hype words and em dashes.

   The bar is an engineer's design review, not a launch video (`references/story.md` §5). Keep visible text short (the check warns past 70 words). Every slide has speaker notes that open with a bridge from the slide before.
3. **Motion has a job.** Take it from `references/motion.md`:
   - count for numbers;
   - draw for emphasis;
   - cascade for proof;
   - steps or swap for sequences;
   - lines for headlines.

   Each act has one signature moment, with quieter slides between. Never add motion only to decorate.
4. **A world per act.** Each `data-section` is an act. Give it the world that fits its mood (paper, night, blueprint, sunrise); the deck turns like a cube between acts.
5. **Evidence, not decoration.** Real file excerpts in `.window`s, real commands, real numbers. No stock photos, no emoji, no fake product screenshots. The look is minimal and tech-forward:
   - one type system, Geist and Geist Mono;
   - the accent on one phrase, on about a third of the slides at most;
   - no serif italics, ghost numbers or scribbles (`references/design.md`).
6. **The engine is copied, not edited.** Deck styles go in `deck.css`, custom motion in `deck.js`. Never change the engine while making a deck: not the deck's `engine/`, and not the skill folder, which every deck shares and which may be the live copy of a versioned harness, such as `~/.claude/skills/`. If the engine seems to need a fix, work around it in `deck.css` or `deck.js` if you can, and put the proposed fix and the failing check in the report. An engine fix is a task of its own, made with the user's yes in a clone of the skill's repository (`references/engine.md`).
7. **Verify before you claim.** `shoot.py --check` must pass, and you must look at the stills of every step. Report what you checked and what you could not.
8. **Keep it local.** Decks about private work stay on localhost. Publishing (artifacts, hosting, GitHub) needs the user's yes.

## Workflow (each phase ends with a gate)

**0. Set up.**

```bash
python3 <skill>/tools/new_deck.py <deck>
python3 <skill>/tools/shoot.py <deck> --check
```

`new_deck.py` copies the scaffold and the engine; use it, not `cp`, since it works under strict permission rules. Run every tool as one plain command with absolute paths. Chains like `cd … &&` and shell variables get refused by strict permission rules. Gate: the report prints, and the only problem is the scaffold's TODOs.

**1. Facts** (`references/story.md` §1). Read every source end to end and fill `facts.json`. Gate: every number you plan to show is in it, tagged and sourced.

**2. Outline** (`references/story.md`, `templates/outline.md`). Write `<deck>/outline.md`:

- the acts, each with its world and signature moment;
- one row per slide: claim, pattern, motion and steps, facts, seconds;
- the bridges between slides;
- the time against the slot.

Gate: it reads as a story out loud, and it fits the time.

**3. Build** (`references/patterns.md`, `design.md`, `motion.md`, `engine.md`). For each slide:

1. Copy its pattern from `<skill>/patterns/index.html`.
2. Write its text from the outline and `facts.json`.
3. Add its notes.

Replace or delete every scaffold slide. Gate: `shoot.py <deck> --check` passes: no TODO, nothing outside the safe area, no page errors.

**4. Look** (`references/verification.md`). Run `shoot.py <deck> --steps` and read `shots/contact.png`, then each slide's last still. Fix what looks off, and repeat. Film each signature moment and act transition (`--film N.k`, `--film N.0 --from N-1`), and read each film's strip, `film-…-strip.png`. It holds every frame with its time; the animated PNG shows only its first frame when read. Gate: every step looks right, and the strips show the motion you meant.

**5. Package.**

- `shoot.py --reel --max-steps 2` and `shoot.py --pdf <deck>/deck.pdf`;
- `vendor.py <deck>`, then `shoot.py <deck> --page index.offline.html --check --offline`.

Keep `shots/` small, ideally under 40 MB: every recorded frame is a PNG. Gate: all pass.

**6. Report** (`templates/report.md`). Cover:

- how to present it;
- the story in one paragraph;
- the checks with their summary lines;
- the facts tagged INFERRED or ASSUMED;
- what wasn't checked.

Score the deck against the bar in `references/verification.md` first.

## Commands

| Command | Does |
| --- | --- |
| `python3 <skill>/tools/new_deck.py <deck>` | a new deck from the scaffold and engine; `--update-engine` refreshes an existing deck's engine |
| `python3 <skill>/tools/shoot.py <deck> --check` | errors; safe area and cut-off content at every step; piled-up windows or tiles; empty clicks; notes; words; figures missing from `facts.json`; background; leftover TODOs; and a controls self-test (every step forward and back, grid, B/T/A, help, presenter sync and its → key). Writes `shots/report.json` |
| `python3 <skill>/tools/shoot.py <deck> --steps` | a still of every step, plus `shots/contact.png` |
| `python3 <skill>/tools/shoot.py <deck> --spec 5.2@0.4` | a still of one moment |
| `python3 <skill>/tools/shoot.py <deck> --film 5.2` or `--film 6.0 --from 5` | frames of one step or one transition: an animated PNG, and a strip of every frame to read |
| `python3 <skill>/tools/shoot.py <deck> --reel [--max-steps 3]` | the whole deck click by click: `shots/reel.png` |
| `python3 <skill>/tools/shoot.py <deck> --pdf <deck>/deck.pdf` | one page per slide, every step shown |
| `python3 <skill>/tools/vendor.py <deck>` | offline copy: `vendor/` and `index.offline.html` |
| `python3 <skill>/tools/serve.py <deck> --port 8000` | present at http://127.0.0.1:8000 with caching off |
| `python3 <skill>/tools/shoot.py <skill> --page patterns/index.html --check` | the engine self-test (its evidence goes to a new temp folder each run, named on the first line, never into the skill); after an engine change, run it from the copy you changed (`references/engine.md`) |

## Reference docs: read the one for the phase you are in

| Doc | Read it for |
| --- | --- |
| `references/story.md` | facts.json, slide counts by minutes, arcs, headlines, notes and bridges, the outline |
| `references/patterns.md` | which pattern for which content, and where its markup is |
| `references/design.md` | worlds, type roles, layout and the safe area, colour, framing evidence, avoiding the generic AI look |
| `references/motion.md` | the animation vocabulary and what each is for, timing, steps, transitions, the motion budget, hooks |
| `references/engine.md` | every attribute, key, URL parameter and API call; load order; adding a library |
| `references/verification.md` | the check, stills, films, reel, PDF, offline; the bar to score against; the report |
| `references/pitfalls.md` | symptom → cause → fix |

## Pitfalls that cost the most time

1. **A hidden browser pane pauses animation.** Judge motion from `shoot.py` stills and films, not from pane screenshots.
2. **Fonts must load before a slide is built,** or SplitText breaks lines wrongly. The engine waits for the `--font-*` families; add new fonts there.
3. **A typo'd `data-step` adds empty clicks,** because the engine grows a slide's steps to the highest number it finds. `--check` warns "click k shows nothing".
4. **Hooks must use reversible tweens** (`to`, `from`, `set` with `attr`), never `call()`, or stepping back breaks.
5. **Text in the chrome bands** (the top 96px and bottom 80px) fails the check. Shorten it; don't shrink the type below the roles in `design.md`.
6. **Venue Wi-Fi:** always make the offline copy and the PDF.
