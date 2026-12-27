---
name: open-mograph
description: >-
  Use when interpreting rough video prompts, directing original motion graphics, choosing typography, colors or SFX, or creating and
  reviewing After Effects style edits in Remotion, Three.js or single-file HTML Canvas. Covers VFX compositing, chroma key, lighting, camera tracking, CGI, kinetic type, app UI, product launches,
  Swiss grids, data visualization, Shorts, Reels, lyrics, logos, loops, AMVs, sports packages and isometric explainers.
license: MIT
compatibility: Remotion 4+, Node.js 22+ (@open-mograph/cli & @open-mograph/mcp), optional Three.js & Python 3 + ffmpeg
---

# Open Mograph · Motion design and sound

First read the [designer workflow](references/designer-workflow.md) and [capability matrix](references/capability-matrix.md). Route read-only inspection, targeted AEP edits, presets, new projects and repository maintenance separately. Repository agents must update ROADMAP.md before finishing each development task, marking only verified tasks complete. For the versioned editable data contract see [composition schema](references/composition-schema.md); see [time and coordinates](references/time-coordinate-contract.md) for clock/units/color; use [renderer contract](references/renderer-contract.md) for read-only mapping and diagnostics; validation is not rendering. Use [composition versioning](references/composition-versioning.md) for explicit validated canonical copies; never infer unknown versions. Use [keyframe graph](references/keyframe-graph.md) for JSON scalar/vector curves and sampled speed; use [motion paths](references/motion-path.md) for arc-length travel and tangent orientation; use [keyframe editing](references/keyframe-edit.md) for explicit non-destructive graph edits and retiming; use [transform hierarchy](references/transform-hierarchy.md) for read-only local/world matrices and explicit precomp instances; use [layer management](references/layer-management.md) for atomic composition/stack edits and timeline metadata; use [frame QA](references/frame-qa.md) for aligned regression samples, not a substitute for full visual review. Preserve original files and approved decisions; never claim unsupported features. For new creative work: **Phase 0 brief lock → A references → B storyboard → Gate 1 stills → C author → Gate 2 draft watch → D final + QA.** No gate, no next phase.
For an explicit editable After Effects project or existing AEP edit, use the [headless AEP guide](references/native-aep.md) to directly create, inspect and edit binary projects with Python + py-aep, or the [AE-hosted bridge](references/export-ae.md) for desktop workflows. Author explicit scene aeLayers for creation. For existing projects, run the exact-byte roundtrip gate, inspect --deep, then apply only explicit supported propertyPath edits to a new file. For structural edits, expressions, animated text/gradients, key insertion/deletion and exact binary undo, use the [advanced AEP transaction guide](references/aep-transactions.md). Use the [native FFX and plug-in guide](references/aep-presets.md) for verified effect preset imports, plug-in parameter edits and automatic native/AE-hosted routing; never claim native plug-in execution in the cloud. Distinguish byte identity, decoded edit verification and validation in Adobe After Effects. AE-style requests alone keep the existing render paths.

> **Entrypoints:** CLI `npx open-mograph` (`init`, `validate-storyboard`, `validate-composition`, `migrate-composition`, `inspect-renderer`, `qa-frame-plan`, `compare-qa-frames`, `export-ae`, `import-ae`, `apply-ae`, `key`, `audio`, `design-sfx`, `sfx`, `preflight`, `render --gl=auto --chunks=auto`, `qa`, `benchmark`, `sheet`, `gif`, `dissect`, `build-adapters`) · MCP `npx @open-mograph/mcp` · Engine [`scripts/kit/`](./scripts/kit/index.ts)
> **Manuals:** [Grammar](./references/reference-ae-edit-grammar.md) · [Anti-Slop](./references/anti-ai-slop-art-direction.md) · [Motion Physics](./references/motion-physics-and-curves.md) · [Velocity/Optics](./references/velocity-blur-and-optics.md) · [Three.js](./references/threejs-3d-pipeline.md) · [Pitfalls & QA](./references/remotion-pitfalls-and-qa.md) · [Reference Research](./references/online-reference-research.md) · [Production Team](./references/production-team.md) · [`open-mograph-production-team`](../open-mograph-production-team/SKILL.md)
> **Blueprints:** [01 OS Macro](./references/styles/01-os-bento-ui.md) · [02 Kinetic Type](./references/styles/02-kinetic-type-lyric.md) · [03 3D Product](./references/styles/03-3d-commercial-product.md) · [04 Swiss](./references/styles/04-swiss-brutalist-grid.md) · [05 Data-Viz](./references/styles/05-data-viz-vox-maps.md) · [06 Repo Launch](./references/styles/06-saas-repo-launch.md) · [07 9:16 Shorts](./references/styles/07-vertical-shorts-reels.md) · [08 Collage/Halation](./references/styles/08-editorial-collage-halation.md)
> [09 Lyric UI edits](./references/styles/09-ae-lyric-ui-edit.md) · [10 Logo animation](./references/styles/10-logo-animation.md) · [11 Seamless loops](./references/styles/11-loop-gif-mograph.md) · [12 Anime music video edits](./references/styles/12-anime-amv-edit.md) · [13 Sports broadcast packages](./references/styles/13-sports-broadcast-package.md) · [14 Isometric explainers](./references/styles/14-explainer-isometric.md) · Chat-only: [`open-mograph-web-canvas`](../open-mograph-web-canvas/SKILL.md)

