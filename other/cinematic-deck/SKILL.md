---
name: cinematic-deck
description: Use when the user wants to turn a talk, lesson, course outline or existing slide deck into a cinematic, story-driven, real-time 3D "film deck" — a single offline HTML file that plays as a short film (auto) or steps beat by beat (presenting), with a protagonist, scene-per-idea storytelling, recap slides that hold on screen, a presenter outline that jumps to every slide, and an adaptive performance budget. Triggers include 「把我的投影片做成電影感／故事感」「做一部像《一隻台灣藍鵲》那樣的簡報」「cinematic deck」「3D 故事簡報」「紙紮動畫投影片」, or a request to reproduce / adapt the cinematic-deck production workflow for a new topic.
---

# Cinematic Deck — the production workflow

This skill reproduces how the showcase film *一隻台灣藍鵲：從文字接龍，到會做事的 AI 代理人* was made, so it can be
applied to any topic: a story film that teaches, rendered live in the browser (three.js + GLSL), shipped as one HTML file.
The magpie film is one successful example — the workflow and the engine are what this skill is about.

Demo: https://romanticamaj.github.io/cinematic-deck/ · Template: https://github.com/romanticamaj/cinematic-deck

**Core principle:** a story film, not a deck of questions. One protagonist, one companion that *grows* one ability per
scene, every scene carries exactly ONE core idea, and every scene ends with a plain **recap slide** that states that
idea like a traditional slide — and can stay on screen as long as the presenter talks.

## The shape of the film (lint and e2e enforce it)

What the user gets — make sure they know this before anything else:

```
title card ──► scene 1: 2–4 story beats ──► recap slide ──► scene 2: story beats ──► recap slide ──► … ──► finale
(key art,       (one place, one idea, a                         (the slide holds until the presenter
 film title,     camera move per beat)                           clicks; ☰ top-right jumps to any scene
 loader)                                                         or any slide)                          (all N ideas
                                                                                                         on one map +
                                                                                                         the contact)
```

`npm run lint` fails if a story scene has no recap slide, if the slide is not its last beat, if there is no finale or
it is not last, or if `deck.json` has no `card.title`. `npm run e2e` walks the whole film with "next" like a presenter
and fails if the order is not exactly this; it also checks the outline, slide holds, autoplay and the S / ← keys.

## Before you start — and ask about Codex in the first story conversation

Read the user's material first (outline, slides, notes, links). In the **same first message** where you start
talking about the story, raise the pictures — most users cannot draw this look by hand, and a coding agent cannot paint it in code:

> 這部片的角色、主視覺、道具參考圖，要用 AI 畫參考圖。我建議用 Codex（OpenAI 的 CLI）來畫：它能照同一句風格描述畫出一整套
> 一致的角色和場景參考，我再照參考圖用程式搭出 3D 場景。要用 Codex 嗎？

Ask it as a question with options (a multiple-choice prompt if your agent has one): **Codex (recommended)** · another image model
they run themselves (you write each prompt, they save the PNG at the given path) · images they already have · no
images (procedural paper geometry only — it works, it is just plainer). If they pick Codex:

- **If you are Codex:** check that this session can generate images (you have an image tool). If it can, you draw
  every reference yourself; nothing to install. If it cannot, say so and offer the other options.
- **Any other agent:** check `codex --version`; if missing, offer `npm i -g @openai/codex` (ask before installing).
  Login is the user's: they run `codex login` in a terminal (in Claude Code: type `! codex login` in the prompt). It
  opens a browser; never type credentials for them.

Right after phase 0 (the template is scaffolded and builds), prove it once, from the project root:
`npm run art -- prop test "a paper lantern on a plain background"` prints the prompt and the PNG path — Codex draws it
in-session; other agents add `--run` (it launches the Codex CLI). Show the image, delete it. Now the style anchor and
the key art can be decided together with the story.

Then settle, in conversation, the four things the whole film hangs on — propose concrete options, don't interrogate:

1. **Audience and the N ideas** — one scene per idea, ordered so each builds on the previous. 5–12 works well
   (lint allows 3–15 by default; set `"lint": { "minScenes", "maxScenes" }` in `deck/deck.json`).
2. **Protagonist + growing companion** (Gary + a paper magpie that gains words → tools → keys → a flock). The
   companion's growth IS the curriculum.
3. **World and look** (paper-craft dioramas of real places in the demo; any coherent handmade look works).
4. **Where it will be shown** (projector / laptop / phones) → sets the performance budget.

