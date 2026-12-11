---
name: roblox-style-video
description: |
  Roblox video generation for R6/R15 blocky avatars: generate 9:16 shorts, storyboards, offline MP4/GIF animatics, I2V/T2V prompts, and anti-drift checks.
  Use when the user wants Roblox AI videos, Roblox-style avatar animation, blocky 3D character shorts, machinima, Obby skits, Douyin/Xiaohongshu/TikTok or YouTube Shorts, character turnaround sheets, or prompts for Kling (可灵), Seedance/Jimeng (即梦), Hailuo MiniMax (海螺), Wan (通义万相), Sora, or Runway. Also use for fixing inconsistent Roblox characters, human fingers, Lego C-claws/studs, Minecraft voxels, realistic faces, or rubbery limbs.
  中文触发词包括 Roblox 视频生成、罗布乐思方块人短视频、R6/R15 动画、Obby 跑酷与 Bacon Hair 小剧场、竖屏剧情分镜、角色一致性、眼神表演控制、防长五根人类手指/乐高积木凸点C型爪与 AI 视频防串味。
license: MIT
metadata:
  version: "1.12.0"
---

# Roblox Style Video Skill

## Core Objective / 核心目标

An Agent Skill (`SKILL.md` + references + zero-dependency Node.js 3D video engine & CLI scripts) that **directly generates complete 9:16 Roblox-style blocky avatar short videos (`.mp4` + `.gif` + 3-view turnaround `.png` + multi-shot storyboard `.png`) offline on the local machine**—with zero external platforms, no Kling/Seedance/Sora accounts, and no API keys required—while also compiling optional I2V/T2V prompt packs when requested.

Respond in the user's language (`en`, `zh`, `zh-tw`, `ja`, `ko`, `es`, `fr`, `de`, `pt`, `ru`). When the user requests bilingual output or uses domestic Chinese video engines (Kling 可灵, Seedance/Jimeng 即梦, Hailuo 海螺, Wan 通义万相), provide localized explanations alongside English generation prompts and Chinese prompt equivalents.

General video diffusion models default to human anatomy, Lego minifigures, or Minecraft voxels when prompted vaguely with "Roblox character." This skill prevents style drift by locking **eight authentic Roblox visual invariants** before writing motion prompts:

1. **Canonical Stud Proportions (`2×2×1` Torso + Four Flush `1×2×1` Limbs)**:
   - Torso is a wide, flat-chested `2.0 × 2.0 × 1.0` stud chamfered rectangular block.
   - Left and Right Legs are `1.0 × 2.0 × 1.0` stud rectangular blocks sitting **flush side-by-side** directly under the torso (`1 + 1 = 2` studs wide, matching the exact torso width with zero thigh gap and no separate protruding sneakers).
   - Left and Right Arms are `1.0 × 2.0 × 1.0` stud rectangular blocks hanging **flush** against the left and right sides of the torso (`4` studs total shoulder span).
2. **Solid Blocky Hands (No Human Fingers AND No Lego C-Claws)**:
   - Standard Roblox Blocky (`R6` / `R15` / `Chibi-Plushie`) arms end in **solid chamfered `1×2×1` rectangular block tips** (`fingerless and clawless solid beveled rectangular block hands, zero human fingers, zero Lego C-shaped hook claws`). C-shaped claw hooks belong to Lego minifigures and must be blocked.
3. **Classic Roblox Barrel-Beveled Head (`SpecialMesh Head`)**:
   - A `1.2 × 1.2 × 1.2` stud (`1:1` aspect ratio) barrel cylinder with **deep curved top and bottom fillets** and a smooth studless top surface (never a tall narrow cylinder, never a Lego stud on top, never a sharp Minecraft cube).
4. **Flat 2D Roblox Face Decal**:
   - Iconic screen-printed 2D face decal (`Classic Smile :)`, `Check It`, `Chill`, `Shocked Ring Eyes`, `Waterfall Tears`, or `Blush Anime UGC Decal`) painted flat on the front of the head (`no 3D protruding human nose, no realistic eyeballs, no mouth cavity`).
5. **Authentic Roblox Studio Materials & Multi-Part Props (Zero Lego Floor Bumps)**:
   - Character limbs and torso use satin-gloss `SmoothPlastic` with crisp edge bevels. Environments use authentic smooth Roblox Studio materials (`SmoothPlastic`, `WoodPlanks`, `Concrete`, `Slate`, `Grass`, `Neon`, `Glass`) with flat architectural seams—**never** prompt `studded floor` or `raised studs`, which triggers circular LEGO bumps in diffusion models. Build props as recognizable multi-part Roblox Studio assemblies (e.g., twin-bell alarm clock with white dial and hands, Linked Sword with golden crossguard, espresso machine with portafilter, DOORS `050` brass-plaque door) rather than featureless single-box primitives.
