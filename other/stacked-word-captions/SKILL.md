---
name: stacked-word-captions
description: Turn 12 to 30 seconds of talking to camera, plus two or three b-roll clips, into a clean text-only 9:16 reel. Every spoken word appears in white Inter Bold with a soft grey fall, one at a time just above the head, swapped hard on the voice. In about half the shots the words pile up instead, big lines sliding in one by one and squeezed until they touch. The whole frame is always zooming slowly, and one hero word goes bigger. No cards, icons, colour, music or sound effects. Use for "one word at a time above my head", "stacked captions" or "plain white word captions". Not for glowing keywords (glowing-keywords), a spotlight look (dark-spotlight-text), app windows (big-word-app-cards), graphics above the speaker (split-screen-whiteboard), videos with no speaker, or 16:9.
---

# Stacked word captions

White words with a soft grey fall toward the baseline, squeezed together, on footage that never stops moving. `docs/style.md` has every number, what must stay the same and what should change. Read it before the first edit.

## Needs

- macOS: Apple Vision cuts out the head, so Xcode's command line tools (`swiftc`) are needed, plus ffmpeg and Node 22 or newer.
- `install.sh` from this repo makes the Python environment (`~/.cache/reels-edit/venv`); `REELS_PYTHON` points the tool at another one.
- HyperFrames 0.10.41, fetched with npx on the first build, and an internet connection at build time (the animation library loads from a CDN).
- One talking clip with clear wall above the head, and b-roll that shows what is being said.
- Optional: DeepFilterNet at `~/.cache/deepfilternet-venv/bin/deepFilter` to remove room noise. Without it that step is skipped.

The tool does all the work from two small files. There is no per-video code.

```
T=~/.claude/skills/stacked-word-captions/tools/tight
$T new my-reel TALK.MOV --broll A.MOV B.MOV      # clips are only read
$T listen my-reel                                # transcript.txt with times
$T broll my-reel                                 # qa/broll_*.jpg to pick moments from
   ... write the shots into reel.json
$T cut my-reel                                   # also writes type.json, one word at a time
   ... group words into stacks in type.json
$T build my-reel && $T check my-reel && $T sheet my-reel
$T render my-reel && $T verify my-reel
$T go my-reel                                    # or all of those, cut to verify, in one go
$T deliver my-reel [folder]                      # default: final/ in the project
```

A bare project name goes in `~/reels/<name>` (`REELS_HOME` changes the folder). Heavy steps take turns, so two never run at once. Run `listen`, `cut`, `render` and `go` in the background. Shots that did not change are not cut again.
`examples/feed-the-starter/` has the two files of a made-up reel: copy their shapes, with your own clips, takes and words.

## 1. Pick the words

- 12 to 30 s, 4 to 7 shots of 1.5 to 4 s, one complete thought. Open on a line that makes sense cold.
- Use the last complete try of a line. Start and end each take in a real pause. `cut` trims the silence, and says so if a take may start or end inside a word or holds a long pause.
- End on a finished sentence, and add no call to action that was not said.
- Put the speaker on camera for the first and last shot and b-roll on one to three between.

## 2. reel.json

```json
{"title": "...", "talk": {"talk-1": "/path/talk.mov"}, "broll": {"desk": "/path/desk.mov"},
 "speed": 1.08, "join": "soft", "grade": "natural",
 "shots": [
  {"id": "a", "take": ["talk-1", 2.00, 6.05], "cam": "pull"},
  {"id": "b", "take": ["talk-1", 8.10, 10.20], "over": ["desk", 7.4, 1], "cam": "drift",
   "frame": {"zoom": 1.2, "x": 0.56, "y": 0.46}, "hide": [[0,0.31],[0.47,0.32],[0.47,0.47],[0,0.6]]}
 ]}
```