The downloadable skill includes its own CLI. Use `node scripts/open-mograph.mjs` from the extracted skill in place of `npx open-mograph`. Inside generated projects with the portable CLI use `node open-mograph.mjs`. This keeps the project on the same engine as the skill.

**Shot selection.** For VFX, chroma key, CGI or plate integration, read [VFX and CGI in After Effects and Open Mograph](./references/vfx-cgi.md) first. Use it with any blueprint. Identify the host and deliverable, inspect the inputs, and choose the least complex method that preserves the required detail. State which steps were actually rendered and tested. Use the [read-only AE inspector](./scripts/inspect-shot.jsx), [HDR light map generator](./scripts/light-map.mjs), [offline screen key](./scripts/screen-key.html) or [decoded frame helpers](./scripts/kit/vfx.ts) where useful.

Treat the brief, plate and reference as the authority for composition, timing, lighting, palette and finish. Preserve intentional stillness, depth cues, texture and lens behavior. Chroma keying is separate from chromatic aberration. Record passes in scene `fx[]` and sources in `refs[]`. Compare the input, isolated matte or lighting pass and result at the same frame. Review motion for edge chatter, contact and drift without ranking styles.

## Direct the edit before animating

**First, [repair the brief](./references/intent.md) and [choose a creative direction](./references/creative-direction.md).** Before templates, assets, code or renders, turn even a vague request into an actionable prompt. Preserve exact copy, brand, language, exclusions and facts. Propose safe assumptions. Resolve only blocking gaps. Give the user the chosen direction and why it fits.

Read [Direct motion from the brief](./references/motion-direction.md). Preserve requested motion and exclusions. Keep unspecified style open. A blueprint suggests techniques. Use [premium morph](./references/premium-morph.md) when requested or when a shared shape explains the change. A promo, launch or Reel alone does not select it.

1. State what the viewer should understand at each beat. Compare two thumbnail treatments, including a fixed camera. Choose the clearest reading order. Sketch the hardest midpoint and mark what stays still.
2. When choices are open, compare two genuinely different actions or compositions and their sound. Pick one for clarity, specificity and fit. If changing the client name would leave the whole design intact, revise it. Check recent work for repeated framing or motifs. Preserve established brand continuity.
3. Build an original sequence from the brief. Use the included examples for timing and technique. Replace all demo branding, artwork and placeholder copy. Plan interaction, travel, contact and the final read on a single timeline.
4. Render from that timeline and generate sound only for audible work. Review the full edit with and without audio. Fix weak handoffs before adding polish.

## Core Mandates (Read Before Authoring)

