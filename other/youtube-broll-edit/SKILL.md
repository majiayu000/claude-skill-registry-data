---
name: youtube-broll-edit
description: Edits a talking-head YouTube video that cuts away to whatever is being described. The person is on camera most of the time; when they name an app, article, dashboard or price, the real page fills the frame while the voice carries on, and it moves with the words. It zooms to the feature, highlights the phrase being read, clicks the button, or counts a number up. In between are punch-ins and a line or figure beside the speaker. Use for "add b-roll to my YouTube video", "cut away to the website when I mention it", "show the app while I talk", "news or software walkthrough edit". Not for plain talking (youtube-simple-cuts), opening hooks (youtube-hook-intro), full graphics (youtube-full-edit) or faceless vertical video (faceless-broll-reel).
---

# YouTube b-roll edit

The picture follows the conversation. When someone says "this is the menu page", the viewer is looking at it a beat later. When they say "order by
noon", that line is already highlighted. When they move on, we are back on their face. It should feel edited by someone who listened.

## Needs

A style on top of **youtube-full-edit** (setup, transcript, cut validator, voice chain, renderer, screen captures, sounds, delivery) that reuses
**youtube-simple-cuts**'s workflow: the base is rendered once and every cutaway is a short clip laid over it, so a 40 minute video still renders in
reasonable time. Install both, run `youtube-full-edit/scripts/setup.sh` once, and read `youtube-full-edit/reference/pipeline.md`, then `reference/style.md` here. macOS,
`ffmpeg`, Node and the Python environment are listed in youtube-full-edit.

See the style first. This builds 40 seconds of invented lines with a stand-in for the footage:

```bash
python3 ~/.claude/skills/youtube-broll-edit/scripts/broll_template.py --snap
```

## The look

1. **The person on camera 70 to 85 % of the time.** Hard punch-ins at head jumps, a slow push-in on the line that is the point.
2. **Cutaways, 4 to 15 s,** full frame, the voice continuing.
   - `cutaway()`: a real capture in a browser or app frame over blurred footage, with `zoom`, `highlight`, `circle`, `scroll` and `focus` beats, each landing
     on the spoken word.
   - `scene()`: a full-frame moment that is not just a page. `click_demo` (a pointer crosses the page and presses a button on the word),
     `screen_change` (the old page steps back, the new one comes up in front), `count_up` (a number counts to its value on a card).
3. **Side moments, 2 to 5 s:** a line or figure in the column beside the face, and the camera slides the person over to make room (`side()`).
4. **Density:** a cutaway every 30 to 90 s, a side moment every 20 to 60 s, never both at once. Leave plain talking between them.
5. **Calm motion.** Eased zooms, no shakes, no flashes. The cutaway entrances are the transitions, plus an occasional `soft_blur` at a topic change.
6. **Real things only:** real pages, real logos, the phrases actually being read.
7. **Sound:** a whoosh into each cutaway (-30), marker on highlights, scribble on circles, a tick on clicks, a pop on side moments. No music unless asked.
8. **No burned-in captions.** Ship the .srt.

## Steps

Paths and variables are the ones in youtube-simple-cuts (`$W` is `~/reels/<project>/work`, `$P` the project folder).

1. **Ingest, transcribe, cut and score head jumps** exactly as youtube-simple-cuts steps 1 and 2 (leave `min_sil` at its default for a tighter pace).
2. **Beat sheet.** Read the transcript and mark every moment that names something showable: start and end phrase, what to show, the beats and
   their words, the capture command. Show the person the list, and any pages you would capture, before capturing.
3. **Capture** (youtube-full-edit's `reference/screens.md`). Public pages only; ask for a recording of anything behind a login.
4. **Build:** copy `scripts/broll_template.py` to `$W/build.py`, replace the beats, run `python3 $W/build.py $W`. It writes `$W/plan/plan.json` and one composition
   per insert in `$P/gfx/inserts/`.
5. **Base:** `$T/render "$SRC" "$W/edl.json" "$P/gfx/base.mp4" "$W/plan"`. The camera slides are baked in, so render it again if you move a side moment.
6. **Check:** `python3 $W/build.py $W --snap`. Every annotation lands on readable text (24 px or more at 1080p), nothing private shows, side moments
   never cover the face.
7. **Finish:** `python3 $W/build.py $W --render --assemble "$P/final/my-video.mp4"`.
8. **Deliver** the mp4, the .srt (`captions.py`) and chapters. With an opening from youtube-hook-intro: `inserts.join([intro, body], out)`.

Show a 1 to 2 minute sample with one `cutaway` and one `scene` before the full render. For a video under about 3 minutes you can put everything in one
composition with `ytkit.Comp` instead.

## Making pictures

This style can make its own pictures with an image model, through `~/.claude/skills/reels-shared/tools/picture.py` (Gemini or OpenAI key) or
an image tool already connected to Claude. Read `~/.claude/skills/reels-shared/docs/pictures.md` first: say the count and get a yes before spending.

- **Make:** a b-roll card, when there is no real screen or footage.
- **Look:** "natural documentary photo, available light".
- **Options:** `--shape 16:9`.

## Files

| Path | What it is |
|---|---|
| `scripts/broll_kit.py` | `BrollEdit`: everything in `RawEdit` plus `cutaway`, `scene`, `side` |
| `scripts/broll_template.py` | the worked example to copy (its sample transcript lives in youtube-simple-cuts) |
| `reference/style.md` | the rules in detail |
| `youtube-full-edit/scripts/fx/README.md` | every effect `scene()` and `side()` can use |