Write these into `story/STORY.md` before any code; get a second-model review of the story and revise. When Codex is set
up, pick the style anchor now (2–3 one-sentence styles that fit the world → `art-src/style.md`) and generate the key
art first: one picture that shows the whole world sells the story to the user better than any table.

## First slide in 10 minutes (do this right after setup, then once per idea)

Show the user one working scene + recap slide before investing in art. For each outline point, run this loop and
keep a checklist table in the conversation (`scene · SCRIPT · SLIDES · scene file · slide reviewed`):

1. Ask for (or propose) the scene's ONE idea. Turn it into a slide: a title ≤ 20 units with the original term in
   brackets for jargon (`上下文（Context）`), and 2–4 points ≤ 22 units. Get the user's OK on the words.
2. `npm run new-scene -- <id> "<title>"` — creates `deck/scenes/<id>.js` (a placeholder paper diorama that needs no
   art), registers it before the finale, and adds a SCRIPT entry and a SLIDES entry to `deck/script.js`.
3. Replace the stub words in `deck/script.js` (place, core, captions, notes, the slide). Optionally add `REFS[<id>]`
   (open every link first).
4. `npm run lint` → fix until green (it also catches SLIDES/REFS keys with typos and unknown vendors).
5. `npm run build`, open `docs/index.html#<id>-<story beats + 1>` (or jump to the scene and press **S**), and look at
   the full-frame slide. Screenshot it for the user (see quality-loop).
6. Open the outline (**☰** or **T**): the scene row and its 「投影片」row must both be there and land correctly.

Only then replace the placeholder diorama with the real scene (phase 4).

## Workflow (phases in order; each has a deliverable you show the user)

| # | Phase | Deliverable | Reference |
|---|---|---|---|
| 0 | Scaffold from the template; the demo builds and plays | `npm run build` → `docs/index.html` | [setup](references/setup.md) |
| 1 | Story: premise, cast, scene table (place · time · one idea · hero beat) | `story/STORY.md` | [story](references/story.md) |
| 2 | Script **and recap slides** for every scene; cited facts | `deck/script.js` (SCRIPT, SLIDES, REFS), `deck/facts.js`; lint green | [script-format](references/script-format.md) |
| 3 | Art: characters, key art, prop references | `art-src/**`, `deck/assets/*.webp` | [art-pipeline](references/art-pipeline.md) |
| 4 | Scenes: one file per scene, camera per beat | `deck/scenes/*.js` | [scene-cookbook](references/scene-cookbook.md) |
| 5 | Review loop: shots → contact sheet → five biggest differences → fix | screenshots each round | [quality-loop](references/quality-loop.md) |
| 6 | Teaching layer check: the film's shape, slides hold, outline jumps, references, finale | `npm run e2e` passes | [scene-cookbook](references/scene-cookbook.md#teaching-layer) |
| 7 | Sound: a music bed per scene (neighbours may share), ambience, real one-shots, cues | `npm run audio` passes | [sound](references/sound.md) |
| 8 | Performance: whole film on a strong and a weak GPU | `npm run perf` / `perf:igpu` pass the budget | [performance](references/performance.md) |
| 9 | Ship: build, verify, publish, tag, release | live URL + release | [ship](references/ship.md) |

## Art and reference images — ask the user, step by step

Generated images carry the look (characters, key art, the POV hands) and guide the 3D build (prop references).
Before generating anything, ask — one question at a time, with concrete options (a multiple-choice prompt if your agent has one):

1. **Image source.** Usually already decided in the first story conversation (see "Before you start"). If not: Codex
   CLI (recommended; `npm i -g @openai/codex`, then the user runs `codex login`), another image model the user runs,
   images they already have, or none (procedural geometry only — the placeholder scenes still work).
2. **Style anchor.** Propose 2–3 one-sentence styles that fit the story's world; the chosen one goes into
   `art-src/style.md` and is pasted verbatim into every prompt.
3. **The image list.** A table the user approves: cast poses (front / side / pointing / sitting …), the key art, the POV
   hands for the slides, 2–4 references per important prop.
4. **Batch by batch.** Before each run say what will be generated (and that it takes minutes and uses their image
   quota); after it, show the images and ask approve / redo / adjust. Never use or commit a real person's photo.

`npm run art -- <character|pov|keyart|prop> <name> "<subject>" [--area <area>] [--run]` writes the prompt from the
template (keying contract included) and, with `--run`, calls Codex and prints the next step. Details:
[art-pipeline](references/art-pipeline.md).

## Performance is a test

