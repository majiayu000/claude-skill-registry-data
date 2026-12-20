---
name: ppt-motion-paths-and-looping-animations
description: >-
  Choreographs precision PowerPoint animations: bouncy Motion Paths (Smooth
  Start, Smooth End, Bounce End), Waterfall Delay timing formulas, 270-degree
  animated Donut KPI counters (360 × % formula), masked line-split typography,
  seamless multi-step loops using the Audio Bookmark Hack, and granular chart
  animations (By Series, By Category, Top-3 highlight helper series). Use when
  the user asks for bouncy card entrances, floating loops, waterfall timing,
  spinning donut charts, animated timelines, or progressive chart narration.
---

# Motion Paths, Easing Physics, Looping Hacks & Chart Animations

Replace robotic slide animations with organic physics, synchronized infinite loops, mathematically exact KPI rings, and executive-ready progressive chart narration.

Read [timing-physics-and-chart-animations.md](./references/timing-physics-and-chart-animations.md) for full easing formulas, the silent Audio Bookmark loop build, 3D Perspective Orbiting Circular Agenda ring math, Rolling Wheel + moving dashed road + passing road-signs journey rig, masked text entrances, animated timelines, and helper-series chart recipes.

## Quick Physics & Timing Table

| Pattern | Core Mechanism | Key Settings |
| --- | --- | --- |
| **Rapid Executive Reveal** | Waterfall `With Previous` | `Duration: 0.45 s`, `Delay = i × 0.08 s` |
| **Smooth Cascade Cards** | Waterfall `With Previous` | `Duration: 0.65 s`, `Delay = i × 0.12 s`, `Smooth End: 0.45 s` |
| **Snappy Bouncy Entrance** | `Motion Paths > Lines` (Reversed) | `Duration: 1.00–1.50 s`, `Bounce End: 0.25–0.40 s`, `Appear` on top |
| **Dramatic Bubble Bounce** | `Motion Paths > Lines` (Reversed) | `Duration: 8.00 s`, `Bounce End: 7.33 s` |
| **Floating Neumorphic Loop** | `Motion Paths > Lines (Down)` | `2.00 s`, `Smooth Start/End: 1.00 s`, **`Auto-reverse: ON`**, `Repeat` |
| **270° Donut KPI Ring** | `Emphasis > Spin` | Angle = `360 × %` (`75% = 270°`), `1.00 s`, `Smooth End: 0.75 s` |
| **Multi-Step Seamless Loop** | **Audio Bookmark Hack** | Silent audio = sequence + pause, `Loop until Stopped`, `Trigger > On Bookmark 1` |
| **3D Orbiting Agenda Ring** | Parametric ellipse + Z-split front/back | `x=cx+a·cos(θ)`, `y=cy+b·sin(θ)`, Front `115%` / Back `62%` |
| **Rolling Wheel Journey Rig** | Linear dashed road + synced wheel `Spin` | `v = π·D / T`, `Smooth Start/End = 0` on road & signs |
| **Progressive Chart Story** | `Wipe` / `Appear` + `Effect Options` | `By Series` or `By Category`; Axes `With Previous`, Series `On Click` |

## Official Easing Rule (`Animation Pane > Double-Click Effect > Effect Tab`)

- **`Smooth start`:** Ease-in (`0.10–0.25 s`).
- **`Smooth end`:** Ease-out (`0.25–0.50 s` — cleanest executive stop).
- **`Bounce end`:** Elastic landing (`0.20–0.40 s` for cards/games).
- **Constraint:** `Smooth start + Smooth end` (or `Smooth start + Bounce end`) **must not exceed total `Duration`**, and never combine `Smooth end` with `Bounce end` on the same effect.

## Official Microsoft Reference