| Key | What it does |
|---|---|
| `take` | clip, start, end in source seconds |
| `over` | b-roll clip, start, speed. The voice carries on |
| `cam` | `pull` (first shot), `drift` (calm), `punch` (with a hero word), `push` (last shot) |
| `frame` | `zoom`, and the point `x`, `y` (0 to 1) to centre on. Talking shots frame themselves on the face |
| `hide` | corners (0 to 1 of the source picture) to blur, for anything private on a screen. Still shots only |
| `hold` | seconds kept after the last word, so a strobe or the ending can be read |
| `shade` | darkness behind the words above the head, .2 by default, 0 for none |
| `cam_at`, `cam_len`, `cam_to` | when the move starts, how long it takes, how far it goes. A shot over 4.5 s needs a longer `cam_len` so it never stands still |
| `sheen` | how grey the letters get at the baseline, 0 to 1. Default `0.4`. `0` is flat white. Above `.5` the words sink into dark b-roll |
| `grade` | `natural`, `film`, `none`, or `light` for one shot: lifts a pale b-roll surface to near white so dark `diff` type reads |
| `y` | middle of the words on this shot |
| `join` | `soft` or `cut` |
| `fix` | words the transcript gets wrong: `{"CHA GPT": "ChatGPT"}`. Read transcript.txt for them |
| `names_said` | names to expect, as a hint for the transcriber: `"HyperFrames, FFmpeg"` |
| `music` | off. `{"file": "...", "from": 0, "lufs": -34}` adds a quiet bed |

**Pick b-roll that shows the line.** For each line, name what a viewer should see, then look for that action before settling:

- A verb that is said, done by hands or a body: "ask a question" is hands typing, "plan it" is writing on a whiteboard, "give it tools" is unpacking a box.
- The action lands on its word. Set the start so the key moment (the box comes up) falls on that word, using the word times `cut` prints.
- Each b-roll shot is a different place, distance and light from the one before it and from the talking shot. One "person at a desk" at most.
- Something moves the whole time. Still hands or a locked screen is not a shot.
- Clean, plain space where the words go. Put `y` there, and keep the words off hands and faces.

Look through the b-roll at full size first. Keep keys, chats, client names, private links and email addresses out of frame: crop with `frame` or blur with `hide`.

## 3. type.json

One list a shot, in the order things are said. Every spoken word must be covered, and the tool stops if the count is off.

```json
"a": [{"one": "Most"}, {"one": "home"}, {"stack": [["a", "rye"], "bread", "recipe."]}],
"c": [{"one": "That"}, {"one": "is"}, {"hero": "luck.", "out": "strobe"}]
```

- `one`: a word, or two short ones (`"of the"`). `hero`: the one big word.
- `stack`: lines. A line can be a list, and its parts then arrive on their own words. `lay` is `centre` or `stagger`, `from` is `below` or `above`, `ink` is `white` or `diff`, `out` is `strobe`. `size`, `y`, `x` (a shift for each line) and `lead` override the defaults.
- `skip`: a number of spoken words that are not shown. Rare.
- `n`: how many spoken words a group covers, when the screen says it another way (`{"one": "$1,300", "n": 3}`).
- Stacks: two lines above the head (a third leaves the safe area), up to five on b-roll. End on the word that matters.
- A strobe needs .7 s after the last word. The tool warns; add `hold`.
- `diff` only over a light, plain surface, with `"grade": "light"` on that shot. On mid grey it turns pale and unreadable. Never over a person.
- Four lines or more of small words read better with `"lead": 0.67`.

## 4. Look before rendering

`check` fails on renderer errors, words over a face, and words outside x 100 to 980, y 270 to 1590. `sheet` writes three pictures to `qa/`: every word group, how each stack arrives, every cut. Open all three. Look for a word hard to read, a stack hidden by the head, an odd edge round the hair, and b-roll with nothing happening.

Then render, `verify`, and open `qa/final_film.jpg` and `qa/final_cuts.jpg`. `verify` transcribes the finished file and compares it to the words on screen, and checks that every cut lands on its frame, plus length, loudness, peak and black frames. Sound is measured, so say that it was not listened to.

## Do not

- add a second font, colour, box, icon, emoji, sound effect or music by default
- fade or move single words
- put words on the face or chest
- run every shot as a stack, or give every line a strobe

## Making pictures

This style can make its own pictures with an image model, through `~/.claude/skills/reels-shared/tools/picture.py` (Gemini or OpenAI key) or
an image tool already connected to Claude. Read `~/.claude/skills/reels-shared/docs/pictures.md` first: say the count and get a yes before spending.

- **Make:** a b-roll still, when there is no footage of the thing.
- **Look:** "natural documentary photo, available light, shallow depth of field".
- **Options:** `--shape 9:16`.

## Files

```
tools/tight          every step (`tight` alone prints help); tight.py is the code, pmatte.swift the cutout
engine/              tight.css, tight.js (the camera and the words)
docs/style.md        the look in numbers, what breaks
assets/              Inter (open licence)
examples/feed-the-starter/   reel.json and type.json of a made-up reel
```
