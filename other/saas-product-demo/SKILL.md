---
name: saas-product-demo
description: Make a product video for an app or SaaS (teaser, demo, launch film, ad) entirely in code with HyperFrames, from the product's real interface rebuilt in HTML. The default is a voiced 16:9 teaser of 25-50 seconds. It opens on the problem, heard and counted. A slot reel of the product's cards speeds up to streaks and the name sweeps in, then comes one spoken claim per feature over the moving UI, a payoff and a call to action. It also makes a 15-30 second ad on a 3D wall of screens in 16:9 and 9:16. Use for a SaaS demo video, product teaser, launch video, or animated product UI. Not for editing filmed footage (youtube-full-edit, long-video-to-reels), news about an app's new feature (feature-news-reel), or a light-grey type-led promo (product-launch-promo).
---

# SaaS product demo: the product's real UI, rendered to video

The film is HTML: the product's own UI rebuilt from its CSS and markup, animated with GSAP and motion-toolkit, rendered frame by frame with HyperFrames. Every timing is a number. Read the `hyperframes` skill before writing compositions and the `motion-toolkit` skill before writing motion.

**Needs:** macOS (what this was built and tested on), Node (for `npx`), `ffmpeg`, the reels-shared and motion-toolkit skills from this repo, HyperFrames' own skills, and the Python set up by the repo's installer. In every command here and in `references/`:

```bash
PY=~/.cache/reels-edit/venv/bin/python
```

## Pick the format
| | **Teaser** (default) | **Motion ad** |
|---|---|---|
| Length | 25-50 s | 15-30 s |
| Sizes | 16:9 only, unless asked | 16:9 and 9:16 (own camera, never a crop) |
| Shape | pain hook, slot-reel reveal, feature beats, payoff, end card | 3D wall of screens, one flying camera, kinetic text |
| Voice | narrator on every claim (+ optional second voice in the hook) | short lines on the beat |
| Start from | `scripts/new_teaser.py` (scaffold in `templates/teaser/`) | `templates/build.py` (one generator script) |

When the person doesn't say, make the teaser. Motion-ad steps: `references/motion-ad.md`.

## Teaser: the steps
### 1. Read the product
Its repo first (else its site). Copy the real tokens (colors, fonts, radii, glass), icons, logo and the markup of 2-4 screens worth showing. List what it actually does and its outputs (the "kinds" of thing it hands you: these fill the slot reel). Get every claim from the product's own copy. Never invent a feature, number or customer. Only do this for a product the user owns or is allowed to promote.

### 2. Story + plan (stop for approval)
Write `STORY.md` and `PLAN.md` from `references/story.md` and `references/plan-template.md`: the pain in one moment you can hear, the reveal line ("Meet X"), one claim per feature beat, the payoff, the CTA exactly as on the site, and a scene table with film times. Show it and wait for an OK. Changing a table is cheap; re-rendering is not.

### 3. Scaffold
```bash
$PY ~/.claude/skills/saas-product-demo/scripts/new_teaser.py <product>-teaser --name "Product"
cd ~/reels/<product>-teaser
```
A plain name goes in `~/reels` (set `REELS_HOME` to change it). The scaffold has five scenes (bg, hook, reveal, feature, end) with a sample story, a copy of `ae-motion.js` and silent placeholder audio, so it passes `npx --yes hyperframes@0.10.41 check` right away. Snapshot it once to see the shape. Then duplicate `feature.html` per feature beat and add each to `index.html`.

### 4. Brand and UI
Replace `assets/brand.css` with the product's tokens and styles, then rebuild the screens inside each scene from the product's markup. Each part is its own element so it can move (rows type in, cards land, checks tick). Real copy, sample data only. Glass cards keep the product's light ink: set `color` at every scene root.

### 5. Voice
`references/voice.md`. One read of the whole script, from a recording or any text-to-speech you have the rights to use, plus the second voice for the hook if it has one. Transcribe, fill `tools/vo.json` (chunks between natural pauses, film placements), run `$PY tools/vo_place.py`. Claims then rise on their spoken words through `VF.say`. Never time-stretch: move the picture.

### 6. Music and sound
`references/music-and-sound.md`. A light, bright track around 118-132 BPM: a free bed from reels-shared, or your own licensed track. Arrange it in `tools/music.json` so the lift lands on the reveal, then run `$PY tools/music_build.py` and `$PY tools/ducks.py`. Silent under the hook. Quiet effects on UI events, clunks and ticks on the reel. No risers or impacts.

### 7. Motion
`references/motion.md`. Springs and curves from motion-toolkit, camera states per scene, claims in masks, smear driven by real velocity, the slot reel's exponential spin-up, the world sweep. The root carries `data-motion-blur="on"` with shutter 300.

### 8. Check, snapshot, render
`references/qa-and-render.md`: `npx --yes hyperframes@0.10.41 check` (0 errors), snapshots at every seam and claim, a 30 fps draft, loudness, a frozen-frame scan. Then the delivery render at 30 fps (`-q delivery -f 30`, slow with blur on) and loudnorm to -14 LUFS. The finished file goes in `final/` as `<product>-teaser-16x9-vN.mp4`. Never overwrite an earlier version.

### 9. Review rounds
Log every round in the project's `SPEC.md` (what was asked, what changed, the delivered file). Notes come in plain words ("music too dark", "build the speed"). Turn each into a number change and re-render.

## Rules
- Real UI, rebuilt: not a screen recording and not screenshots, because their parts can't move.
- The pain is felt: voice and time you can hear (dead air, a counter, a stall), never a silent face mouthing words.
- One claim on screen at a time, spoken, rising word by word on its spoken time. Claims never overlap the UI they describe.
- Every claim and the CTA match the product's own site. Sample data only: no real customers, emails, keys.
- Music sits under the voice: bed about -19 LUFS, -6 dB ducks, silent hook, swell into the reveal.
- 30 fps + light motion blur by default; speed ramps build exponentially (no instant jumps).
- Seek-safe motion only: timelines on `window.__timelines`, setter-based drivers (`AE.drive`), no `setTimeout`, no runtime random.
- Plain design: no eyebrows, tracked caps, glows or pills unless the product's own UI has them.
- Ask before spending the user's money on a voice or music.

## Making pictures

This style can make its own pictures with an image model, through `~/.claude/skills/reels-shared/tools/picture.py` (Gemini or OpenAI key) or
an image tool already connected to Claude. Read `~/.claude/skills/reels-shared/docs/pictures.md` first: say the count and get a yes before spending.

- **Make:** photos that sit inside the rebuilt interface (avatars of invented people, products, homes).
- **Look:** "natural photo, soft daylight".
- **Options:** `--shape 1:1`.

## Files
- `scripts/new_teaser.py`: starts a teaser project.
- `templates/teaser/`: the scaffold. `index.html` is the timeline and audio; `compositions/*.html` hold one scene each, with settings at the top of each script; `assets/fx.js` has the VF helpers (`say`, `words`, `wordsOut`, `letters`, `typeOn`, `wave`); `assets/icons.js` is a few Lucide icons (ISC licence beside it); `tools/` has the voice, music and duck builders.
- `templates/build.py`: the motion-ad generator.
- `references/`: story, plan-template, voice, music-and-sound, motion, qa-and-render, gotchas; motion-ad, camera-and-text, audio for the motion ad.
