---
name: scene-3d
description: Give a chapter's scenes their 3D rooms — a World Labs world per room grown from its picture (or a mesh room built by our own generator), the camera fitted so the scene file's hotspots land on their objects, a new picture painted when the scene's own is wrong for 3D, the chapter played through by exploring, and the world handed to the author. Use when a chapter (or a room) needs its world, or a 3D room looks wrong.
---

# Goal

The same chapter, played in rooms you can look around instead of pictures.
The author writes; the pictures come from the art bible (the `scene-art`
skill); every room's 3D world grows from its picture, so the style stays the
one the bible fixed and the rooms stay consistent with one another. Nothing
is placed by hand unless the world forces it.

The rooms are the game: the reader plays every scene in its world, and a
published chapter ships only when each of its scenes has one. The tools that
make a world are in `tools/worlds/` — read its `README.md` first, and
`docs/technical/parked-work.md` § "a 3D draft of chapter 1" for what was
measured. The reader itself is `src/app/`, and the stories build
(`scripts/worlds.ts`) publishes the worlds.

# The flow

```
author's text  →  picture (Gemini, scene-art)  →  world (World Labs)  →  fit  →  play  →  author
   his repo          npm run art                    generate.ts            fit.ts   npm run play
```

| Step | Tool (in `tools/worlds/`) | Cost |
|---|---|---|
| A room's picture | `npm run art` in the package (`scene-art`) | ≈ US$0.10 |
| Another view of a room, when its picture is wrong for 3D | `node view.ts <name> <prompt-file> <references…> --chapter NN [--scene ID]` | ≈ US$0.10 |
| A world | `node generate.ts <scene> [--image …] [--trim X,Y] [--full]` | ≈ US$0.18 draft · ≈ US$1.26 full |
| The camera | `npm run fit -- <scene>` (in the package) | free |
| Play it through | `npm run play` (in the package) | free |

Every paid call needs the owner's OK first; `--dry-run` prints the cost.
Each one is logged in the cost ledger under its chapter and scene, which is
why `view.ts` asks for `--chapter`; `npm run costs` (the package's
`OPERATIONS.md`, "Costs") says what a chapter has cost so far.

