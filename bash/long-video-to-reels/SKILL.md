---
name: long-video-to-reels
description: Turn a long talking video (YouTube video, podcast, course lesson, phone clip) into finished 9:16 reels, shorts or TikToks. Finds the strongest 25-60 second moments in the transcript, cuts them tight without clipping a word, then adds word-timed captions, a split layout with the speaker in a rounded band under animated graphics (real logos, counters, checklists, app windows, screenshots), punch-ins and quiet sound effects. A check pass re-transcribes the result before it is delivered. Colours, fonts and caption style come from a small brand file. Use for "make reels from this video", "clip this podcast", "find the best moments", "cut shorts", "vertical clips with captions". Also the engine under paper-pop-out and demo-board-shorts. Not for whole 16:9 videos (youtube-full-edit) or videos with no speaker (narrated-motion-graphics).
---

# Long video to reels

A long video goes in. Three to five vertical reels come out, each built from one moment. The look:

- the speaker full-frame, morphing to a split layout with graphics on top;
- a first frame that already has the hook on it;
- captions that land on the spoken word;
- a counter for every spoken number, a real logo for every tool named;
- a check that fails the reel if a word was clipped.

Read `reference/style.md` before you design a reel.

## Needs

- **macOS**, with the Xcode command line tools (`xcode-select --install`), Node 22+, Python 3 and `ffmpeg` on the PATH.
- The repo's `install.sh` run once. It installs `reels-shared` (sounds, music, film burns, the phone checker) and the Python in `~/.cache/reels-edit/venv`.
- HyperFrames and its own skills. Commands here use `npx --yes hyperframes@0.10.41`.
- `motion-toolkit` from this repo (inlined into every reel, for custom motion).
- Once per machine: `bash ~/.claude/skills/long-video-to-reels/scripts/setup.sh`. It builds five small Swift tools into `~/reels/_tools`. On macOS 26 and newer, transcription uses Apple's on-device recognizer. Older versions use faster-whisper.

## Where things go

Everything lives in `~/reels` (set `REELS_HOME` to move it):

| Path | What |
|---|---|
| `~/reels/<video>/` | one folder per long video: `source.json`, `audio.wav`, `env.txt`, `words.jsonl` |
| `~/reels/<video>/reels/<nn-slug>/` | one reel: `keep.json`, `reel.py`, `edl.json`, `words.json` |
| `~/reels/<video>/reels/<nn-slug>/video/` | its HyperFrames composition |
| `~/reels/<video>/final/` | finished files |
| `~/reels/_graphics/_library/` | logos and GIFs shared by every reel |

## The look

1. **Two layouts, morphing.**
   - **full**: the speaker fills the 9:16 frame. Use it for the hook line, emotional lines and the payoff. On this shot it's captions and subtle camera motion only.
   - **split**: the speaker sits in a rounded band at the bottom, under an accent line. The graphics slot above sits on a frosted, darkened copy of the footage.
   - Switch every 6-10 s. The morph is 0.62 s and eased, with a soft whoosh.