- [3D animation effects in PowerPoint](https://support.microsoft.com/office/3d-animation-effects-in-powerpoint-744319d6-5cfa-4ebf-8461-8d070bdaff96)

## ALWAYS DO / NEVER DO

### ALWAYS DO
- **ALWAYS** click **`Animations > Add Animation`** when stacking effects.
- **ALWAYS** check **`Auto-reverse`** on single-object looping motion paths.
- **ALWAYS** use the **Audio Bookmark Hack** whenever looping 2+ sequential animations.
- **ALWAYS** drag **only the red endpoint dot** (wait for two-headed arrow!) when offsetting a reversed Motion Path origin.
- **ALWAYS** place an `Appear (With Previous)` animation at the top of Animation Pane to hide bouncy objects prior to launch.
- **ALWAYS** double-click **Animation Painter** to stamp consistent timing across multiple cards in one pass.

### NEVER DO
- **NEVER** apply `Repeat: Until End of Slide` to multiple sequential animations — they desynchronize immediately.
- **NEVER** drag the entire motion path line when shifting a start point — it shifts the final resting position.
- **NEVER** leave a thin `Shape Outline` on a masking rectangle hiding text or chart bars.
- **NEVER** paste native charts as static pictures if you need `By Series` animation or live datasheet updates.
- **NEVER** animate charts with `Bounce` or `Fly In` — stick strictly to `Appear`, `Fade`, or `Wipe`.

## Universal Language & Script Execution
- **Multilingual motion design:** Interview, write waterfall card headlines, timeline milestones, chart narration cues, and Audio Bookmark notes natively in ANY language (LTR Latin/Cyrillic/Greek/Indic/Thai, RTL Arabic/Hebrew/Persian/Urdu, or CJK Chinese/Japanese/Korean).
- **RTL motion vector & reading order:** Mirror **horizontal Motion Paths, waterfall cascade delays (`i × 0.08–0.12 s`), rolling-wheel road scroll direction, masked line-split entrances, and chart `By Category` wipe directions** so motion moves **right-to-left** matching the viewer's eye! Orbiting 3D agenda ellipses should advance clockwise or counter-clockwise consistently with reading direction.
- **Locale-aware math & typography:** Format donut KPI figures, timeline dates, and axis labels in the target regional locale. Ensure masked line-split text boxes give extra vertical padding for Arabic/Indic diacritics and CJK line heights so masks never clip strokes during reveal. Never use `Morph: Characters` on cursive scripts.
- **Dual UI paths & BiDi clarity:** Pair canonical English Animation Pane terms (`Smooth start`, `Smooth end`, `Bounce end`, `Auto-reverse`, `Trigger > On Bookmark`) with localized Office display labels, and keep math expressions (`360 × %`, `v = π·D / T`) in inline code.

## Mandatory Interactive Discovery Interview (Ask Before Building)
Before scripting waterfall cascades, bouncy Motion Paths, Audio Bookmark loops, 3D ellipses, or chart reveals, ask these **6 concise questions** in the user's language (offering recommended defaults):
1. **Motion objective & aesthetic:** Executive crisp waterfall reveal, bouncy card entrance, continuous floating loop, `360 × %` spinning Donut KPI, multi-step Audio Bookmark loop, 3D orbiting circular agenda, rolling-wheel journey rig, or progressive highlighted chart story? *(Default: calm executive waterfall cascade OR exact-angle KPI ring)*
2. **Color palette & surface style:** Canvas HEX, card/track neutral tones, and 1 focal accent HEX (no rainbow animation trails)? *(Default: crisp light canvas, calm neutral cards, 1 brand accent)*
3. **Target language, script direction & object count:** Language(s), LTR/RTL/CJK motion flow, number of cards/items (`i`), and exact headline/KPI values? *(Default: user's prompt language, 4–5 cards)*
4. **Exact motion physics, direction & easing:** Travel path (`Up`/`Down`/`Left`/`Right`/ellipse `a,b`), `Duration`, waterfall stagger (`0.08 s` rapid vs `0.12 s` smooth), and easing choice (`Smooth End: 0.25–0.50 s` executive vs `Bounce End: 0.25–0.40 s` playful)? *(Default: `0.65 s`, `Delay = i × 0.12 s`, `Smooth End: 0.45 s`)*
5. **Looping, triggers & return behavior:** One-shot `On Click`, auto-start `With Previous`, single-object `Auto-reverse` loop, or multi-step **Audio Bookmark Hack** loop (`Loop until Stopped`)? Include pause/reset trigger if presenting live? *(Default: `With Previous` auto-cascade, no infinite distraction on data slides)*
6. **Chart links & compatibility:** Native editable chart (embedded chart datasheet) vs. custom shapes, target Office Desktop version, and whether print/static fallback keyframes are needed? *(Default: Desktop PowerPoint 365, live editable shapes/charts)*

- **Fast-Track Skip Rule:** If the user says `"use recommended defaults"`, proceed immediately with calibrated executive waterfall/easing defaults.
- **Pre-Build Confirmation Brief:** Present the animation table (Object, Effect, Direction, Duration, Delay, Easing, Trigger, Loop rule) plus palette and script direction in 4–6 concise lines before building.

## Anti-AI-Slop Craft & Verification Gate
- **Ban robotic & distracting AI animation clichés:** Never bounce executive financial bars, never stagger 12 bullets one agonizing click at a time, never dump dark-navy neon-border floating boxes with unsynced `Repeat: Until End of Slide` loops, and never use jarring `Swivel`/`Boomerang`/`Grow & Turn` on serious business copy.
- **Post-build verification checks:** (1) **Easing math constraint:** `Smooth start + Smooth end` (or `Smooth start + Bounce end`) `<= Duration`, and **never** combine `Smooth end` with `Bounce end`; (2) Stacked effects added via **`Add Animation`** with `Appear (With Previous)` hiding bouncy entrants prior to launch; (3) Reversed Motion Path origins adjusted by dragging **only the red endpoint dot**; (4) Multi-step loops strictly use the **Audio Bookmark Hack** (never unsynced `Repeat`); (5) Road/sign rigs use `Smooth Start/End = 0` matching `v = π·D / T`; (6) Played end-to-end in real Slide Show (`Shift+F5`) to verify rhythm, sync, and zero outline leaks on masks.
- **Multi-skill handoff:** Combine with native highlighted charts, Morph transitions, 3D motion graphics, or Slide Master templates via [`../powerpoint-studio-orchestrator/SKILL.md`](../powerpoint-studio-orchestrator/SKILL.md).
