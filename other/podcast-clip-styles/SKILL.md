---
name: podcast-clip-styles
description: Turn 10 to 45 seconds of a podcast, interview or talking video into a short designed film, 16:9 or 9:16. Each sentence gets its own scene and its own picture idea (a counter, a chart, a row of cards, a handwritten word), the speaker's words land as type on the frame they are said and nothing hard cuts. Comes with six finished films to copy and seven saved looks. Can also make a 9:16 before and after reel with a mock editing timeline. Use for "make a podcast clip", "clip this episode", "stylish edit of an interview", "kinetic type over a talking clip" or "before and after edit reel". Not for finding many shorts in a long video (long-video-to-reels) or videos with no speaker (clean-grey-explainer, museum-poster-reel).
---

# Podcast clip styles

You turn a moment from a podcast or talking video into a short designed film. 16:9 by default, 9:16 when asked. The
skill gives you a small kit (one camera over a board of scenes, type that lands on the spoken word, drawn marks,
sounds placed on their loudest point, real motion blur), a method, and six finished films to copy or read.

**One sentence, one scene, one picture idea, and the picture comes from what the sentence says.** "I've baked this a
million times" is a counter that runs away to 1,000,000. "How many croissants are there?" is a crowd of identical cards
where one turns red. A caption with a highlighted keyword is not a picture idea. If two scenes in a row could swap
layouts and nobody would notice, redo one.

## Needs

- macOS or Linux, `ffmpeg`, Node (for `npx`), and the Python environment this repo's `install.sh` sets up.
  `python3 clip.py doctor` checks everything. `clip.py` switches to that Python by itself.
- The `reels-shared` skill next to this one (sounds, music beds, film burns). `install.sh` installs it.
- A video of someone talking. Use footage you own or have permission to use.

Projects live in `$REELS_HOME/<name>` (default `~/reels/<name>`). Run the commands from this skill's folder.

## Two ways to start

**A. Copy a finished film.** Quickest, and the best way to see how a look works.

```
python3 clip.py template warm-serif my-clip --src talk.mp4 --from 12.5
python3 clip.py snap my-clip                      # look at qa/snap.jpg
```

It makes the footage, the cutout and the stills the film needs from your clip, and builds. Without `--src` you get a
drawn grey stand-in and silence, so you can look before you have a clip. The words are an invented example: transcribe
your own clip, then change the words, times and pictures in `film.py` and `film.js`. Each film's `NOTE.md` says what
every scene is.

| film | size | what it looks like |
|---|---|---|
| `bakery` | 16:9 | ledger paper and near-black, thin italic hero words, one red accent, hand-drawn underlines. The plainest use of the kit: read this one first |
| `warm-serif` | 16:9 | brown and cream, italic serif keywords, glass tiles, old televisions on a line that becomes a timeline |
| `amber-caps` | 16:9 | very tall white and gold caps beside and behind the head, a chalkboard, hand lettering |
| `cyan-glow` | 16:9 | dark room, a glowing cyan bar under a serif keyword, icon chips on orbits, a glowing ring of people |
| `gold-script` | 9:16 | words written by hand in gold pen, two illustrated cards, a sailing boat, a phone held over a mountain |
| `yellow-caps` | 9:16, 60 fps | wide yellow captions, torn photographs behind the speaker, a list, a website window, three small cards |

**B. Write a new film.**

```
python3 clip.py moments <video> [--from S --to E]      # the transcript by sentence: pick the moment
python3 clip.py new <name> --src <video> --from S --to E [--aspect 9:16] [--look NAME]
python3 clip.py words                                  # every word with its time, and the source's own camera cuts
#   design look.json, then write film.py (scenes, sound) and film.js (timing)
python3 clip.py grounds   /   grade                    # after changing look.json's grounds / footage
python3 clip.py snap --at 1.2,3.4,...                  # stills -> qa/snap.jpg (look at it)
python3 clip.py music steady --drop-at T               # optional bed: upbeat, calm, steady, warm-pulse, or your own file
python3 clip.py render --draft                         # timing and layout
python3 clip.py render                                 # final: 4 times the frame rate blended down, -14 LUFS
python3 clip.py moves                                  # twelve frames across every camera move -> qa/moves.jpg (look at it)
python3 clip.py check                                  # what a script can measure
python3 clip.py before-after [--hook "..."]            # optional 9:16 raw and edited reel
python3 clip.py deliver [--to DIR]                     # copies the video to <project>/final/
```

1. **Pick the moment.** 10 to 45 s that is one complete thought: a first line that makes sense alone, the point, and a
   last line that lands. `new` snaps your range to whole sentences. If the show's own graphics cover the speaker in
   that passage, pick another.
2. **Plan every scene before writing any** (`docs/METHOD.md`): time range, words, footage or ground, the picture idea,
   what happens on which word. Mark the breaths where the camera can move, and the one turn in the story.