1. **Motion budget.** Choose `continuous` for sustained travel or `burst-hold` for action and reads. Use `evalTrack` for through-speed, separate incoming/outgoing velocities for contact, and stops for intentional rests. Declare holds in storyboard `exceptions` (dead air ≤20% runtime, reading hold ≥ max(0.8s, words÷3.5)). Never add drift to raise a score.
2. **Camera.** Keep it still when position is evidence. For tracking, keep one rig and focal length. For optical moves accumulate `dLogZoom` and lock off-center focal targets within 0.01 px via `evalLockedOpticalZoom`.
3. **Type and color serve the subject.** Justify each face by the actual letterforms, scale, role or script. One family or no type is valid. Bundle licensed files, use `useWaitForFonts()`, verify glyphs and fit with `<AutoFitText>`. Derive ink, background and emphasis from evidence or a stated concept. Check local contrast and supply a non-color cue.
4. **Focus and legibility.** Remove debug labels and generic filler. Use contrast, scale or selective focus to isolate the subject. Avoid `backdropFilter` in CSS 3D. Check `verifyViewportVisibility`. Intentional lyric bleed must be declared and the keyword must stay readable.
5. **1-of-1 Heroes, Repetition Legal With New State:** Every act introduces a unique `heroSurface`/`interactionMechanic` (`storyboard.json` + `validate-storyboard`). Repeating one hero across states, an exact loop ×2, or a compressed reprise is legal when each return carries a new state/mechanic — identical re-mounts with swapped text still fail.
6. **Sound follows the action.** Plan material, force, contact and deliberate silence in Phase 0. Spot cues after picture lock. Silence or unrequested effects under speech/vocals → off. With music, keep accents 6–10 dB below the lead, duck effects and cap cut sounds at one per 4–5s. Anchor attack or peak, seed each cue and review with audio and muted. Metrics alone cannot pass a film.
7. **Transitions.** Preserve an object's identity with `evalMorphBox` when its geometry carries the change. Otherwise use motivated staging, a matte, a direct state change or a cut. Avoid unrelated slide decks. Declare effect hits such as hard cuts, glitches or whips within `exceptions.effectHits ≤ 2`.
8. **References first.** Run [reference research](./references/online-reference-research.md) before storyboard/code. Mark invented subjects clearly. Use licensed or original assets. Compose full-bleed or in a declared void with enough context to follow the action. Macro framing and camera drift are optional.
9. **Canvas follows delivery.** Honor explicit dimensions or ratio, then platform or named template. If unspecified, propose 16:9 (1920×1080); use 9:16 for short-form vertical and 1:1 only when requested or called for by the destination.
10. **Specialized grammar.** For app-hopping lyric edits, see [reference-ae-edit-grammar.md](./references/reference-ae-edit-grammar.md) for native containers, masks and word-to-letter escalation. Keep example timings and effects local to their style.

## Studio Workflow

### Phase 0 — Intent and creative direction
Read [brief interpretation](./references/intent.md). Identify what the viewer should see change. Preserve requested copy, assets, exclusions, aesthetic, audio and every deliverable. Separate source footage, props and shot timings from final output settings.
1. Use explicit finals, then platform/template conventions, then stated defaults. Where unspecified, propose 1920×1080 (16:9), 60 fps and MP4. Use 9:16 for Shorts/Reels unless overridden. Propose runtime by purpose from the guide.
2. With Node, run `node scripts/brief.mjs 'request'` from this skill or pass text on stdin. Review against conversation and attachments. Resolve conflicting specs, missing essentials and unsupported formats with the fewest questions. Never silently change requested fps, duration or ratio.
3. Write the improved prompt with the viewer payoff, opening, action and final read. Set the type, palette roles, staging and sound plan using [creative direction](./references/creative-direction.md). Then choose an action-led blueprint from the [reference index](./references/second-brain/README.md), plus one companion if useful. Read the relevant facet and up to three cited examples. A note can suggest a technique. Mark further claims `[unverified-meta]`.
4. State the proposed action, canvas per version, fps, duration/frames, loop, register, `motionBudget`, output formats and assumptions. Copy resolved locks to storyboard v2 only. Keep camera, audio, template and composition aligned. Draft at half scale and full fps.
5. Follow the [production team workflow](./references/production-team.md). Each of the eight roles gives a separate verdict. A single agent takes the roles in sequence. Record verdicts in the storyboard `production` block when the project requires formal gates.
### Phase A — Reference Research (enforced)
Scaffold creates `references/` + `references/SOURCES.md` + `references/tokens.json`; the composition **imports** tokens (hex, radii, type scale) — never retyped from memory. For authorized playable video, use `dissect` for timing, acts and camera. The text index never substitutes for playback or permission. Storyboard scenes cite ref ids (`refs[]`); validation fails on an unknown ref id. Bar: current version + date, light+dark pair, state coverage, negative references. Detail: [online-reference-research.md](./references/online-reference-research.md).
```bash
npx open-mograph init my-video --template blank   # author from the brief, named templates are worked examples
cd my-video
# Only with supplied music
npx open-mograph audio track.mp3 public/audio.mp3 src/beat-sync.json --fps 60
```
### Phase B — Storyboard v2 = the Contract; Pick Blueprint `01`–`14`

Choose by what drives the edit. For example, use 02 when words carry the action, 09 when an interface performs the lyric, and 12 when footage leads. Use 07 for vertical staging alongside the primary style. Pass the two-digit ID to MCP and the full filename stem as storyboard `styleId` (or `hybrid` for a blend).

Compare the opening, a transition midpoint and the landing in a reference strip. Record what stays fixed, what changes and where the eye lands in `SOURCES.md`. Contact sheets establish composition and sequence. Verify timing, easing and audio against playable media before claiming a match. Treat blueprint studies as starting points for original work.

