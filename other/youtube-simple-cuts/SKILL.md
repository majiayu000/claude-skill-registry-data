---
name: youtube-simple-cuts
description: Edits a long talking video so it still feels raw. The person fills the frame, false starts and dead air come out, and visible jump cuts alternate a hard punch-in and punch-out. The only extras are a calm dissolve at a topic change, an occasional full-frame look at the page or post being discussed, and comment cards when viewers' questions are answered. No figures, no music, no burned-in captions; you get an .srt and chapters. Use for "just cut my video", "simple edit", "raw podcast-style edit", "clean up this 40 minute talk", "comment response video", "Q&A edit". Not for videos that cut away to apps and pages often (youtube-broll-edit), full graphics (youtube-full-edit), opening hooks (youtube-hook-intro) or vertical clips (long-video-to-reels).
---

# YouTube simple cuts

Someone talking, edited only enough to respect the viewer's time. It should feel like sitting across the table from them. Anything added has to
show proof (an article, a homepage, a comment), not decorate.

## Needs

This is a style on top of **youtube-full-edit**: same setup, transcript, cut validator, voice chain, renderer and delivery. Install that skill,
run its `scripts/setup.sh` once, and read its `SKILL.md` and `reference/pipeline.md`. macOS, `ffmpeg`, Node and this repo's Python environment
are listed there. This file only says what changes. Read `reference/style.md` before planning.

See the style before you cut anything. This builds 40 seconds of invented lines with a stand-in for the footage:

```bash
python3 ~/.claude/skills/youtube-simple-cuts/scripts/raw_template.py --snap
```

## The look

1. **The person full frame, always.** No picture-in-picture, side figures or text beside them.
2. **Cuts:** the last clean take of each line, false starts and dead air out, every cut on the loudness envelope with 0 validation problems. Natural
   pauses stay a little longer than in a produced edit. This style breathes.
3. **Honest jump cuts.** Alternate a hard punch-in (1.08) and punch-out (1.0) at visible head jumps (`cutdiff` 5.5 or more). At most one slow push-in
   per section, on the line that is the point.
4. **Two transitions in total:** a hard cut, and `soft_blur` at a topic change.
5. **Receipts:** when a site, article, product, post or screen is named, cut to the real thing full frame: a capture in a browser frame over a blurred copy of the
   footage, a slow push, at most one annotation, then back. 4 to 10 s each, one every 1 to 3 minutes at most.
6. **Comment cards** for comment-response videos: the comment slides up in the side column while it is read and the words light up as they are said. The
   card leaves when the answer starts.
7. **Sound:** the voice at -14 LUFS, a soft whoosh (-31) into each receipt, a soft pop (-33) on a comment. No music unless asked.
8. **Chapters matter more than graphics.** Write them from the section starts.
9. **No burned-in captions** unless asked. Ship the .srt.

## Steps

```bash
S=~/.claude/skills/youtube-full-edit/scripts; T=~/reels/_tools
SRC=/path/to/recording.mov; P=~/reels/my-talk; W=$P/work; mkdir -p "$W/screens" "$P/gfx" "$P/final"
```

1. **Ingest:** `$T/audio "$SRC" "$W/audio.wav" "$W/env.txt"`, then `$T/stt2 "$W/audio.wav" "$W/words.jsonl"`.
2. **Cut:** write `$W/keep.json` (`{"keep": [[first word, last word], ...], "min_sil": 1.2}`), run `python3 $S/edl.py "$W"` until it reports 0
   problems, then `$T/cutdiff "$SRC" "$W/edl.json" > "$W/headdiff.txt"`.
3. **Find the receipts and comments.** Read the transcript and list every place something checkable is named or a comment is read: the time, the words, what to
   show. For a long video, show the person that list before capturing.
4. **Capture:** `node $S/capture.mjs "<url>" "$W/screens/<name>.png" --find "the sentence being read"` for public pages, `$T/ocr` for your own
   recordings (`youtube-full-edit/reference/screens.md`).
5. **Plan:** copy `scripts/raw_template.py` to `$W/build.py`, replace the beats, and anchor each one with `at("spoken words")`. Run
   `python3 $W/build.py $W`. It writes `$W/plan/plan.json` (punches and sounds) and one small composition per insert in `$P/gfx/inserts/`.
6. **Base:** `$T/render "$SRC" "$W/edl.json" "$P/gfx/base.mp4" "$W/plan"` (full length, 4K, voice mixed).
7. **Check:** `python3 $W/build.py $W --snap` writes a contact sheet per insert. Look at every one.
8. **Finish:** `python3 $W/build.py $W --render --assemble "$P/final/my-talk.mp4"` renders the inserts and lays them over the base in one pass. A 30
   minute 4K assembly takes a few minutes.
9. **Deliver:** `python3 $S/captions.py "$W" "$P/final/my-talk.srt"`, plus chapters. If there is an opening from youtube-hook-intro, join it first:
   `inserts.join([intro, body], out)`.

For anything over 10 minutes, show a 2 minute sample with one receipt and one dissolve before the full render (`base_t0` in the template). Nothing
private on screen: no emails, phone numbers, client names, revenue or keys.

## Making pictures

This style can make its own pictures with an image model, through `~/.claude/skills/reels-shared/tools/picture.py` (Gemini or OpenAI key) or
an image tool already connected to Claude. Read `~/.claude/skills/reels-shared/docs/pictures.md` first: say the count and get a yes before spending.

- **Make:** nothing by default: this style shows real screenshots and articles. Only on request, a full-screen still.
- **Look:** "natural documentary photo, available light".
- **Options:** `--shape 16:9`.

## Files

| Path | What it is |
|---|---|
| `scripts/raw_kit.py` | `RawEdit`: `punches`, `push`, `receipt`, `comment`, `dissolve`, `build` |
| `scripts/raw_template.py` | the worked example to copy |
| `scripts/example_project.py`, `scripts/example/` | the invented transcript and sample page behind it (youtube-broll-edit uses them too) |
| `reference/style.md` | the rules in detail |
