---
name: kinetic-story-director
description: >-
  Direct and render humanlike, non-robotic animated explainer videos in a dynamic
  multi-style timeline (mixing 2D articulated character acting, editorial motion
  graphics, hand-drawn sketch/notebook diagrams, 2.5D parallax cutouts, and spatial
  3D) synced to ElevenLabs word timestamps. Use when the user asks to create an
  animated explainer video, viral YouTube Short/Reel/TikTok animation, motion-graphics
  explainer, or multi-style narrative video without repetitive single-theme templates.
---

# Kinetic Story Director

Orchestrate a **multi-skill, anti-robotic animation pipeline** using free MIT web rendering (`engine/`) + FFmpeg + **ElevenLabs** word-timestamp voiceover. Never lock a full video into one static style or linear keyframe loops.

## Companion Skills (Activate Together)

Combine this orchestrator with its specialist skills as needed per project:

- **`elevenlabs-sound-director`** — ElevenLabs `with-timestamps` voice synthesis, pause trimming, tactile DSP SFX, and `-14 LUFS` anti-masking mix.
- **`character-acting-2d`** — 2-bone IK grounded poses, anticipation/overshoot acting, blink-masked expressions, and `toWorld` prop grips.
- **`multi-style-motion-gfx`** — Switching and blending `editorial-motion`, `sketch-notebook`, `collage-25d`, and `spatial-3d` scenes cleanly on one timeline (including optional `image-generator` / `flow-generate` cutouts).
- **`visual-motion-critic`** — Mandatory Gate 1 (`storyboard.jpg`), Gate 2 (`motion_grid.jpg`), and FFmpeg freeze/black/LUFS verification before delivery.

Read [references/viral-story-formulas.md](references/viral-story-formulas.md), [references/multi-style-grammar.md](references/multi-style-grammar.md), and [references/anti-robotic-laws.md](references/anti-robotic-laws.md) before authoring `beats.json` or `scenes.js`.

## End-to-End Pipeline

All scripts live in `scripts/` inside this skill directory (`<SKILL_DIR>/scripts/`). For browser-driven intake (template, voiceover upload, script, creative guidance, agent selection, live terminal, and time estimator), launch [`studio_server.py`](scripts/studio_server.py); when executing a generated `PRODUCTION_BRIEF.md`, treat all pre-supplied brief fields as final and run non-interactively through `--mode render`.

### 0. Intake Gate (Aspect Ratio, Template & Variety History)
When invoked with a topic, script, or voiceover file:
1. **Aspect Ratio (Ask Once):** If the user has not already specified **`9:16`** (1080x1920 Shorts/Reels/TikTok) or **`16:9`** (1920x1080 YouTube), ask once upfront before storyboarding or scaffolding, then continue per the user's intent without re-asking during revisions.
2. **Analyze Old Visual Plans & Pick Template:** Run `history_db.py analyze` BEFORE storyboarding beats to inspect cached old visual plans (worlds, light/dark polarity, opener styles, shot sizes, transitions, and visual motifs) and get a `replan_blueprint`:
   ```bash
   python "<SKILL_DIR>/scripts/history_db.py" analyze
   ```
   Review `old_plans`, `avoid_from_recent` (especially recent worlds, palettes, and overused `motifs`), and `replan_blueprint`. Offer/apply one of the 8 built-in templates (`character-story`, `stick-figure-acting`, `animal-story`, `what-if-scenario`, `documentary-film`, `editorial-explainer`, `blueprint-breakdown`, `kinetic-3d-hook`) or default to the fresh auto-recommended template (`--template auto`) unless the user requests a specific one.
3. **Preserve Supplied Voiceover:** If a user-supplied `.mp3`/`.wav` voiceover exists in the project folder, align it with `--input-audio "<file>"` rather than regenerating narration.

### 1. Scaffold Project
```bash
python "<SKILL_DIR>/scripts/init_project.py" "<project_dir>" --template auto --ratio 9:16
```
Use `--list-templates` to inspect all templates in [templates/catalog.json](templates/catalog.json). Note that `render_video.py --mode render` automatically caches finished renders into the local SQLite history DB (`~/.kinetic-studio/history.db`) so consecutive videos stay visually fresh.