Per-scene optional blocks (backward-compatible, enums over free text; a field not validated/QA-checked doesn't get added): `stagingMode` (fullBleed|void), `semanticMap` (lyric fragment → app/mechanic), `revealLevel` (word|char|letter|keypress|swap), `camera` (subject, zoom range, move), `easing` (named house token), `fx`, `audioCues` (anchor frame + type), `refs[]`, `accentColor`, `exceptions` (effectHits ≤2, deadAirSec ≤20%, staticEnding, holdBudget, croppedPlane). Validator enforces enums + budgets + reading time, not banned-word regex. Word-cue timing (manual JSON first) lands reveals on vocal onsets ±3f; cuts may anticipate onsets 10–80ms.
For new work, carry the refined prompt, visual rationale, typography and sound plan into `direction`. Set `brief.sfx` and `brief.excludeSfx` per version and replace starter cues. Run `npx open-mograph validate-storyboard storyboard.json --require-direction`. Add `--compare-with previous.json` when checking a related board. Inspect compiled effects for excluded sounds.
For an animated headline mark `readableFrames` as absolute frames `[first fully legible, first exiting)`. Older boards use the whole scene. Other optional fields include `stagingMode` (fullBleed|void), `semanticMap` (lyric fragment → app/mechanic), `revealLevel` (word|char|letter|keypress|swap), `camera` (subject, zoom range, move), `easing` (named house token), `fx`, `audioCues` (anchor frame + type), `refs[]`, `accentColor`, `exceptions` (effectHits ≤2, deadAirSec ≤20%, staticEnding, holdBudget, croppedPlane). Validation checks values, budgets and reading time. Word-cue timing (manual JSON first) lands reveals on vocal onsets ±3f; cuts may anticipate onsets 10–80ms.
### Gate 1 — Stills Approval (no render until pass)
Render **4–8 key stills** at final framing — hero (≥⅓ frame height), transition midpoint, settle, loop-seam pair — plus contact sheet; compare against the reference board (layout, hex, icons, copy). Send stills for approval **before** motion code/render. Fail → fix look/storyboard, re-still. Animating an unapproved look is the most expensive mistake.
### Phase C — Author the motion
Separate path from timing. Use [named curves](./references/motion-physics-and-curves.md) or explicit speed handles. At each key decide whether to pass through, stop or make contact. Settle type before its read. A 200–400 ms transition and 40–60 ms stagger are starting points for UI. Match duration to distance and purpose. Never overshoot colour, opacity or reported values. Add blur, grain, glow and tactile sound only where motivated. Inspect critical frames before and after compositing.
```bash
npx open-mograph design-sfx storyboard.json --out src/sfx-cues.json  # audible projects with motion cues only
npx open-mograph sfx src/sfx-cues.json out/sfx.wav --mix-music public/audio.mp3 --out-mixed out/audio-mix.m4a
npx open-mograph preflight src/index.ts MainComp storyboard.json --out-dir out/preflight
```
### Gate 2 — Draft Full-Watch (max 3 rounds)
Half-scale, **full-fps** draft (e.g. 540×540 @60) watched **in full** with timestamped notes (fresh critic where possible); motion strips/onion skins across each transition from the rendered file. Fix as a batch, re-check touched beats only. Round 3 still failing → stop, report, don't render final.
### Phase D — Final Render Once + Truthful QA

For a timing comparison, use [the offline review](./references/motion-direction.md#4-check-for-bias) with `scripts/compare.mjs`. Keep poses and edit points fixed. Allow ties and reveal the key after all choices.

Estimate render cost from preflight timing before committing; render final **once** at locked canvas/fps. Run QA with the board and inspect the intended focal region even when the center is still. The profile honours declared exceptions; checks: sync offset in frames (median, fail >3f), readability (min size, dwell, contrast), overshoot/settle, accent/colour discipline, loudness **−14±1 LUFS / true peak ≤−1 dBTP**, loop-seam diff, reference fidelity, aspect preserved, **no free beat points** (no beat file = no beat score). Automated metrics fail, never pass alone — full watch required. Detail: [remotion-pitfalls-and-qa.md](./references/remotion-pitfalls-and-qa.md).
```bash
npx open-mograph render src/index.ts MainComp out/final.mp4 --gl=auto --chunks=auto # add --audio and --sfx only if used
npx open-mograph benchmark out/final.mp4 --storyboard storyboard.json --strict # add --beat-sync only with measured cues
npx open-mograph sheet out/final.mp4 out/sheet_2fps.png --fps 2
```
*(Python fallback: `python3 scripts/open_mograph_cli.py` for Python-only installs.)*