**Without World Labs.** Its API stops on 8 January 2027. `tools/worlds/own/`
builds a room from the same picture with Gemini and a depth model run on this
Mac — `python3 room.py <scene> --things "…"`, about US$0.50 and five minutes —
as a textured mesh the reader plays like a splat world: no step 2, and no fit
when the scene's camera is known. Read its `README.md` for what it does well
(looking around) and less well (thin things on the move towards a hotspot),
look at every view it paints before accepting it, and try the room with
`IF_WORLDS_PREVIEW=own` (`OPERATIONS.md`, "Trying a room before it replaces
one") before its entry goes into `worlds.json`.

**Spend pictures to save worlds.** Gemini has far more budget than World Labs
(it draws on the Google Cloud account's credits; World Labs is a small
prepaid balance), and a world is ten times a picture. So be generous and
purist with pictures — several takes, the strictest check of each against
the text, the frame, red, alignment — and only send World Labs a picture
that is right, so each world lands at the first try.
Keys: `WORLDLABS_API_KEY` (in `~/.zprofile`); the Gemini key is read from
the macOS Keychain by the tools (`OPERATIONS.md` § "Art for the scenes").

# Step 1 — Look at the picture before paying for a world

A world grows from one picture, and the picture decides whether it works:

- **A dark frame** (the series' rounded vignette, letterbox bands) comes back
  as a painting hung in an invented room. `generate.ts` trims 3.5 % by
  default; measure anything thicker and pass `--trim X,Y` (pixels from each
  side, from top and bottom).
- **A room seen from outside** (the bathroom, painted from its doorway) comes
  back with the camera somewhere else and nothing to turn to — no door to
  leave by. Paint a view from inside with `view.ts` that holds what the
  passages need (the mirror *and* the door back), using the room's picture and
  the next room's as references, then build the world from it with
  `--image`. Say "eye height" and "no border, no frame" in the prompt: the
  bible's style asks for a high corner angle.
- **A person** comes out soft and static: the world bakes them in. Fine for a
  draft; for a sharp one, make the character a separate element.

# Step 1b — One picture per world; characters apart

**A world grows from ONE picture.** Its geometry is coherent inside that
picture's view, and past its edges it invents (room 207 grew a door and a
window). Hide the invented part with `bounds` (step 3), never by feeding the
world more pictures: building a room from four separately painted walls was
tried and failed — the walls do not agree, so the stitched world had two desks,
columns and seams where the views met, worse than the door it fixed.

**People go apart, as cut-outs.** A world bakes a person in soft and breaks
them up close. For a scene with a character (the Cheshire room):

1. `view.ts` edits the picture with the character removed — same everything
   else (Gemini keeps it aligned to the pixel). Build the world from that.
2. `view.ts` again for a matte: the picture with everything but the character
   in flat green.
   The two prompts that worked for Cheshire (adapt the names):
   - *Empty room:* "Edit the attached picture: remove the girl lying on the
     bed (and the book and the plush keychain she holds). Where she was, show
     the empty bed exactly as it would look… Change NOTHING else: same camera,
     same framing… pixel for pixel wherever the girl was not. Keep the dark
     rounded frame of the picture as it is."
   - *Matte:* "Edit the attached picture into a matte for compositing: keep
     the girl… EXACTLY as she is… pixel for pixel. Replace EVERYTHING else…
     with a single flat pure green colour, #00FF00, with no shading."
3. `python3 cutout.py <picture> <empty> <matte> worlds/<name>-cutout.png
   --dark-box x0,y0,x1,y1` (numpy/scipy/pillow in a throwaway venv) cuts the
   character out of the **original** picture with both masks: the
   difference between original and empty room says where she is, the green
   matte gives the clean outline. Dark parts (her boots) differ little from
   the dark shadow under the empty bed, so the difference alone cuts them:
   there trust the matte, minus what is light and unchanged (the bed). Save `worlds/<name>-cutout.png` with its `rect` (percent of
   the picture).
4. List it under the world's `figures`: the build lays it into the room at the
   depth of what is under it, sized so it covers exactly its rectangle from
   the picture's camera — sharp at any distance the reader allows. Set the
   world's `dolly` to 0: moving the camera shifts the room against the flat
   cut-out (a rail crossing her legs).

# Step 2 — Generate the world

```bash
node generate.ts <scene> --dry-run
node generate.ts <scene> [--trim X,Y] [--image <view>.jpg] --prompt "Interior of …"
```

It downloads the full, 500k and 100k splats and the collider into
`marble-worlds/<scene>/` in the worlds folder — the owner's Google Drive
(`IF_WORLDS_DIR`; `OPERATIONS.md` § "Where the worlds are kept"), where the
build finds them — and prints the `crop` to record. A picture `view.ts`
painted is in that folder's `pictures/`, and `--image` finds it there by its
name. Then pin the world — `npm run worlds:lock`, and commit
`worlds.lock.json` — or the stories build stops on a world nobody pinned. A full-model world's full resolution is ~27 MiB, over Cloudflare's
25 MiB per file: the page shows the 500k (~7 MiB, already sharp at full
quality), after the 100k when that file sits beside it.
`node fetch.ts <scene> <operation-or-world-id>` downloads a world started some
other way.
Open the world's thumbnail before going further; a painting-in-a-room or a
camera in the wrong place is cheaper to catch now.

# Step 3 — Fit the camera

Add the scene to `web/3d/worlds.json` in the author's clone (`world`, `splats`, `collider`, `crop`, and
`picture` when it came from `--image`), then:

```bash
npm run fit -- <scene>
```