6. **Roblox UI & Gear Signatures (`BillboardGui`, `Speed Coil`, `Bloxy Cola`, `Highlight`)**:
   - Use recognizable Roblox visual shorthands: overhead white rounded-rectangle `BillboardGui` chat bubbles, `@DisplayName` overhead tags, 3D UGC hair (`Bacon Hair`, fluffy anime bob/twin-tails), glowing red `Speed Coil` around the arm block, or a red `Highlight` damage outline flash on slapstick impacts.
7. **Motor6D Joint Physics & Single-Action Clip Budget**:
   - Strict mechanical hinge rotation at shoulders, hips, and neck for `R6` (or clean segmented bends for `R15`), with at most **one primary body action and one camera move** per 4 to 5 second generation clip.
8. **First-Frame I2V Anchor**:
   - Generate or render a static character turnaround sheet and shot keyframes before running video diffusion whenever multi-shot clothing or face consistency is required.

## Seven Production Modes / 七种工作模式

Select the mode that matches the user's current stage, or chain them end-to-end for a full episode:

0. **Direct · 导演分镜 (1–2 minute shorts / 短剧)**: turn a script or story beats into a fully covered, blocked and paced episode spec plus a director's shot list that ends with the story's rise and fall (`scripts/director.mjs`, `references/cinematography-and-editing.md`, `references/story-design.md`). Use this first for anything longer than ~20 s or with dialogue.

1. **Avatar · 捏人设定**: build an authentic Roblox Character DNA card (`BrickColor` codes, `2×2×1` / `1×2×1` stud lock, 3D UGC hair/gear) and a 3-view turnaround image prompt (`scripts/avatar_spec.mjs`).
2. **Storyboard · 黄金分镜**: break a 15s, 30s, or 45s vertical 9:16 idea into a 0 to 3s hook, escalation shots, overhead Roblox chat bubble lines, and a payoff or seamless loop (`references/short-video-beats-and-audio.md`).
3. **Prompt-Compile · 提示词编译**: compile each shot into positive prompts, negative anti-drift tokens, and camera commands for Kling, Seedance/Jimeng, Hailuo, Wan, Sora, or Runway (`scripts/shot_compiler.mjs`).
4. **Rescue · 翻车救场**: lint a failing prompt or diagnose rendered video defects such as human fingers, Lego C-claws/studs, separated non-Roblox legs, face morphing, foot sliding, or outfit drift (`scripts/drift_check.mjs` and `references/rescue-and-anti-drift.md`).
5. **Remix · 爆款拆解与二创**: adapt one of six viral short-video formats from Douyin, Xiaohongshu, and TikTok (`references/viral-archetypes-catalog.md`).
6. **Render & Package · 3D预览渲染与归档**: render 3D Roblox turnaround sheets, 9:16 storyboard contact sheets, and animated `.gif` / `.mp4` animatics (`scripts/render_preview.mjs`), and write a reproducible episode folder (`examples/`).

## Intake Checklist / 需求确认清单

Ask only for details that change the character geometry, shot timing, or target video engine. If the user asks for an immediate draft, apply the defaults below and state them briefly.

Key inputs:

- **Topic or scenario / 剧情脑洞**: e.g., Monday morning alarm meltdown, bestie outfit contrast, obby parkour storytime, cozy miniature café tycoon.
- **Avatar style / 小人风格**:
  - `chibi-plush`: rounded blind-box vinyl proportions, oversized UGC hair/headwear, Octane studio lighting (most popular on Xiaohongshu and Douyin).
  - `classic-noob`: iconic yellow cylindrical head, blue torso, green legs, rigid R6 blocky charm.
  - `ugc-streetwear`: R15 blocky body with puffy jacket, headphones, beanie, or layered Y2K accessories.
  - `corporate-worker` / `cozy-chef` / `obby-runner`: role-specific outfits on a blocky base.
- **Target video model / 目标生成工具**: Kling (可灵), Seedance/Jimeng (即梦), Hailuo MiniMax (海螺), Wan (通义万相), Sora, or Runway.
- **Workflow mode / 生成路径**: First-Frame Image-to-Video (`I2V`, default for multi-shot consistency) or direct Text-to-Video (`T2V`).
- **Duration and aspect ratio / 时长与画幅**: default `15s` (4 shots) or `30s` (8 shots) in `9:16` vertical format (`1080x1920`).

Default assumptions when unspecified:

- **Primary execution path (`local3d` — Direct Video Generation)**: Whenever the user asks to create, test, or generate a Roblox-style short video, **always render the actual `.mp4` + `.gif` + storyboard `.png` + turnaround `.png` video package directly** using `node scripts/render_preview.mjs --spec <episode.json> --out-dir <dir>`! Do **not** stop at text-only prompts or claim an external platform (Kling/快手, Seedance/即梦, Hailuo, Wan, Sora, Runway) is required. Include external engine prompts via `shot_compiler.mjs --spec <episode.json>` only as a companion file or when explicitly requested.
- **Characters must act, not stand**: every speaker needs a `dialogue[]` line (`{ "speaker": "mo", "zh": "…", "en": "…", "emotion": "excited" }`) — the renderer's acting layer then plays Roblox-style talking: rigid R6 arms swing at the shoulders, head nods / tilts, and the face swaps to half-open / open mouth decals on every syllable. Listeners nod, an `expressionTo` change lands with a body take, and a held face shows in the body (tears slump, grin bounces, angry folds the arms). Give non-dialogue beats a gesture `pose` (`shrug`, `facepalm`, `point`, `dance` … below) instead of `idle`. Faces stay the flat Roblox decal set; nothing bends (no elbows, no fingers).
- **UTF-8 file safety**: Always pass `--out <file>` to `avatar_spec.mjs`, `shot_compiler.mjs`, and `drift_check.mjs` instead of shell `>` redirection (which writes UTF-16 LE BOM in Windows PowerShell).
- **Aspect ratio & pacing**: `9:16` vertical, `quality: standard` (360×640 animation plates, characters and camera animated on every delivered frame, delivered as 1080×1920 H.264 24 fps with captions, score, SFX and -14 LUFS audio). Use `--quality draft` for fast timing reviews and `high` for the final upload. `4` shots for `15s`, `8` for `30s`; for 60–120 s stories use the director (Mode 0), which typically produces 25–45 shots at a 2–3 s average shot length.

## 1–2 Minute Episodes: Script → Director → Render / 长短剧：剧本 → 导演 → 渲染

Long shorts fail when every beat is one static slot. Write the story as beats and let the director pick coverage, camera, blocking, rhythm and sound, then render or send the shots to an external engine:

```bash
# 1. Script (templates/screenplay_template.txt) or story JSON (templates/story_template.json) -> episode spec + shot list
#    (the shot list ends with the story arc notes; story_arc.svg is written next to it)
node scripts/director.mjs --script ./my-episode/script.txt --target 90 --out ./my-episode/episode.json --notes ./my-episode/shotlist.md
# 2. Gate 1-13 audit (gate 11 = hook, establishing shots, jump cuts, shot variety, reading time, smooth motion;
#    gate 12 = advisory publish readiness: opening, pacing, places, shot mix, ending;
#    gate 13 = advisory story arc: opening question, turns, the hero's fortune, attention gaps, strongest moment)
node scripts/drift_check.mjs --pack ./my-episode/episode.json --out ./my-episode/drift_report.md
# 3a. Local render: draft for timing, then standard/high for delivery (parallel workers, resumable)
node scripts/render_preview.mjs --spec ./my-episode/episode.json --out-dir ./my-episode/draft --quality draft
node scripts/render_preview.mjs --spec ./my-episode/episode.json --out-dir ./my-episode/assets --quality high
#     picture quality: --quality draft|standard|high|ultra (720p -> 1080p, AA from high)
#     finish: --style cinematic (episode default: depth of field, bloom, film look from the tone) | clear | fuzzy
#     (fuzzy = slight in-game softness, not a defocus; the finish is applied while editing, so --keep-tmp plates are reused)
#     every render also writes publish/ (covers, publish.md with titles, hashtags and a delivery check)
# 3b. Or external I2V: per-shot prompts with engine camera vocabulary + clip plan, then assemble
node scripts/shot_compiler.mjs --spec ./my-episode/episode.json --engine kling --lang zh-en --out ./my-episode/prompts_kling.md
node scripts/assemble_clips.mjs --spec ./my-episode/episode.json --clips ./my-episode/clips --out ./my-episode/final.mp4
```