2. **Frame 0 has a hook.** The hook title and a first figure are on screen at the first frame. If no spoken line is a strong enough opener, write a text hook (8 words or fewer, taken from the reel's own payoff), open on the payoff figure for 1.5-2.5 s, or both (`reference/moments.md`).
3. **Show, don't type.** Every point gets a figure of the thing itself: notification banners for "my phone never stops", a checklist for steps, an odometer for a number, a live table for orders. Use real logos when a tool, site or product is named, and for the best-known examples of a category that is only described.
4. **One set of words on screen at a time.** Captions stop under big text that says the same words. `r.one_liner(...)` does this itself; `title(...)` and `checklist(...)` take `mute=True`. Small labels on figures are fine.
5. **Words land on their onset, never early.** `reel_cut.py` re-times every word from the audio. A caption line never runs through a layout morph.
6. **Camera.** Every jump cut gets a punch in or out as a motion: `auto_punch` eases it over 0.5 s, starting just before the cut. A slow push-in on the payoff. At most one shake and one light hit per reel, on the graphics, never on the speaker.
7. **Full-screen scenes** (`scripts/scenes.py`). In a longer reel, two or three times, take the whole frame to explain a process while the voice carries on. Busy figures go here, not in the slot.
8. **Reaction GIFs** on punchlines, 1-3 per reel. Optional: needs a free Giphy key the user adds.
9. **Sound.** Quiet pops, dings, ticks and whooshes from the shared kit. Music only when asked. The mix ends at -14 LUFS (`reference/sound.md`).
10. **Brand.** Orange, Montserrat and one Helvetica Neue italic accent by default. Six presets ship in `brands/`; `reference/brand.md` shows how to write your own.

## Steps

Commands and gotchas are in `reference/pipeline.md`. The figures are listed in `reference/components.md`.

1. **Ingest.** `scripts/ingest.py <video> <work>` reads any source (camera or phone, any shape or frame rate), finds the mic channel and writes the word timings. Pass `--lang` for a language other than US English.
2. **Brand.** Pick a preset or write `<work>/brand.json`. Ask for the colours and fonts if you don't know them.
3. **Find moments.** `scripts/moments.py <work>` writes `reels/moments.md`. Read every sentence, then pick 3-5 moments with `reference/moments.md`. Show the user the shortlist before cutting: hook line, payoff line, length, why it works, and 2-3 hook options.
4. **Cut.**
   - Write `reels/<nn-slug>/keep.json` as word ranges. Open on the strongest short line, reorder, drop generic lines.
   - `scripts/reel_cut.py <work> <reel>` must print `validation problems: 0`. Pin any flagged cut by hand after looking at the envelope.
   - Fillers ("um", "uh", "er", "hmm") and small stutters ("the, the") come out by themselves. "very, very" stays.
   - Cuts inside a sentence are marked soft, and the camera doesn't punch on them.
5. **Design.** Copy `scripts/reel_template.py` to `<reel>/reel.py`. Declare the layouts first, then anchor every beat with `r.at("spoken words")`. It warns when a phrase repeats; pass `after=`. Run it.
6. **Base footage.** `render_reel` cuts the footage (`base.mp4`) and mixes `edit_audio.wav`. After a sound-only change, rerun it with `audio` as the last argument: seconds instead of a full render.
7. **Check.**
   - HyperFrames `check` and `snapshot` at the times in `snaps.txt`, then `vgrid` for a contact sheet with the safe zones in red. Look at every tile.
   - Run `reels-shared/tools/phoneview.py` on the same frames: it shows each one as a phone shows it.
   - Nothing covers the face. Every word, logo and card edge is inside x 100-980 and y 270-1590, and under x 890 below y 1150. No overlaps. Logos are right. Text is big enough for a phone.
   - Check the audio before the slow render (the pre-QA step in `reference/pipeline.md`).
8. **Render** with HyperFrames (1080x1920, 29.97 fps).
9. **Finish.** `scripts/finish.sh` adds the audio and runs `scripts/qa.py`: size, frame rate, loudness, and a fresh transcription that fails on a clipped or leaked word at a cut. It copies the file to `final/` only on a pass.
10. **Hand over** the mp4, a cover-frame time and a short post caption: the hook first, 2-3 plain sentences, 3-5 hashtags.

## Several reels from one video

Keep the look the same and design each reel's figures and media from what that reel is about: a trip gets a map and footage, a history gets a year counter, a website gets a recording of the site. Three reels with the same moves in the same order look like one template.

For clips from a long talk, a lighter treatment often works best: no fillers, short pauses, full frame, blur-in captions just above the head, `auto_punch(0.10)`, and a few short `r.image` splits of real media. For captions above the head set `r.cap_y["full"]` to a line that clears the top of the hair in the tightest punch-in frame.

## Styles on this engine

A style is a `Reel` subclass that changes the layout hooks in `reelkit.py` (`reference/components.md`, "Style hooks"). Two ship in this repo:

| Skill | Look | Use for |
|---|---|---|
| `paper-pop-out` | speaker on warm paper with the head breaking out of the band, b-roll cards, a new picture every 2 s | fast reels about tools, sites and products |
| `demo-board-shorts` | recreated app screens on one board above the speaker, the camera flying between them | scripted tips, how-tos, tool demos |

## Motion

`reelkit.py` inlines `motion-toolkit/ae-motion.js`, so `window.AE` is there for any JS you add with `r.raw(html, js)`: `AE.keys` (keyframes with a curve per segment and motion blur), `AE.spring`, `AE.camera`, `AE.textRange`, `AE.matte`, `AE.trim`, `AE.tx` (speed-matched transitions). Read the `motion-toolkit` skill before writing new figure motion. Procedural code goes through `AE.drive`, not `onUpdate`, so out-of-order frame renders stay right. Never animate letter-spacing or anything that changes a word's width.

## Working with the user

- Make one reel first and wait for notes before batching the rest.
- Keep their standing notes in `~/reels/notes.md` (words to spell right, brand file, preferences) and read it before each edit.
- Ask before downloads and before anything that costs money. Logos of tools the speaker names come from Simple Icons through `fetch_logo.py`; look at each one.
- Keys are theirs to add in `~/.config/long-video-to-reels.env`. Never ask for a key in chat.
- Keep private things off the screen: emails, phone numbers, customer names, addresses, revenue, API keys.
- Captions say what was said. On-screen claims never go beyond the speaker's words.

## Making pictures

This style can make its own pictures with an image model, through `~/.claude/skills/reels-shared/tools/picture.py` (Gemini or OpenAI key) or
an image tool already connected to Claude. Read `~/.claude/skills/reels-shared/docs/pictures.md` first: say the count and get a yes before spending.

- **Make:** a figure or b-roll still for a line that has no real picture.
- **Look:** "natural photo, soft light, one clear subject".
- **Options:** `--shape 4:3`.

## Files

- `reference/`: `moments.md` (picking), `pipeline.md` (commands, gotchas), `style.md` (layout, type, motion), `components.md` (figures), `screens.md` (screenshots and recordings), `brand.md`, `sound.md`.
- `scripts/`: `setup.sh`, `ingest.py`, `moments.py`, `reel_cut.py`, `retime.py`, `reelkit.py`, `reel_template.py`, `scenes.py`, `screenkit.py`, `render_reel.swift`, `vgrid.swift`, `ocr.swift`, `capture.mjs`, `fetch_logo.py`, `fetch_gif.py`, `music.py`, `qa.py`, `finish.sh`.
- `brands/`: `studio`, `cobalt`, `bold`, `minimal`, `warm`, `neon`.