### 2. Retention Script & Multi-Style Beat Plan (`beats.json`)
Write `beats.json` using curiosity-loop pacing and **dynamic multi-style switching**, explicitly diverging from the analyzed `old_plans`:
- **Hook (`B1`):** `<= 3.0s`, opens a visual + narrative tension gap immediately, using a fresh `stage_world`, `palette_id`, `polarity`, `opening_style`, and opener `shot_size` per `replan_blueprint`.
- **Style diversity:** Use **at least 3 distinct styles** (`character-acting`, `editorial-motion`, `sketch-notebook`, `collage-25d`, `spatial-3d`) across any video `>= 12s`. Never repeat the same style on consecutive beats unless changing shot scale drastically with `allow_same_style_reason`.
- **Fresh visual metaphors:** Check `avoid_from_recent.motifs` from `history_db.py analyze` and choose distinct `visual_metaphor` concepts instead of reusing recent setups (e.g., rotate away from recent desk/phone/room metaphors).
- **Comprehension first:** Every beat declares `comprehension_goal`, `visual_metaphor`, `shot_size`, `camera`, `transition`, and `sub_events` (visual state changes at least every `<= 2.2s`).
- Share the script & beat plan with the user before spending ElevenLabs credits if they are in the loop.

### 3. Voiceover Synthesis & Exact Word Sync
```bash
python "<SKILL_DIR>/scripts/voice_sync.py" "<project_dir>"
```
Supports `ELEVENLABS_API_KEY` (default, `--tts-provider elevenlabs`), `GEMINI_API_KEY` (`--tts-provider aistudio`), or Web Studio Settings (`~/.kinetic-studio/settings.json`). Outputs `voice.wav` (dead air trimmed cleanly) and exact `words.json`. For offline/credit-free prototype testing, pass `--fallback-tts`.

### 4. Timeline Lock, Novelty & Anti-Robotic Audit Gate
```bash
python "<SKILL_DIR>/scripts/plan_and_audit.py" "<project_dir>" --auto-replan
```
Anchors every beat cut **2 frames before its cue word**, analyzes cached old visual plans in `history.db` (`novelty_score` + `replan_suggestions`), optionally replans repeated template/world/palette/opener/transition choices (`--auto-replan` or `--strict-variety`), and rejects single-style, static, or repetitive camera plans before writing scene animations.

### 5. Author Multi-Style `scenes.js` & Sound Mix
Write `<project_dir>/scenes.js` importing shared deterministic primitives from `/engine/core/`:
- `math.js`: `spring`, `EASING`, `anticipateAndGo`, `squashScale`, `stagger`, `seededRnd`
- `rig2d.js`: `drawCharacter`, `ACTED_POSES`, `faceAt`, `computeRigGeometry`
- `styles.js`: `drawRoomStage`, `drawDocumentaryStage`, `drawDocumentaryLowerThird`, `drawAnimatedSplineChart`, `drawHighlightedHeadline`, `drawSketchNode`, `drawTornPaperCard`, `drawBox3D`
- `lighting.js`: `drawLightVeil`, `drawDustMotes`, `drawVignette`

Then build low-level non-robotic SFX (`yt-dlp` real YouTube clips cached locally with automatic DSP fallback, plus animal SFX `chirp`/`meow`/`bark`/`rustle`/`footstep`) and even lower voice-ducked continuous BGM mastered to `-14 LUFS`:
```bash
python "<SKILL_DIR>/scripts/sfx_studio.py" "<project_dir>"
```
Pass `--no-yt` for offline DSP fallback, or adjust `--sfx-level` (default `0.50` = half of voice) / `--bgm-level` (default `0.25` = half of SFX).

### 6. Visual QA Gates (Before Final Render)
1. **Gate 1 — Storyboard Stills:**
   ```bash
   python "<SKILL_DIR>/scripts/render_video.py" "<project_dir>" --mode stills
   ```
   Inspect `<project_dir>/out/storyboard.jpg` and individual PNGs in `out/board/` via `read_file`. Fix composition, lighting contrast, grounded anatomy, or text overlaps.
2. **Gate 2 — Motion Flipbook Grid:**
   ```bash
   python "<SKILL_DIR>/scripts/render_video.py" "<project_dir>" --mode motion-grid
   ```
   Inspect `<project_dir>/out/motion_grid.jpg` via `read_file` to verify anticipation, overshoot/settle, transition seams, and zero static frames.
3. **Final Render + Technical Audit:**
   ```bash
   python "<SKILL_DIR>/scripts/render_video.py" "<project_dir>" --mode render
   ```
   Check `<project_dir>/out/render_qa.json` (`passed: true`, zero `freezes`, zero `blacks`) and confirm the final `.mp4` path + ElevenLabs credit usage from `out/costs.json`.
