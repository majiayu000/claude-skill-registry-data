---
name: open-mograph-shorts
description: >-
  Use when planning or making vertical videos, kinetic captions, social edits and 9:16 motion graphics for YouTube Shorts, Instagram Reels and TikTok.
license: MIT
compatibility: Remotion 4+, Node.js 22+, open-mograph
---

# `open-mograph-shorts` — `9:16` Vertical Shorts & Reels

Start with the [designer workflow](../open-mograph/references/designer-workflow.md) and [capability matrix](../open-mograph/references/capability-matrix.md); route existing AEP edits and inspection to the core skill rather than rebuilding the project. Before scaffolding new creative work, [refine the brief and choose a direction](../open-mograph/references/creative-direction.md). Keep exact copy, brand and exclusions. Resolve blockers, then give the working prompt and assumptions. Compare different concepts where open. Justify type, color, movement and sound from the subject.

Author `1080×1920` (`60 fps`) vertical motion graphics and lyric/OS edits engineered for mobile retention and zero UI obstruction.

Follow [motion direction](../open-mograph/references/motion-direction.md). Use `--template blank` for original work. The named starter below is a [premium morph](../open-mograph/references/premium-morph.md) example. Choose that treatment only if it helps explain the action. Preserve audio constraints.

## Safe Zones & Pacing Laws
1. **Strict `1080×1920` Safe Clearance:** Follow [Blueprint 07 — Vertical Shorts & Reels](../open-mograph/references/styles/07-vertical-shorts-reels.md):
   - Keep **top `220 px`** (`y < 220`), **bottom `340 px`** (`y > 1580`), and **right `160 px`** (`x > 920`) clear of focal captions and UI buttons so TikTok/Shorts overlays never block key content.
   - Center primary captions & heroes inside `x: 64..920 px`, `y: 260..1440 px` and enforce `<AutoFitText maxWidth={820} />` + `verifyViewportVisibility`.
2. **Opening.** Establish a recognizable subject early. Time each change to the action and allow the message to be read. A vertical canvas does not dictate pace.
3. **Chunked Kinetic Captions (`1–4` Words):** Emphasize a keyword with weight, scale or a brand accent. Never cram multi-line paragraphs near bottom frame edges.

## Workflow
1. **Scaffold & Map Audio Beats:**
   ```bash
   npx open-mograph init ./shorts-edit --template shorts
   cd shorts-edit
   npx open-mograph audio voiceover-or-track.mp3 public/audio.mp3 src/beat-sync.json --fps 60
   # Replace demo content and record direction before validating the new board.
   npx open-mograph validate-storyboard storyboard.json --require-direction
   ```
2. **Verify early and late stills.** Use a material contact or a quiet accent only when motivated. Omit the mix steps for silent work or unrequested effects under speech.
   ```bash
   npx open-mograph design-sfx storyboard.json --out src/sfx-cues.json
   npx open-mograph sfx src/sfx-cues.json out/sfx.wav --mix-music public/audio.mp3 --out-mixed out/mix.m4a
   npx open-mograph preflight src/index.ts MainComp storyboard.json
   ```
   Inspect every early & late frame to confirm zero captions touch `y > 1480 px` or `x > 900 px`.
3. **Chunked Render & Strict Beat-Sync Benchmark:**
   ```bash
   # Include audio and SFX paths only for requested tracks.
   npx open-mograph render src/index.ts MainComp out/shorts.mp4 --gl=auto --chunks=auto --audio public/audio.mp3 --sfx src/sfx-cues.json
   npx open-mograph benchmark out/shorts.mp4 --beat-sync src/beat-sync.json --strict
   ```