3. **Design the look** for this subject (`docs/LOOK.md`) or start from a saved one (`python3 clip.py looks`). Build two
   scenes (one on the speaker, one graphic), `snap`, and show those stills before building the rest.
4. **Write `film.py` and `film.js`.** `new` leaves a two-scene starter that renders. Replace all of it. Build and snap
   after every scene, at the times the words land, and look at the stills.
5. **Render, look, check.** Draft, final, `moves`, `check`, then `docs/CHECKLIST.md`.

## Rules

- **Only words the speaker says go on screen**, spelled as said, each on the frame it is said. No invented numbers,
  names or claims. Transcripts mishear: `check` lists on-screen words it could not find, so confirm those by ear.
- **No hard cuts.** Scenes change by a camera move, a dissolve through a blur, or a sweep. The source's own camera cuts
  hide under a graphic scene or inside a move.
- **Nothing covers the face.** Type goes beside or above the speaker, over a soft shade.
- **Leave the footage's colour alone.** A filter over the speaker looks cheap. The type, grounds and graphics carry the look.
- **Keep the source frame rate.** `new` does this. A 25 fps podcast forced to 30 stutters on every move.
- **Film burns are rare**: one or two per film, on a turn in the story, peaking within about 0.3 s of it.
- **Sound follows sight.** Every effect sits on something you can see happen, quietly. Finals are -14 LUFS with the peak
  under -1 dBFS (`render` does this).
- **Fonts.** The renderer has Inter, Montserrat, Outfit, Nunito, Oswald, League Gothic, Archivo Black, Space Mono,
  IBM Plex Mono, JetBrains Mono, EB Garamond, Playfair Display, Source Code Pro, Roboto, Open Sans, Lato and Poppins by
  name. Anything else is a file in `assets/fonts` added with `f.font()`. Never name a family "Serif", "Sans" or
  anything a system font is called: the render swaps it and no longer matches the stills.
- **Everything is a function of time.** No timers, no `Math.random` (use `rng`), no CSS animations, no CSS filters on
  the video element.
- **9:16**: faces, words and anything that matters stay inside x 100 to 980, y 270 to 1590, and left of x 890 below
  y 1150. The phone app's buttons cover the rest. See `reels-shared/docs/safe-area.md`.

## Pictures

Type and drawn marks carry most films. When a scene wants photos, see `docs/IMAGES.md`. Ask before spending the
person's money on an image generator, and never make a picture of a real person's face.

## Before and after reel

`python3 clip.py before-after` builds a 9:16 reel from the finished film: the edit on top, the raw clip greyed and
tilted behind it, and an editing timeline read from the film's own page with a moving playhead. Colours come from
look.json `"reel"`. `--hook` sets the top line and must be true. `--mark WORD` colours one word of it, `--icon file.svg`
puts a small logo before that word, `--cta "text"` adds a smaller second line. Look at `qa/before-after.jpg` first.

## What to tell the person

Lead with the film. Then say what you looked at (stills, moves), what was measured (loudness) and what was not checked.
You cannot hear the mix: say it was measured, not listened to. Name anything that belongs to someone else, including the
footage. Do not post anything without their say-so.

## Making pictures

This style can make its own pictures with an image model, through `~/.claude/skills/reels-shared/tools/picture.py` (Gemini or OpenAI key) or
an image tool already connected to Claude. Read `~/.claude/skills/reels-shared/docs/pictures.md` first: say the count and get a yes before spending.

- **Make:** piles, stop-motion runs and orbits of the thing the speaker names.
- **Look:** "the photo treatment of the chosen look, see `docs/IMAGES.md`".
- **Options:** `--shape 1:1`, one `batch` per scene.

## Files

```
clip.py                 every command                  kit/kit.js, kit.css   camera, type, marks (same for every film)
kit/page.py             film.py's helpers              kit/starter/          what `new` writes
kit/sfx.json            when each sound peaks          tools/                transcribe, face track, cutout, grounds, music fit
looks/<name>/look.json  saved starting points          looks-built/          five finished films, one per look
examples/bakery/        the worked example             assets/fonts/         open fonts
docs/                   METHOD, LOOK, KIT, PRINCIPLES, IMAGES, CHECKLIST
$REELS_HOME/<name>/     one film: project.json, look.json, film.py, film.js, assets/, work/, qa/, renders/, final/
```

The sounds, music beds and film burns in `reels-shared` were made in code and are free to use. Swap in your own
licensed files whenever you like. `clip.py music` takes a path. For a sound of your own, put the wav in the project's
`assets/audio` and tell the film where it peaks: `f.sfxmeta["door"] = {"peak": 0.2, "dur": 0.6}`, then `f.sfx("door", 3.4)`.
