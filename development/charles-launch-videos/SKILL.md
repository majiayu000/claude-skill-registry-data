---
name: charles-launch-videos
description: "Makes cinematic launch films for software: the real interface rebuilt and filmed like a car commercial (a moving 3D camera, macro and raked shots, whips with motion blur, rack focus, one signature light), with few words, every cut and hit on the song's beats, built in Remotion. Use for a launch video, product announcement, feature teaser or 'a video like this one' for an app or tool. 3D explainers go to charles-3d-explainers."
compatibility: "Needs Node 18+, ffmpeg, uv (Python, for the beat grid) and Google Chrome or Remotion's own headless browser. Run npm install in the copied kit once. Works in any folder."
---

# Goal

A 15 to 32 second film (8, 12 or 16 bars) that makes someone who has never heard of the product want it. The
product's real interface is filmed like a car commercial crossed with a keynote:

- a camera that moves in three dimensions around it, close and fast;
- a lens with depth of field, fringes that kick on the hits, and grain;
- one signature light the camera follows from the first frame to the last.

Words appear only where a picture can't speak: the name and its promise in the first two seconds, a short line for
each feature that needs one, and the close. Every cut and hit sits on the song's beats, and any paused frame could be
a poster. The bar is a film that wins design awards. It is never a slideshow, a screen recording, a template or AI
slop.

`K` is this skill's `kit/` folder (a Remotion project). Use absolute paths.

# Two styles

| Style | What it is | When |
|---|---|---|
| **Cinematic** (`references/cinematic.md`) | The film above: the interface filmed in 3D, with words up 10 to 35% of the time | Every launch film and teaser, unless the user asks for the other |
| **Cards** (`references/grammar.md`) | A feature card (eyebrow, headline, body) before each proof, with words up 30 to 60% of the time | Only when the user wants a film that explains in words, such as a release walk-through for people who already use the product |

On a real launch the cards style was rejected as too much text and not cinematic, so never make it the default.

# What you are making

| Ask | Output |
|---|---|
| **Launch film** | `out/<film>.mp4`, 1920x1080 at 60 fps with the song, plus a still sheet; a 1:1 or 4:5 cut only if asked |
| **Storyboard first** (or "show me before you build") | `storyboard.json`; `STORYBOARD.md` with the direction and every shot's camera; style frames (the three hardest shots, rendered through the lens); and an animatic, the film at draft quality over the song. When the user is away and asked for the film too, the storyboard is a record, not a gate |
| **Teaser** | 4 bars (about 8 s) plus the ring: the macro and the name, one feature, the end card |

When the user's message holds the brief, references and music, go. If something that changes the film is missing
(what the product does, which song, how long), ask once, with all of it in one message.

# Setup (once per project)

```bash
rsync -a --exclude node_modules --exclude out K/ <project>/motion/ && cd <project>/motion && npm install
```

The kit ships an example film, `src/films/ferry/`: a made-up clipboard app, eight bars at 120 BPM over a click
track, in two cuts.

- `FerryLens.tsx` films Ferry's first proof the cinematic way. Read it before writing your first shot: it keys a 3D
  camera at rest on each hit, gives the interface depth of field, smears its one whip with the shutter, and kicks the
  lens on the paste.
- `Ferry.tsx` is the whole film in the cards style, and shows the shared parts: words, a camera travel, the end card.

Make the click track they play with `python3 tools/clicktrack.py --bpm 120 --bars 9 --out public/click-120.wav`.
The kit also has parts for a Mac menu bar app (`mac.tsx`) and for developer tools (`code.tsx`); `references/kit.md`
lists everything.

# Workflow

Walk these in order. Never build a shot before step 5 passes, and never deliver before step 8 passes (twice, unless
time runs short: see the end of this list).

1. **The truth.** List every feature as one line: *what it does* → *why the viewer cares*. Get it from the product
   itself (the app, the repo, the site, screenshots), not from adjectives. Nothing on screen may show or claim what
   the product doesn't do. Pick the three to six that matter most to a first-time viewer, and drop the rest. With no
   screenshots, icon or numbers (a launch not yet out), follow copy.md's "Stand-ins".
