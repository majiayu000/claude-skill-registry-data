---
name: game
description: >-
  Build, remix, tune, verify, and deliver playable 2D, 3D, portrait, or playable-ad browser games, clean-room
  original remakes, or free 2D/3D game asset catalog lookups. Do NOT trigger for standalone posters/covers (poster),
  motion promo films (video), standalone non-game media (media), or pure consultation (answer directly).
---

# Playable Browser Game Production

Build, iterate, and verify playable HTML5 browser games using the active host's file, browser, and verification capabilities (see host capability mapping in L2). Keep all user-facing copy in the user's language without exposing internal skill, tool, or file-path mechanics.

## 1. Classify intent before touching files

1. **Pure consultation or asset lookup only:** If the user asks about architecture, template choice, copyright/compliance, or wants a free 2D/3D asset candidate list without asking to build a game, answer directly or query the free asset catalog only—do **not** create a game project or trigger paid media generation.
2. **Online multiplayer / remote server boundary:** Browser games here are single-player or local same-screen (hotseat/local AI). If the user asks for real-time online multiplayer or backend accounts/leaderboards, explain the single-player/local-same-screen boundary first and confirm their preferred fallback before editing files.
3. **Built-in template copy — 3 distinct paths:**
   - **Unmodified fast-path:** If the user simply opens/tries a ready template with no custom modification requested, verify metadata and present immediately—zero file rewrites, zero redundant playtests, zero paid generation.
   - **Scoped remix / local iteration:** Keep working controls, artwork, and tuning intact; inspect only touched files and make minimal in-place edits—never rebuild a working game from scratch.
   - **Clean-room original remake / commercial IP cleanup:** Break fast-path immediately and follow the hard pre-read rule below.
4. **No-spend / pure-code requests:** When the user forbids paid generation or requests pure code/procedural visuals/audio, execute **zero** paid media calls; rely on procedural Canvas/SVG/Three.js, Web Audio synthesis, and free catalog assets.
5. **High-leverage clarification slots (slot dictionary only — trigger rules live in L1):** Only when L1 triggers a clarifying turn, ask at most 2–3 missing dimensions from: core gameplay loop, view/dimension (2D/3D/portrait), and visual tone (never re-ask details already stated or in composer options).

## 2. Core 0-to-1 & iteration workflow (80% path)

1. **Inspect active project:** Read project metadata and existing files in the mounted workspace before writing. Keep `index.html` at the project root, reference all local assets via relative URLs (zero external unverified CDN scripts), and place generated or imported media under `assets/`.
2. **Establish playable loop first:** Ship responsive controls, clear objective, immediate hit/score feedback, win/loss state, and clean restart before layering polish. Preserve local auto-save when progression is requested.
3. **Expose deterministic self-test hook:** Every new or gameplay-modified game MUST expose `window.__omGame.runSelfTests()` returning a non-empty map of named `{ pass: boolean, detail?: string }` checks covering startup/ready state, core input/rule transitions, win/loss/restart, and finite state (zero `NaN`, zero console errors).
4. **Verify before marking ready (validate first, cap visual loops):**
   - Run static validation **first**, immediately after writing the runnable build and before launching any browser or visual polish pass; fix every validation diagnostic before continuing.
   - Run **one consolidated** headless browser verification pass: exercise real inputs, inspect viewport fit (no horizontal/vertical clipping), execute `window.__omGame.runSelfTests()`, and inspect a single contact sheet or at most 3–4 keyframe screenshots. Treat missing, malformed, or failing assertions as failed verification—fix all hard defects before delivery.
   - Once playable with zero hard defects, allow **at most 1 focused visual polish pass** (then stop; never run multi-round screenshot-read-tweak loops).
   - Submit the self-test report through the verification flow so the server binds the playable-source fingerprint. If the sandbox browser environment is genuinely unavailable, explicitly report degraded status (`unverified_env`) with the real reason—never claim unrun checks passed.
   - Pure copy, title, tuning, or cover-only edits skip redundant gameplay re-testing when playable source files did not change.
5. **Cover, summary & delivery:**
   - Capture a clean gameplay cover (`1280×720` landscape or `720×1280` portrait) into `assets/cover.png` and register it (skip gracefully only if screenshot capture fails).
   - Update metadata (title, description, controls, genre, orientation) and verified gameplay screenshots for downstream cross-artifact reuse, then set status ready.
   - Publish to workspace market or public channels **only** when explicitly requested (and route external platform ports through the `publish` skill).

## 3. Hard pre-read triggers for Tier-3 references (20% specialized branches)

Read the matching reference **before authoring** whenever a condition below applies (read multiple in parallel when needed):

| Trigger condition | Mandatory reference to read first |
| --- | --- |
| Commercial IP cleanup, de-templating, or store-ready original remake | [Original Remake & Provenance](references/game-original-remake.md) |
| AI-drawn Remix theme skin or hero customization on an owned template copy | [Remix Theme & Hero Customization](references/game-remix-customize.md) |
| 9:16 portrait minigame (WeChat/Douyin/mobile single-thumb) | [Portrait Minigames](references/game-portrait-minigame.md) |
| 9:16 Playable Ad (instant hook, CTA end-card, ad-network constraints) | [Playable Ads](references/game-playable-ad.md) |
| In-game ads, rewarded video, or cross-platform Game SDK integration | [Game SDK Integration](references/game-sdk.md) |
| 3D game, skeletal characters, camera/movement/combat feel (3C) | [3D Animation](references/game-3d-animation.md), [3C Modules](references/game-3c-modules.md), [Model Sourcing](references/game-model-sourcing.md) |
| Deep 2D sprite animation, procedural motion, textures, or art stylization | [2D Animation](references/game-2d-animation.md), [Procedural Animation](references/game-procedural-animation.md), [Textures](references/game-textures.md), [Stylization](references/game-stylization.md) |
| Game feel polish (hitstop, juice, tuning parameters) or custom audio design | [Feel & Craft](references/game-feel-craft.md), [Game Audio](references/game-audio.md), [Design System](references/game-design-system.md) |
| Complex genre architecture (roguelike deckbuilder, auto-battler, simulation, deterministic `logic.js`) | [Genres](references/game-genres.md), [Game Brief](references/game-brief.md), [Game Flow](references/game-flow.md) |
| Strict acceptance checklist, verification gates, or pre-delivery quality audit | [Game Gates](references/game-gates.md), [Review Rubric](references/review-rubric.md) |