- Show the user `shotlist.md` (camera, duration, transition and the reason for each shot) before a long render, and fix the story there; edit `episode.json` only for per-shot overrides.
- **Story before shots / 先看故事起伏.** Before writing lines, settle what moves in the first second (open inside the story's own action; the director measures it and adds an *Opening motion* note when the frame is still), what the viewer wants to find out in the first three seconds, when the first thing goes wrong, where the hero's fortune changes side, and which moment is the strongest (it belongs in the second half). The director estimates this from the beats: `shotlist.md` ends with **Story arc and attention** (tension curve, the hero's fortune, turns, stretches with nothing new), `story_arc.svg` sits next to it, and each `NOTE:` line names a place to look at again with the user. The notes are advice, never errors, and they do not change the spec: answer one by changing what happens in the script and directing again, not by adding an on-screen device, and keep a quiet story quiet when the tone calls for it. See [`references/story-design.md`](references/story-design.md).
- Beats: `establish`, dialogue lines (`speaker (emotion->listener): 中文 / English`), `reaction`, `insert`, `realize`, `action`, `gag`, `reveal`, `standoff`, `chase`, `celebrate`, `enter`/`exit`/`move`, `time_skip`, `title`, `button`, `cta`.
- The director warns when a story is too thin or too long for `--target` instead of stretching shots: add reaction/insert beats or a second scene.
- Render time scales with duration × quality (the shot list prints an estimate); render `draft` first. Every profile animates characters and camera on every delivered frame.
- **Every cast member, their own look / 角色造型.** Do not dress a whole cast in presets. Give background or new characters `"theme3d": "auto"` (`CAST: ava=auto:Ava`) for a generated outfit, describe anyone in words with `look` (`look=red hoodie+black ponytail` on the CAST entry, or `LOOK mo: 红色卫衣、牛仔裤、黑色马尾、戴眼镜`), and use `noob~2` for a recoloured twin. `LOOKSEED:` re-rolls the generated looks. Read the shot list's *Cast looks* line back to the user before rendering. See [`references/character-looks.md`](references/character-looks.md).
- **Finish and posting.** Episodes default to `--style cinematic`; pass `--style clear` for the sharp look without a film grade. Never add blur that looks deliberate: characters stay sharp, and grain is opt-in (`look.grain`). After a render, read `publish/publish.md` with the user: fix every "to fix" line (dark or still opening, no readable face by 1.5 s, caption over a face, loudness, black or frozen pictures) before calling the video done, then hand over `cover.jpg` / `cover_3x4.jpg` with the title options, hashtags and comment prompt. Posting text comes from the script (`LOGLINE:`, `COVER:`, `HASHTAGS:`, `PART:`, `PLATFORM:`) or the spec's `publish` block; nothing is invented. See [`references/shareability.md`](references/shareability.md).
- Close shots must show the face: the director shoots singles from the side the character faces. When you write `camera.side` by hand, pick the side the character's body is turned to.
- An ffmpeg without libx264 works: the encoder falls back to libopenh264 or a hardware H.264 encoder (`--encoder <name>` picks one).
- `seat=true` on a placed prop sits the actor on its seat slab, not on the backrest (`seat=0.5` sets a height); `floor=carpet:#2563eb` is a wall-to-wall carpet in that colour.

### Free-form props, sets and looks / 自由道具、场景与造型

Do not force a story into the built-in backdrops, props or outfits. Build what the script needs from primitive parts and place it anywhere (full syntax: `references/cinematography-and-editing.md` §8):

```text
PROP cake "草莓蛋糕 / strawberry cake": cylinder 0.34x0.2 cream | cylinder 0.36x0.04 pink @0,0.21,0 | sphere 0.07 red glossy @0,0.27,0
PROP shades "墨镜 / sunglasses": box 0.34x0.07x0.03 black glossy
SET cafe: base=none sky=#fde68a,#fff7ed floor=wood_planks:#c69260,#b6824f wall=#fef3c7,#fde68a
PLACE counter @0,0,-0.7 id=counter set=cafe        PLACE stool @1.2,0,-0.2 id=stool1 seat=true set=cafe
CAST: mo=commuter:Mo:grin:shirt=#14b8a6:pants=navy:hair=brown, noob=noob:Noob:deadpan:wear=shades@face
PLACE cake counter      [action mo run -> counter]      [give mo cake]      [action noob sit -> stool1]      [drop mo]
```

- Parts: `box sphere ellipsoid cylinder capsule cone torus wedge` (+ aliases), size `WxHxD`, `@x,y,z`, `rot=`, any colour (English/中文 name, `#hex`), material (`wood metal glass neon …`), pattern (`stripes checker dots`), `glow`; a word naming another PROP nests it. Without `@` a part rests on the ground.
- Set pieces with an `id` are blocking landmarks (actors walk to their front), `seat=` makes them sittable, `PLACE x <id>` puts a prop on top of another. `[give]` takes a placed prop into the hand with a framed prop shot; `[drop]` puts it down.
- Actors who enter or move keep shoulder room from each other (sidestep, or step downstage / upstage), so they never clip; floor styles take short names (`grass`, `wood`, `草地`, `木地板`), and the director prints `WARN:` for a mistyped shape / PROP name or a `PLACE` of an undefined PROP.
- Episode JSON equivalents: `assets`, `backdrops`, `dressing`, `shots[].props[]` with `asset`, cast `colors` / `accessories` / `holds`, actor `handPropR` = any asset. Compiled prompts describe the custom set, props and outfits for external engines.

## End-to-End Direct Video Workflow / 本地直出成片标准工作流

### Step 1: Lock Two-Layer Character DNA (`Visual DNA` + `Performance DNA`)

Read `references/avatar-geometry-and-materials.md` and run `scripts/avatar_spec.mjs` with `--out`. Every character locks **two** layers so cross-shot consistency preserves *how they act*, not just what they wear:
- **Visual DNA**: `archetype`, `rig`, `material`, `face`, `BrickColor` palette, and stud locks (`2×2×1` torso, flush `1×2×1` limbs, fingerless block hands).
- **Performance DNA**: `defaultTemperament`, `signatureGaze` (e.g. `side-eye-before-acting`), `signatureGesture`, `conflictReaction`, and `actingMomentEn/Zh` (used to build a unified **Cast Acting Sheet** where each panel shows `Identity + Signature Story Instant` instead of a static occupation label).

```bash
node scripts/avatar_spec.mjs --cast "chibi-plush:Mo:chibi-blocky:sleepy,classic-noob:Noob:r6:deadpan" --lang zh-en --out ./my-episode/character_card.md
```

### Step 2: Author an Acting-Driven Episode Spec JSON (`episode.json`)

Copy or adapt `templates/custom_story_spec.json` to define both **geometry** and **instant-acting semantics** (why the character looks, how the block hand contacts the prop, and what the audience reads in 0.5 seconds without dialogue):

- **`slug`**: output filename prefix (renders `<slug>.mp4` and `<slug>.gif`).
- **`backdrop`** (per episode or per shot): a custom set from `backdrops.<name>` (see "Free-form props, sets and looks") or a built-in `subway_car` | `adoption_plaza` | `convenience_store` | `supermarket_aisle` | `neon_tower` | `bedroom` | `obby_sky` | `plaza` | `cafe` | `runway` | `kitchen` | `watchtower` | `street` | `hotel_corridor` | `lava_bridge` | `classroom` | `sand_court` | `studio`.
- **`cast[]`**: supports nested `visualDNA` + `performanceDNA` (`defaultTemperament`, `signatureGaze`, `signatureGesture`, `conflictReaction`, `actingMomentEn`, `actingMomentZh`) plus built-in `theme3d` (`theo` | `commuter` | `noob` | `guest` | `bacon` | `builderman` | `obby` | `y2k` | `chef` | `police` | `clerk` | `zombie` | `base-gray`).
- **`stageTargets[]` & `props[].id`**: assign stable `id`s (e.g. `"empty_seat"`, `"center_strap"`, `"alarm_clock"`) so `gazeTarget` and `interaction.propId` bind deterministically in 3D space.
- **`shots[]`** (`4` shots for 15s, `8` unique shots for 30s — 1 primary action per shot):
  - **Instant-Acting Fields**:
    - **`beatIntent` / `audienceRead`**: why the character reacts right now and the single unambiguous takeaway readable in half a second without captions.
    - **`actingAnchor`**: brand-free toy-comedy performance template (`punchy-celebration` | `deadpan-misunderstanding` | `guilty-glance` | `overconfident-reveal` | `competitive-hesitation` | `frozen-realization`).
    - **`performance`**: `{ "gazeTarget": "empty_seat", "reactionCause": "heard rival shift closer", "eyebrows": "left-up-right-down" | "right-up-left-down" | "furrowed" | "worried" | "raised" | "flat", "bodyAttitude": "lean-forward-8-degrees" | "recoil-back-10-degrees", "primaryEmotion": "competitive-anxiety" }`.
    - **`interaction`**: `{ "actorId": "mo", "hand": "right" | "left" | "both", "propId": "empty_seat", "intent": "hold" | "present" | "tap" | "slam" | "point" | "drop" | "receive", "contact": "flush-flat" | "hover-near", "visibility": "camera-facing" }`.
  - **`camera`** (film grammar, preferred): `{ "size": "ews|ws|fs|mws|ms|mcu|cu|ecu|insert", "subject": "mo" | ["mo","noob"] | "empty_seat", "angle": "eye|low|worm|high|overhead|dutch", "side": "left|right", "lens": 45, "move": "static|push_in|pull_out|zoom_punch|crash_zoom|dolly_zoom|truck_left|truck_right|pan_left|pan_right|tilt_up|tilt_down|crane_up|crane_down|orbit_left|orbit_right|follow|whip_in|whip_out|handheld", "intensity": 0.6, "handheld": 0.15, "shake": 0.4, "shakeAt": 0.55, "ots": "noob", "pov": "noob" }` — see `references/cinematography-and-editing.md`. Legacy presets (`{ "preset": "push_in" | "close_up" | "hero_low" | … }`) still work.
  - **Edit fields**: `transitionIn` (`cut | smash_cut | dissolve | dip_black | dip_white | whip_left | whip_right | zoom_through | wipe_left`), `dialogue[]` (`{ speaker, zh, en, emotion, bubble, audio }`), `titleCard`, `grade` (`neutral | pop | warm | cool | night | noir | danger | dream | flashback | horror`), `sfx[]` (`{ cue, at }`: `whoosh | impact | thud | pop | boing | chime | ding | clack | siren | buzz | wrong | drop | win | fail | sad_trombone | record_scratch | footstep | heartbeat | sparkle | riser | glitch | laugh`), `music` (`{ energy, cue: hit | stop | drop }`); episode-level `quality`, `fps`, `captions` (`zh | en | zh+en | none`), `hookText`, `look`, `audio` (`mood`, `music` file).
  - **`actors[]`**: `{ "castId": "mo", "pos": [-0.62, 0, 0.14], "yaw": 0.22, "pose": "idle", "expression": "shocked", "brows": "left-up-right-down", "gaze": { "targetId": "empty_seat" }, "handPropR": "kettle" }`.
    - Supported `pose`: `idle` | `walk` | `run` | `sprint` | `jump` | `hop` | `cheer` | `wave` | `swat` | `slam` | `pour` | `recoil` | `sit` | `ride_cart` | `push_cart` | `zombie_walk` | `hang_strap` | `fall_rigid` | `faceplant` | `plank_fall` | `one_leg_freeze` | `head_turn` | `sword_slash`.
    - Gesture `pose` (Roblox-emote style, performed over the shot): `talk` | `point` | `shrug` | `facepalm` | `think` | `hands_on_hips` | `arms_crossed` | `clap` | `nod` | `shake_head` | `laugh` | `cry` | `scared` | `panic` | `angry` | `dance` | `bow` | `fist_pump` | `stomp` | `beckon` | `thumbs_up` | `flex` | `stretch` | `look_around` | `shiver` | `celebrate` | `plead` | `wave_both` | `tiptoe`.
    - Acting controls: `energy` (0–2, default 1) scales the body language, `acting: false` keeps an actor deliberately still, `armLRoll` / `armRRoll` (arm out to the side) and `headRoll` (head tilt) set joints by hand.
    - Motion style / 动作风格 (optional): `"motion": "bounce"` on the episode, or `--motion bounce`, plays the acting pose to pose (hold, a two-to-three-frame travel, a small spring overshoot, hold); falls stop dead and walk cycles keep their swing. The default is the eased `smooth`. Offer bounce for comedy, arguments and fast gags; in a bounce episode `"motion": "smooth"` on an actor keeps that performer eased and `"bounce": 0.5` halves it.
    - Supported `expression` (classic Roblox decals): `smile` (`:)` close-set pill eyes, deep U) | `grin` (Winning Smile) | `smirk` | `chill` | `man_face` | `deadpan` (Stare) | `sleepy` | `shocked` | `tears` (Crybaby) | `angry` / `slam` (Meanie) | `dizzy`. Faces stay flat 2D decals on the head mesh; blinks, gaze, `brows` and talking are decal swaps (a half-open / open mouth per syllable), never morphing lips or 3D features.
    - `handPropL` / `handPropR`: any free-form asset name or inline `{ "parts": [...] }`, or a built-in `mug` | `cola` | `boba` | `flashlight` | `sword` | `pencil` | `kettle` | `ramen_cup` | `mystery_egg` | `soda_pack` | `price_tag`.
  - **`props[]` & `blocks[]`**: free-form `{ "asset": "<name>" | "parts": [...], "pos", "turn", "spin", "bob", "moveTo", "visiblePhase" }` placements, built-in multi-part props (`mystery_egg` | `neon_dragon` | `trade_popup` | `shopping_cart` | `ramen_cup` | `laser_bar` | `glass_pad` | `checkout_gate` | `alarm_clock` | `laptop`) with `id`, `pos`, `moveTo`, `visiblePhase`, `scale`/`scaleTo`, plus rounded `blocks[]` primitives.
  - **`chatEn`**: crisp English `BillboardGui` speech bubble (`1–4` words so the visual gag never depends on subtitle walls; without `dialogue[]` it is spoken by `speaker`, else the first actor), plus `"sfxCue"`: `chime` | `boing` | `clack` | `siren` | `buzz` | `drop` | `win`.

### Step 3: Compile Acting-Prioritized Prompts & Audit All 11 Gates

`shot_compiler.mjs` places **Beat Intent -> Attention/Gaze -> Camera-Facing Hand-Prop Interaction** at the very front of every prompt before geometry/negative tails so external models never bury `pupils tracking ...`. Then `drift_check.mjs` reports **two separate domain verdicts** so geometry and acting quality are never conflated:
- **Geometry Gates (1–8)**: `Hand Lock`, `2D Face`, `Studless/Non-Voxel`, `Single-Action Budget`, `Rigid Physics`, `Trademark Cleanliness`, `Pet/Prop Topology`, `UI/Engine Guard`.
- **Acting & Readability Gates (9–10)**: `Performance & Interaction Completeness` (gaze target, reaction cause, single `audienceRead`, controlled interaction intent) + `Thumbnail & Safe-Zone Readability` (9:16 safe zone, non-occluded sightlines, `<=4`-word bubble, and `64×64` PNG crop contrast via `--assets-dir`).
- **Cinematic Grammar Gate (11)** (episode specs): smooth motion (no legacy `sampleFps` slideshows), hook ≤ 3 s, establishing shot per location, no jump cuts, shot-size variety, camera movement, dialogue reading time, no static takes over 6 s, average shot length.
- **Advisory Gates (12–13)** (episode specs; printed next to the verdict, never part of it): publish readiness (opening, pacing, places, shot mix, ending) and the story arc (opening question, first trouble, attention gaps, turns and the room around them, the hero's fortune, rise and fall, strongest moment, scene endings, tail).

```bash
node scripts/shot_compiler.mjs --spec ./my-episode/episode.json --engine local3d --lang zh-en --out ./my-episode/storyboard.md
node scripts/shot_compiler.mjs --spec ./my-episode/episode.json --engine local3d --json --out ./my-episode/prompts.json
node scripts/drift_check.mjs --pack ./my-episode/prompts.json --engine local3d --out ./my-episode/drift_report.md
```

Prompt compile defaults to `--prompt-profile compact` (algorithmic dedupe/front-loading for weaker models); use `--prompt-profile full` for the verbose legacy form.

### Step 4: Render the Multi-Sheet & 9:16 Video Package Locally (`render_preview.mjs --spec`)

Choose the rendering backend that fits your environment and fidelity target:
- **`--backend sdf` (Default, Zero Dependencies)**: fast pure Node.js 3D renderer with authentic SpecialMesh barrel head (flush on shoulders), crisp 2% micro-bevel `SmoothPlastic` blocks, cylindrical-UV official Roblox faces (`Normal Smile`, `Chill`, `Man Face`, `Check It`, `Winning Smile`), flush 2D Classic Shirt/Pants/Sneakers textures, faceted low-poly hair, and R6/R15 hinges.
- **`--backend blender` (True 3D Polygon Mesh via Blender 4.2+/5.x)**: invokes `scripts/render_blender.py` for real beveled polygon meshes, 512×512 PBR UV Classic clothing & face decals, faceted low-poly UGC/Bacon hair, and crisp Roblox Studio EEVEE shadows. Use `--backend auto` to pick Blender automatically when installed. Blender reads the legacy shot fields (cast, poses, faces, built-in props; free-form sets and props are not drawn), so for director episodes it renders per-shot keyframe stills only (`--backend blender --shots-only`); the animated edit (every frame, `--quality`, `--style`) always comes from the `sdf` renderer, and a full `--backend blender` episode render falls back to it with a warning.
- **Native Roblox Studio Export (`scripts/export_roblox_studio.mjs`)**: compiles any `episode.json` into a runnable `.luau` script that builds native `Part` + `SpecialMesh(Head)` + `BillboardGui` + `Scriptable Camera` scenes directly inside Roblox Studio.

Render the complete deliverable suite—**1. Geometry Sheet** (`turnaround_sheet.en.png`), **2. Cast Acting Sheet** (`cast_acting_sheet.en.png`), **3. 256×256 Avatar Crops** (`avatars/<id>_avatar.png`), **4. Shot Keyframe Sheet** (`storyboard_sheet.en.png` + `shot_01..N.png`), plus the edited `.mp4` (delivery size and fps from the quality profile, transitions, captions as `<slug>.subtitles.ass`, score/SFX, `edit_decision_list.json`) and a preview `.gif`—then run `--assets-dir` thumbnail verification:

```bash
# Default zero-dependency render (or pass --backend blender / --backend auto when Blender is installed)
node scripts/render_preview.mjs --spec ./my-episode/episode.json --out-dir ./my-episode/assets --backend auto --style clear --force
node scripts/drift_check.mjs --pack ./my-episode/episode.json --assets-dir ./my-episode/assets --engine local3d --out ./my-episode/drift_report.md
# Optional: export runnable Luau script for native Roblox Studio playback
node scripts/export_roblox_studio.mjs --spec ./my-episode/episode.json --out ./my-episode/studio_scene.luau
```

`--style clear` (the default for stills and 4-shot packages; director episodes default to `cinematic`) keeps crisp promotional frames; `--style fuzzy` keeps the same characters/props/camera with the slight softness of in-game footage (resampled from ~55% of delivery size, a faint glow, no sharpening; never a heavy blur). `shot_compiler.mjs` defaults to `--prompt-profile compact` (algorithmic dedupe/front-loading for weaker models); pass `--prompt-profile full` for the verbose form.

> **I2V First-Frame Anchor Best Practice (Local 3D vs. External Video Models)**: When feeding first-frame turnarounds or shot keyframes into external I2V engines (Kling, Seedance/Jimeng, Hailuo, Wan, Sora, Runway), prefer `--backend blender` true polygon-mesh turnarounds, native Roblox Studio captures, or high-fidelity T2I Roblox turnarounds (`avatar_spec.mjs`) rather than low-res placeholder frames so external video diffusion models inherit authentic Roblox proportions, crisp micro-bevels, and official face geometry.

## Quality and Honesty Boundaries / 质量与边界说明

- **Self-contained local 3D video generation first.** `scripts/render_preview.mjs --spec <episode.json> --out-dir <dir>` directly renders real playable `.mp4` (H.264 + AAC audio) and `.gif` blocky 3D animations offline with zero external accounts or APIs. Optional prompt compilation (`shot_compiler.mjs`) is also included for users who wish to feed first-frame keyframes into external I2V models.
- **Zero external npm dependencies.** All Node.js scripts use standard library modules only (`fs`, `path`, `zlib`, `child_process`, `os`), paired with Windows PowerShell `System.Drawing` and `ffmpeg` (with libass for captions) for board composition, editing and H.264 MP4 encoding.
- **Local render cost is real.** The renderer is a CPU ray-marcher that animates every delivered frame: an 80 s episode takes roughly 7 min at `draft` on an 8-thread laptop and grows with plate resolution and AA at `standard` / `high` / `ultra` (the shot list prints an estimate). Say so before long renders and offer `draft` first.
- **Trademark clarity & zero brand logos.** "Roblox-style" describes a blocky 3D character aesthetic (`R6`/`R15`/chibi blocky rigs). Never place official Roblox Corporation trademarks, wordmarks, `[R]` badges, or Roblox Tilt tilted-square logos onto generated outfits, caps, icons, UI, or thumbnails; use a clean geometric triangle emblem instead and keep official brand logos in the negative prompt. This project is an independent open-source Agent Skill and is not affiliated with or endorsed by Roblox Corporation.

## Reference Navigation / 参考文档索引

- [`references/avatar-geometry-and-materials.md`](references/avatar-geometry-and-materials.md): Canonical `2×2×1` / `1×2×1` stud proportions, BrickColor palettes, solid blocky hands vs. Lego claws, and Roblox UI/world props.
- [`references/model-prompt-playbook.md`](references/model-prompt-playbook.md): prompt structures, camera syntax, and motion settings for Kling, Seedance/Jimeng, Hailuo, Wan, Sora, and Runway.
- [`references/rescue-and-anti-drift.md`](references/rescue-and-anti-drift.md): diagnostic matrix and prompt patches for the 8 most common Roblox AI video generation failures.
- [`references/short-video-beats-and-audio.md`](references/short-video-beats-and-audio.md): 0 to 3s hook patterns, shot pacing, camera transitions, SFX cues, and caption placement for 9:16 vertical shorts.
- [`references/cinematography-and-editing.md`](references/cinematography-and-editing.md): why long shorts looked frame-by-frame, quality profiles, the camera object, director coverage rules, script format, external-engine clip planning and assembly, gate 11, and free-form props / sets / looks (§8).
- [`references/shareability.md`](references/shareability.md): the first 1.5 seconds, pacing and shot-mix ranges, captions, loudness, the cinematic finish, the publish kit (covers, `publish` block, delivery check) and a posting checklist.
- [`references/story-design.md`](references/story-design.md): the three lines to design before writing (tension, the hero's fortune, what is new), the opening, turns, rise and fall, attention, how to read the story-arc notes and Gate 13, worked cases and the limits of the estimate.
- [`references/viral-archetypes-catalog.md`](references/viral-archetypes-catalog.md): 12 reusable short-video templates with shot-by-shot breakdowns.
- [`references/classic-roblox-catalog.md`](references/classic-roblox-catalog.md): classic Roblox avatars, outfits, gear, and 2D face decals.
- [`references/character-looks.md`](references/character-looks.md): generated and described looks (`auto`, `look`, `~N`, `LOOK` / `LOOKSEED`), the words they understand and how they render.
- [`templates/`](templates/): character card, storyboard and shot prompt templates, `screenplay_template.txt` / `story_template.json` for the director, and `custom_story_spec.json`.
- [`examples/`](https://github.com/yuzhang-zhong/roblox-style-video/tree/main/examples): 12 complete checked-in short-video packages (`monday-alarm-meltdown`, `obby-sky-run`, `duo-bestie-contrast`, `cozy-cafe-tycoon`, `runway-outfit-drop`, `burnt-pizza-slapstick`, `disaster-tower-tornado`, `brookhaven-police-chase`, `doors-flashlight-hallway`, `crossroads-sword-duel`, `classroom-exam-panic`, `red-light-freeze`) with rendered PNG sheets, GIFs, and MP4 videos.
