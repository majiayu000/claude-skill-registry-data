---
name: promo-video
description: >
  Makes a launch film for a product page, Product Hunt and YouTube from the real product, a web app or a native Mac app. Writes a brief from the README, records real footage at 2x or 3x (Playwright and the Chrome screencast for the web, a one-window ScreenCaptureKit capture with stand-in data for the Mac), picks a music track and measures its beat grid, cuts a HyperFrames composition to the bars with a camera that never shows past the footage or softens a close-up, renders 1080p, then makes the web copy, a 1280x720 thumbnail, Product Hunt gallery and listing, and YouTube copy. Use when asked for a launch video, promo film, product trailer, demo reel, Product Hunt video or YouTube launch video of an app the user owns. Needs ffmpeg, Node and npx hyperframes. Not for narrated tutorials or talking-head explainers, for editing someone else's footage, or for generating music with synth code.
---

# Promo video

A 35 to 45 second film of the real product, cut to a real music track, with captions taken from the product's own README. The bar is the Musimo launch film (cut 2): footage at twice the screen's pixels, every cut on a bar line, a camera that frames what changes, the logo before the drop, and an end card with the URL.

Sources and what each part came from: [SOURCES.md](SOURCES.md)

**Runtime tools.** This skill's scripts use Node built-ins only. The work needs three installed tools: **ffmpeg and ffprobe**, **Node 22+**, and **HyperFrames** run through `npx hyperframes@0.9.106` (pinned: the version this skill was checked against). Web capture also uses the product's own Playwright, and Mac capture the Swift that comes with Xcode. Check them first:

```bash
ffmpeg -version | head -1 && node --version && npx --yes hyperframes@0.9.106 --version
```

## Pick the path

| The product is | Footage from | Read |
| --- | --- | --- |
| A web app, local or deployed | `templates/capture.spec.ts` in the product's Playwright, Chrome screencast at 3x | [capture-web.md](./resources/capture-web.md) |
| A native Mac app | `templates/window-capture.swift`: one window at 2x on Retina, the app's demo or stand-in mode, Do Not Disturb on | [capture-mac.md](./resources/capture-mac.md) |
| Both (a web app with a Mac client) | Web capture for the walk, Mac capture for one shot | both |

| Step | Output | Read |
| --- | --- | --- |
| 1. Brief | `brief.md`: audience, one message, 5 to 7 feature beats, claims with their source line, the URL | [brief.md](./resources/brief.md) |
| 2. Capture | `capture.mp4` at 2x or 3x, `beats.json`, phone stills | capture-web.md or capture-mac.md |
| 3. Music | `bgm.mp3` and `grid.json` (tempo, beats, drop, bars) | [music.md](./resources/music.md) |
| 4. Edit | `index.html`, a HyperFrames composition from `templates/composition.html` | [edit.md](./resources/edit.md) |
| 5. Render and check | `renders/film.mp4`, contact sheet, measured numbers | [render-qa.md](./resources/render-qa.md) |
| 6. Deliverables | web copy, poster, thumbnail, Product Hunt gallery and listing, YouTube copy | [deliverables.md](./resources/deliverables.md) |

## Rules that do not bend

1. **Real product, invented data.** Film the real app. Every name, song, account, path, email and number on screen is invented fixture data or the product's own stand-in mode. Never a real user's data, never a key or token.
2. **Claims come from the README or the site.** Each caption names its source line in the brief. Anything not shipped is labelled ("coming soon") or left out.
3. **Mac privacy is a hard gate.** Capture the app's one window only, Do Not Disturb on, stand-in names, nothing else in frame. Some setups forbid named apps or folders outright: read the user's rules first and follow them. See capture-mac.md.
4. **Real music only.** An ElevenLabs track or one the user supplies with a licence for this use. Never a synth bed from code: it sounds cheap.
5. **Cut on the bar.** Measure the track with `scripts/beats.mjs`. Every scene cut lands within one frame of a bar line, and the logo lands before the drop so the drop is the first product shot.
6. **The camera never cheats.** `view()` clamps so no shot shows past the recording. Zoom stays at or under the capture scale (z 3 on 3x footage, z 2 on 2x) including the cut's punch. `scripts/camera.mjs check` proves both.
7. **Measure, then show.** ffprobe for size, rate and length, `qa.mjs cuts` against the grid, `qa.mjs edges` for the footage edge, `qa.mjs sheet` every 1.5 s. Read the sheet before calling it done.
8. **The person watching decides.** The numbers say the film is correct. Whether it is good is the user's call: give them the film next to the reference.

## Workflow

```text
brief ──► capture ──► music + grid ──► composition ──► render ──► checks ──► deliverables
  │          │              │               │                       │
  README     2x or 3x,      beats.mjs:      camera.mjs check        qa.mjs probe, cuts,
  claims     invented data  bars, drop      (zoom, clamp)           edges, sheet
```

Make one folder per film outside the product's repo, for example `~/Videos/<product>-launch/`. The product repo gets the capture spec only if the user wants it kept.

```bash
P=~/Videos/acme-launch && mkdir -p $P/renders
node scripts/beats.mjs $P/bgm.mp3 --out $P/grid.json            # tempo, beats, drop, bars
node scripts/camera.mjs check $P/index.html                       # every view: zoom and clamp
(cd $P && npx --yes hyperframes@0.9.106 lint && npx --yes hyperframes@0.9.106 render --quality high -o renders/film.mp4)
node scripts/qa.mjs probe $P/renders/film.mp4
node scripts/qa.mjs cuts  $P/renders/film.mp4 --grid $P/grid.json
node scripts/qa.mjs edges $P
node scripts/qa.mjs sheet $P/renders/film.mp4 --out $P/renders/sheet.png
```

## Done means

- 1920x1080, 30 fps, 35 to 45 s, sound present.
- `qa.mjs cuts`: no detected cut more than 1 frame from a bar line. `qa.mjs edges`: 0 shot frames past the footage edge. `camera.mjs check`: 0 views too close.
- The contact sheet shows readable captions, the product's real logo, and the URL on the end card.
- Every caption traces to the brief's source lines. Nothing private on any frame.
- The deliverables in deliverables.md exist at their stated sizes, and the user has watched the film.