2. **References.** For each reference film the user gives, make contact sheets in the browser and write down its
   grammar (`references/teardown.md`): the camera (its angles, its scale, how fast it moves and where it rests), the
   lens, how words arrive and leave, what lands on the hardest hits, the transitions and the end. Note what to
   borrow and what not to. With no references, `references/cinematic.md` stands in.
3. **The music.** From `motion/`, run `uv run --no-project --with librosa --with matplotlib python tools/beats.py
   song.mp3 --plot sections.png` (`references/music.md`). Start the film on the downbeat where the song is already at
   full energy (the chorus or the drop), and make it whole phrases long: 8, 12 or 16 bars, plus a ring-out of 1 to
   1.5 s. If the user's limit falls between two phrase lengths, the limit wins: take the shorter phrase. Write the
   song cut with `--cut public/song-cut.wav` and play that: it starts on the downbeat to the sample. Write down the
   bpm, the start second and the hardest hits, in order of strength.
4. **The direction, then the words.** Write the direction (cinematic.md, "Direction"): three words for the
   character, the world, the concept and the signature. Then write only the words a picture can't carry
   (cinematic.md, "Words"; `references/copy.md` for the wording): the name and its promise, a line of two to five
   words for each feature that needs one, the full-bleed line and the end card. Read them aloud in order with no
   pictures: on their own they must say what the product is and what it does. Tick every clause of the brief against
   a line, or a shot that shows it plainly. Whatever has neither goes in the post's caption, and you say so.
5. **The storyboard.** Make the film's folder from Ferry's (`src/films/<film>/index.ts` exports `film`; add it to
   `films` in `src/Root.tsx`). Its id is the composition id the tools take, and the storyboard's `"film"`. Write
   `src/films/<film>/storyboard.json` (`references/kit.md`) with `"style": "cinematic"`:
   - every shot on a bar.beat, with its `camera`: the angle, the scale, the move and where it rests;
   - every hit named on its beat, with the song's hardest hits given the film's biggest events (cinematic.md, "Hits");
   - `wordsOut` wherever words leave before the cut, plus the `ring` and any `limit`.

   Run `node tools/check.mjs src/films/<film>/storyboard.json --beats beats.json` until it passes, and put a cut or a
   landing on each phrase downbeat and hard hit it lists. Beside it, write `STORYBOARD.md`: the direction, then one
   row per shot with its bar.beat, film seconds, camera, picture, words and hits. If the user is around and didn't
   say "just do it", show them the storyboard and the animatic (a draft render of the built film over the song)
   before the final pass.
6. **Style frames first.** Build the three hardest shots as their real components, through the lens: the title, the
   busiest proof with its whip, and the end. Render their key frames on their hits and in the middle of each move
   (`node tools/stills.mjs <Film> --beats …`). Each hit frame must be sharp and each whip smeared, and each frame
   must pass the poster test and the template test at phone size (`--phone`, `references/look.md`). The look is
   decided here, not in the edit.
7. **Build.** Put one component per shot inside a `Shot`, and take every frame from the grid (`G.bar`, `G.b`), never
   a raw frame number. Every view of the interface is a `Space` seen by a `camAt` camera keyed at rest on its hits,
   drawn in `ScreenFocus`, inside `Exposed`, and the `Lens` wraps the film once. Read `references/cinematic.md` and
   `references/motion.md` before animating, and `references/look.md` before laying out a frame.
8. **Critique, then fix.** Run cinematic.md's checks, then:
   - render the story sheet, the hits (`--hits`: 8 and 3 frames before each, on it, and 3 after) and a 0.1 s strip
     through every transition and whip, and look at every image;
   - list the quiet spans of a draft render (`npx remotion render src/index.ts <Film> out/<film>.mp4 --scale 0.5
     --crf 23`, then `uv run --no-project --with numpy python tools/measure.py out/<film>.mp4 --still --bpm <bpm>
     --bars <bars>`), since stills can't show a screen sitting finished;
   - score the film against `references/critique.md` in `CRITIQUE.md` beside the storyboard, with your frames beside
     the references' at the same size (with no references, against critique.md's numbers).

   Fix every failure and render again. Make two full passes at least, and stop when a pass finds nothing that would
   make the film better.
