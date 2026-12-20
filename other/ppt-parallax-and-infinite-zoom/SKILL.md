---
name: ppt-parallax-and-infinite-zoom
description: >-
  Guides creation of multi-layer parallax cloud/scroll reveals (using Remove
  Background cutouts), Split-Crop broadcast title reveals (Paste as Picture +
  Crop), Newspaper Zoom, and chained Infinite Zoom Morph transitions in
  Microsoft PowerPoint. Use when the user asks for After Effects-style parallax
  depth, text emerging behind mountains or buildings, split-line title reveals,
  or continuous infinite zoom slides.
---

# Parallax Reveals, Split-Crop Titles & Infinite Zoom

Create broadcast-grade camera depth illusions — where titles glide behind mountain peaks, clouds part across the frame, headlines slice out of a laser line, and slides zoom endlessly into each other — purely inside PowerPoint.

Read [parallax-and-split-crop-recipes.md](./references/parallax-and-split-crop-recipes.md) for exact Z-order layer stacks, Foreground Mountain Cutout + atmospheric mist reveal, Earth-to-Clouds-to-Vintage-Postcard Infinite Zoom chain, scale deltas, auto-advance settings, and troubleshooting.

## Technique Selector

| Desired Visual Result | Technique | Key Timing |
| --- | --- | --- |
| Headline rises from *behind* a mountain/building + drifting clouds | **3-Layer Cutout Parallax + PNG Clouds** | `Morph 1.50 – 5.00 s` |
| Editorial scroll down/up with slow horizon drift | **Scrolling Parallax (`Ctrl + G` content)** | `Morph 1.25 – 2.00 s` |
| Title & subtitle slice cleanly out of a horizontal line | **Split-Crop Title Reveal (`Paste as Picture`)** | `Line Fly In 1.00 s` -> `After 00:00.00` -> `Morph 1.00 s` |
| Continuous deep dive through a map/screen/newspaper | **Infinite Zoom + `Slide Zoom`** | `Morph 1.00 – 1.50 s`, `After: 00:01.00` |
| Deep-space planet punch-through to vintage destination card | **Earth → Clouds → Vintage Postcard Chain** | `4` slides, `After: 00:00.00`, `Morph 1.25–1.50 s` |

## Parallax Golden Rule

> **Differential speed creates depth!** Never move every layer by the exact same distance or scale.
> - **Background (`BG`):** `1.0×` drift (`Scale 100% → 106%`)
> - **Midground / Title (`Mid`):** `1.6×` drift (rises behind cutout)
> - **Foreground Cutout (`FG`):** `2.2×` drift (`Scale 100% → 114%`, `Ctrl + Shift` center-scale)

## Official Microsoft Reference