It renders the world in headless Chrome and searches the vertical field of
view and pitch that reproduce the picture. **Score ≥ 0.8**: write `fovY` and
`pitch`; the scene file's hotspots are cast from that camera onto the
collider and land on their objects. Chapter 1 fitted at 0.93–0.95. **Score
≈ 0.3**: the world did not grow from the picture's viewpoint — repaint the
view (step 1) rather than patch it; as a last resort set `camera` and place
the hotspots by hand in `anchors` (fractions of the world's own view).

A world whose picture is not the scene's own (`--image`) needs `anchors` for
its hotspots, since the scene file's rectangles belong to the old picture.

Then **walk its edges**: turn as far as the reader lets you, both ways. Past
the picture's edges the world invents, and what it invents can contradict
the story — room 207 grew a third door beyond the desk, the author spotted
it. Set `bounds` (degrees from straight ahead, right negative) just short of
anything invented that should not be there; the reader keeps the view's edges
inside them on any screen.

# Step 4 — Play it through

```bash
npm run play             # in the package: builds with drafts, plays every ending in Chrome
npm run dev              # to look around by hand
```

Every ending of every chapter, each choice made by touching its thing in the
room when the room holds it, else in the text; fails on a choice found
nowhere, a hotspot with no place in its room, a scene with a world that came
up as its picture, or a console error. Only choices with nothing to touch
should come from the text — "Fin del capítulo", say. A choice the room should
hold but the text offers means a hotspot without a place: fix the world, not
the rule.

# Step 5 — The author

The build reads the 3D art from the author's `web/3d/`, falling back to the
worlds folder in Drive (`IF_WORLDS_DIR`) for a file his repository does not
hold — the 100k splats, a world not handed over yet. Once a world is
right, copy what the build reads (the 500k and 100k splats, the collider —
read at build to place the hotspots, never served — the cut-outs, the picture
it grew from) and its Gemini prompts into his `web/3d/`, and open a PR to his
repo: that is where the art lives. A deploy takes only what his default
branch holds.

To show him a chapter before it is published, deploy a drafts build under
another name (`OPERATIONS.md` § "Deploying"), never to the public Worker.

Open it on a phone in landscape too — headless Chrome does not apply Safari's
text inflation or its bars. Added to the home screen it opens full screen,
without Safari's bars: that is the way to play it on an iPhone, and the title
screen says so. On the home screen it is the site, "Historias", under the
site's own icon and manifest (`public/`), whatever series it holds; a series'
own picture (`web/3d/worlds/icon-1024.png`, Cheshire's keychain) is not read
by the build. Then
the author: what changed, the link, and what is still a draft.

# What went wrong once, and why the rule exists

| Rule | Because |
|---|---|
| Trim the frame before generating | The vignette made room 207 a framed painting in an invented room |
| Paint a view from inside for rooms painted from outside | The bathroom's world put the camera by the sink and nothing behind it |
| Fit, do not eyeball | The fit finds the camera to a degree; by eye the hotspots drift |
| Choices the room holds leave the text | Choosing from the text skips the exploring, which is the point |
| One picture per world, inventions hidden with bounds | Four painted walls stitched into two desks, columns and seams |
| Characters are cut-outs (`figures`), not part of the world | Cheshire's face broke up when the camera came close |
| `[hidden]` wins over layout rules | A hidden 3D canvas kept drawing under a still picture |
| Images keep the chapter's path (`stories/<series>/scenes/…`) | Serving them elsewhere showed a broken image on the iPhone |
| `text-size-adjust: 100%` | Safari enlarged each subtitle by a different amount in landscape |
| Phones play in landscape only | In portrait the room's sides fall off screen |
| No zoom over the room (`touch-action`, Safari's gesture events); text and panels still pinch larger | A double tap zoomed the page, threw the buttons off screen, and nothing in the game could undo it — and turning zoom off for the whole page locks out whoever needs larger text |
| Rooms change behind a fade, and the next rooms preload | Entering the bathroom while its world downloaded looked like a freeze |
| Turning stops at `bounds`, and a wide screen never shows wider than the picture | Room 207 and the Cheshire room grew a door past the desk that the story does not have |