`npm run perf` (and `npm run perf:igpu` for a weak GPU) plays the whole film in Chrome and judges it against the
budget in `deck/deck.json` `"perf"`: **dropped frames** and the **worst freeze** (what the audience sees, measured
against the display's own refresh), **median** frame cost per scene, and **main-thread stalls during playback**.
`-- --save` refreshes the committed baselines `perf/*.json`, which `npm test` checks. Run it after every scene and
before every release; fix the named scene when it fails. Details: [performance](references/performance.md).

## Sound is a test too

Music, ambience and real-world one-shots live in `deck/audio/` and are inlined into the HTML. Ask the user before
generating or downloading any of it (music generators cost credits; one-shots must be CC0 with the source listed).
`npm run audio` measures every file (EBU R128 loudness, true peak) and plays every scene in Chrome, recording the
engine's own output. It fails on a nearly silent file, a file that peaks near full scale, a scene more than 2 LU louder
than the rest of the film, or ambience that is not 12–22 dB under the music. The ear found each of these in the
showcase first; now the test does. Details: [sound](references/sound.md).

## The recap slide is the teaching contract

- **Jump to it:** the outline (☰ top-right, or **T**) lists the title card, every scene and every slide; **S** jumps
  to the current scene's slide; `#<id>-<n>` deep-links; every jump lands on the *complete* slide.
- **Stay on it:** manual mode holds the complete slide until the next click; autoplay dwells `max(3 s, 1.5 s × points)`
  on it, then continues; **K** pauses (autoplay or not) and keeps the slide on screen until K again.
- Never put a slide anywhere but the last beat of its scene; never hand-place slide text in a scene file.

## Art direction (from what the showcase's audience rejected)

A film, not a web page: letterbox bars, blackout chapter cards, a film-slate advance cue, cinematic serif titles;
no coloured side bars, pill buttons, rounded cards floating over the picture, or "第 N 問" question cards. The title
card is a game-style title screen (key art, film title, a loader that belongs to the world).

## Pitfalls — each happened in the showcase; the fix is the rule

| Symptom | Rule |
|---|---|
| Characters/birds sink into tables or rocks | Raycast the real surface; feet go on it (`0.27 × scale` below a magpie's origin). |
| Text on props is tiny, broken or spills off the object | Paint it into a mipmapped 1024² canvas texture on the surface, ~85% of its width, measured after fonts load; check overlaps with other painted text. |
| Thin lines turn into dots, gold trims into specks, stripes shimmer | Anti-alias with `fwidth` (widen + fade below a pixel); colour cut edges of coloured paper darker; keep the `face` attribute when merging `card()` geometry. |
| Everything looks broken on Retina / 2× screens | Canvas box in whole CSS pixels at real DPR (the engine does this) — never a fractional size. |
| Quality drops to blurry on a fast GPU | Don't judge from frame intervals (a 30 Hz Remote Desktop is not a slow GPU); use GPU timers; never adapt while loading. |
| Stutter at start / at cuts | Preload behind the title card; fixed-size 3D buffers; no `readPixels`, no target reallocation, no DOM links placed by offscreen warm-up draws. |
| GPU timer says every frame costs ~16.6 ms and quality drops to blurry | On some local 60 Hz displays the timer includes the wait for the display. Judge by dropped frames; lower quality only when frames actually drop (the engine does this). |
| A generated JS/Python file has `'\n'` turned into a real line break → unterminated string | Write files with your agent's file-writing tool (not shell heredocs/echo); in code use `String.fromCharCode(10)` when unsure; grep after writing. |
| Ambience inaudible although "it's there" | A conversion measured float64 samples as float32: every bed came out at -45 to -70 LUFS. `npm run audio` fails any file under -40 LUFS. |
| One moment is far louder than the film (the lantern release) | Two sounds that both swell for ~2 s were triggered together (stinger + whoosh). Trim with `music.stingerLevel` / `sfx.json level.cue`; `npm run audio` fails a scene > 2 LU over the median. |
| Build "succeeds" but the page is stale (Windows) | `npm run build` runs Python with `-X utf8`; after every build confirm the exit code and that `docs/index.html` changed before shooting screenshots. |
| A background image-generation run overwrote a reference | Wait for or stop background runs before committing; `codex-log*.txt` is gitignored. |

## Hand-off checklist

`npm test`, `npm run lint`, `npm run verify`, `npm run e2e`, `npm run audio`, `npm run perf` pass (`perf:igpu` too when it will run on
laptops) · baselines in `perf/*.json` refreshed · live URL checked in Chrome, Safari (Retina) and on a real phone · README with screenshots and controls ·
versions bumped together (package.json, plugin.json, marketplace.json) · tagged release with the offline HTML.