- [Morph transition: Tips and tricks](https://support.microsoft.com/en-us/office/morph-transition-tips-and-tricks-bc7f48ff-f152-4ee8-9081-d3121788024f)

## ALWAYS DO / NEVER DO

### ALWAYS DO
- **ALWAYS** keep the exact Z-order: `[Full Photo] → [Title Text] → [Cutout Foreground] → [PNG Clouds]`.
- **ALWAYS** hide (never delete) original editable text boxes in **Selection Pane** after **`Paste as Picture`** for Split-Crop titles.
- **ALWAYS** uncheck **`On Mouse Click`** and set **`Transitions > Advance Slide > After`** on auto-playing Split-Crop intro or Infinite Zoom bridge slides.
- **ALWAYS** turn off default reflections on `Slide Zoom` thumbnails (`Zoom > Zoom Effects > Reflection > None`).
- **ALWAYS** drag PNG clouds off-canvas along **4 different diagonal angles** for natural convergence.

### NEVER DO
- **NEVER** try to crop a live editable text box in PowerPoint — crop works strictly on **Pictures**.
- **NEVER** move background, midground, and foreground layers by identical distances — kills the 3D parallax illusion completely.
- **NEVER** place hero text *above* the cutout foreground layer — it won't emerge from behind the subject.
- **NEVER** leave **`On Mouse Click`** checked on an auto-zoom transition slide — stalls the Infinite Zoom chain.
- **NEVER** forget that looping media clips pause during a Morph transition and resume only after completion.

## Universal Language & Script Execution
- **Multilingual parallax & reveals:** Interview, write hero titles/subtitles, and script Split-Crop or Infinite Zoom narratives natively in ANY language worldwide (LTR Latin/Cyrillic/Greek/Indic/Thai, RTL Arabic/Hebrew/Persian/Urdu, or CJK Chinese/Japanese/Korean).
- **Script-safe Split-Crop title handling:** Because `Paste as Picture` freezes glyphs before cropping, **finalize spelling, diacritics, and RTL shaping first** and keep the original editable text box **hidden** (`Selection Pane` Eye icon off) underneath for rapid future localization! Give tall Arabic/Indic diacritics and CJK descenders generous top/bottom crop padding so laser-line reveals never slice off dots or accents.
- **RTL parallax & zoom flow:** Mirror horizontal drifting layers, Split-Crop laser-line entry direction (right-to-left for RTL), newspaper/document zoom reading order, and postcard destination layouts horizontally, with `rtl="1"` and `algn="r"` on subtitles. Never apply `Morph: Characters` to cursive scripts on title reveals.
- **Dual UI paths:** Reference official English Ribbon commands (`Picture Format > Remove Background`, `Transitions > Advance Slide > After`, `Zoom > Zoom Effects > Reflection > None`) alongside localized Office labels.

## Mandatory Interactive Discovery Interview (Ask Before Building)
Before building parallax cutouts, Split-Crop broadcast titles, or chained Infinite Zoom slides, ask these **6 concise questions** in the user's language (offering recommended defaults):
1. **Depth illusion & visual aesthetic:** 3-Layer Cutout Parallax (text rising behind peak/building + clouds), Editorial Scrolling Parallax, Split-Crop broadcast line reveal, Newspaper/Screen Infinite Zoom, or Earth->Clouds->Postcard deep-dive chain? *(Default: 3-Layer Cutout Parallax OR Split-Crop Hero Title)*
2. **Hero assets & focal subject:** Full-bleed photo/scene, foreground cutout subject, cloud/mist PNGs, or vintage card/map images? Confirm aspect ratio (`16:9` widescreen) and high-res availability. *(Default: crisp `16:9` atmospheric landscape + bold focal subject)*
3. **Color palette, scrim & typography:** Title text HEX, atmospheric contrast tint/scrim, laser-line accent HEX, and bold display font pairing? *(Default: crisp high-contrast white/dark title + 1 restrained accent line)*
4. **Target language, script & exact headline:** Exact title/subtitle copy, LTR/RTL/CJK direction, and whether multilingual hidden text backups are needed? *(Default: user's prompt language with hidden editable backup)*
5. **Differential parallax speed, timing & auto-advance:** Layer travel speed (`BG 1.0×` / `Mid 1.6×` / `FG 2.2×`), Morph duration (`1.25–5.00 s` calm drift vs `1.00–1.50 s` zoom punch), click-triggered vs. `After 00:00.00` auto-advance, and whether reverse zoom return is needed? *(Default: `1.0× / 1.6× / 2.2×`, `1.75 s` Morph, `After 00:00.00` on bridge slides)*
6. **Delivery & performance constraints:** Live Desktop PowerPoint keynote, looping lobby kiosk, or exported GIF/PNG keyframes? Note hardware GPU limits on ultra-large PNG clouds. *(Default: Desktop PowerPoint 365 live keynote)*

- **Fast-Track Skip Rule:** If the user says `"use recommended defaults"`, proceed immediately with the calibrated differential speeds and timings above.
- **Pre-Build Confirmation Brief:** Present the exact Z-order layer stack (`[BG] -> [Title] -> [Cutout FG] -> [Clouds]`), scale/drift deltas, timing + `Advance Slide > After` settings, palette/headline copy, and script direction before building.

## Anti-AI-Slop Craft & Verification Gate
- **Ban cheap "After Effects wannabe" clichés:** Never slap dark-navy neon lasers, low-res jagged cutout halos, uniform-speed fake "parallax" (all layers moving identically), blurry stretched stock skies, or stalled Infinite Zoom slides left waiting on accidental mouse clicks.
- **Post-build verification checks:** (1) Exact Z-order verified in `Selection Pane` (`Full Photo` -> `Title Text` -> `Cutout Foreground` -> `PNG Clouds`); (2) Differential scale/speed confirmed (`BG 1.0×`, `Mid 1.6×`, `FG 2.2×`) with center-scaling (`Ctrl+Shift`); (3) Original editable text boxes **hidden, not deleted** after `Paste as Picture` and crop clears all diacritics/ascenders; (4) `On Mouse Click` unchecked + `Advance Slide > After` configured on auto-play bridge slides; (5) Default `Slide Zoom` reflections set to `None` and clouds exit along 4 varied diagonal vectors, tested live (`F5`).
- **Multi-skill handoff:** Pair with Slide Zoom hubs, Morph mastery, or image masking via [`../powerpoint-studio-orchestrator/SKILL.md`](../powerpoint-studio-orchestrator/SKILL.md).