9. **Render and deliver.** `npx remotion render src/index.ts <Film> out/<film>.mp4` (or the name the user gave it).
   Check its length with ffprobe, pull frames 3 before and 3 after three hits from the MP4, and check the sound's
   level and sync (critique.md, "Checking the sound"). Hand over the MP4, the still sheet and one line per shot
   saying what it shows.

When time runs short, keep the storyboard check, the style frames at phone size, one critique pass with `--hits`,
the quiet spans and the MP4 checks. Drop the second pass's transition strips first.

# The rules that make it look expensive

1. **Filmed, not laid out.** A camera sees every view of the interface in three dimensions: raked, turned, rolled a
   few degrees, and close (3 to 10x). A flat, centred screen is a screen recording, and a whole screen held small is
   a slide.
2. **The hit frame is still.** Key the camera at rest on every hit; it moves between them. The shutter smears only
   what moves fast on screen, so every hit lands sharp and every whip smears.
3. **Speed with a rhythm.** One fast move a shot, at most; the rest is still, drifting or pushing, and the speeds
   change with the music. The same slow drift on every shot is the AI tell.
4. **Words only where pictures can't speak.** By the end of the second bar the viewer knows the name and what it
   does, in words at headline size. After that come a line of two to five words for each feature that needs one,
   over the product as it does it; the full-bleed line; and the end card. Words are up 10 to 35% of the time, each
   held 0.3 s plus 0.2 s a word (never under 0.8 s). They arrive with a hit and leave with the camera, never by
   fading.
5. **Real interface, close.** Rebuild the product's real screens with real copy, and film the one thing that
   changes: a dot, a meter, a caret, a row arriving. Whatever the viewer must read is at least 3.5% of the frame's
   height on screen and inside the focus band, because the film is watched on a phone.
6. **A protagonist and a signature.** A cursor, caret or finger drives the interface, and the interface answers from
   the same frame. One signature thing of the product's own (its status dot, its cursor) is lit on the first
   downbeat, carried across the cuts, and ends as the end card's light. The streak and the flare are its alone.
7. **Everything on the beat, and the hardest hit gets the biggest event.** Cuts land on beats, landings on beats or
   eighths, and moves start early to land on the beat. The song's hardest hit gets the film's biggest physical event
   (a slam to black, a throw landing), the next hardest the name, and the next the full-bleed frame. Something lands
   on every hard hit.
8. **One world, one accent, one lens.** A dark studio with rim light (or a light one, for a product that lives in
   light mode), and nothing else behind the product but the one full-bleed frame on the accent. The accent goes on
   the signature, one word a line and that frame. The `Lens` wraps the film once and is felt, not seen: fringes at
   rest and kicked on the hits, an exposure push on the hardest one to three, grain and a vignette.
9. **The end bookends the start.** The last bar opens in the light the film opened on and pulls back to the mark.
   The name and one line (or the address) rise on beats, and the last downbeat rings for 1 to 1.5 s. Then nothing.
10. **Muted works.** Feeds autoplay without sound, so every idea is on screen; the music carries only the energy.

What never ships: gradient blobs, and glows or flares as decoration (the streak lives on the signature and its hits);
bokeh balls, lens dirt, rainbow fringes at rest, a white flash, particle fields, an orbit with no reason; emoji as
icons, lorem ipsum, a whole screen held small and flat, crossfades between busy frames, letters flying in, stock 3D
shapes, a list of features on the end card, and any claim the product can't back.

# The cards style

Use it only on request (see "Two styles"). A full-text claim comes first, then the product doing exactly that within
two bars: never two claims in a row, and never a feature shown without its words. Each claim is a feature card on
the left margin (an eyebrow, a headline at one size for the film, and a body of the fact then the reason, each part
landing on its beat). The hook and the tagline are centred, and a tagline comes before the end card.
`references/grammar.md` has its maps and `references/copy.md` its cards. The camera, lens and beat rules above still
apply to its proofs.

# Hand-offs

- A 3D explainer or 3D product cutaways → charles-3d-explainers.
- Editing talking-head footage → charles-claude-editing.
