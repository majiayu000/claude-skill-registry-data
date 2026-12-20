---
name: ppt-data-charts-and-infographics
description: >-
  Builds executive-ready and animated PowerPoint data charts, KPI rings, timelines,
  and multi-step infographics: live linked highlighted charts (neutral gray
  plus accent helper series), granular By Series/Category chart animations,
  270-degree spinning donut counters, measured Morph bar-chart reveals, masked
  Fly-In baseline bars, 3D folded ribbons, 3D staircase pie infographics, and
  SmartArt-to-shape cycles. Use when turning raw metrics or bullet lists into
  clear, persuasive visual charts and step-by-step infographics inside PowerPoint.
---

# PowerPoint Data Charts & Animated Infographics

Replace cluttered bullet lists and overwhelming static graphs with **story-focused native highlighted charts**, **measured Morph bars**, **exact-angle spinning KPI donuts**, and **custom ungrouped infographics**.

## When to Use This Skill
- Building native PowerPoint charts via the built-in Chart Data Editor so quarterly numbers refresh cleanly.
- Isolating top performers with a **gray baseline + accent helper series** animated `By Series`.
- Animating bars cleanly **from zero baseline** using either a **measured 10% Morph grid** or a **masked Fly-In**.
- Building **270° / percentage-exact spinning Donut KPIs** (`360 × %`).
- Converting **SmartArt cycles** or **Pie/Donut charts** into custom **3D staircase** or **rotating wheel infographics**.
- Creating animated horizontal **milestone timelines** and **3D folded ribbon** callouts.

## Reference Guide
- [Charts, 270° Donut Counters, Ratio Gauges, Glass Tubes & Infographic Recipes](./references/charts-donuts-and-infographics.md) — Step-by-step embedded chart datasheet highlighting, 3 chart animation methods, exact `360 × %` donut math, Ratio Counter segmented arc + hidden mirror counterweight needle pivot trick, 3D Glass Tube liquid fill chart, `0.85 cm` 10% Morph bar grid, masked Fly-In bars, 3D folded ribbons, SmartArt cycle ungrouping, 3D staircase pie charts, and timeline timing tables.

## Quick Chart & Infographic Selector
| Need | Best Recipe | Key Math / Setting | Expected Visual Result |
| :--- | :--- | :--- | :--- |
| Live updating top-3 chart | Helper Series + `By Series` | Configure via **PowerPoint's built-in Chart Data Editor** | Gray context appears first; top bars pop next |
| Animated KPI % ring | Exact-Angle Donut Spin | **`Angle = 360 × Percentage`** (e.g., `75% = 270°`) | Smooth ring sweep landing cleanly on target % |
| Speedometer / Ratio gauge | Segmented Arc + Mirror Counterweight Needle | **`Needle Angle = 180° × Ratio`** (`Group` invisible twin!) | Needle sweeps cleanly around fixed center pin |
| Visual capacity comparison | 3D Glass Tube Liquid Fill Chart | Usable tube height ÷ `10` = `10%` snap block | Glowing columns rise inside fixed glass walls |
| Zero-baseline bar race | Measured Morph Grid / Masked Fly-In | `8.5 cm ÷ 10 = 0.85 cm` per `10%` block | Bars rise sharply out of baseline, never screen bottom |
| Reveal complex chart slowly | Native / Mask / Multi-Slide | `Appear` or `Fade` → **`By Series / Category`** | Audience follows your voice, never overwhelmed |
| 4–8 step process / cycle | SmartArt → Shapes → `Subtract` | `Ctrl+Shift+G` ungroup + `Morph 1.0 s` | Custom ring segments spotlight & scale per slide |
| 3D visual process diagram | Staircase Pie Infographic | Paste Special EMF → Ungroup ×2 → `Isometric Top Up` | Layered extruded 3D slices with shadows & icons |
| Horizontal roadmap | Animated Line Timeline | Line `Wipe` `0.50 s`, Circle `Zoom`, Text `Float In` | Milestones cascade sequentially left to right |

## Core Chart Restraint Rules
1. **Axes Before Data:** In live talks, let the X/Y axes and grid structure appear first (`With Previous`) so audiences orient before numbers land (`On Click`).
2. **Gray + 1 Accent:** Keep context neutral gray and restrict bold accent color solely to the top insight series.
3. **Never Flashy on Business Charts:** Stick strictly to **`Appear`**, subtle **`Fade`**, or **`Wipe`** on executive data charts—never `Bounce` or `Swivel`.

## ALWAYS DO / NEVER DO

### ALWAYS DO
- **ALWAYS** keep native charts editable using **PowerPoint's built-in Chart Data Editor** so `By Series` animations and data refreshes keep working.
- **ALWAYS** use the exact spin formula **`360 × %`** (e.g., `0.75 × 360 = 270°`) for animated Donut KPIs.
- **ALWAYS** place a background-matching **baseline masking rectangle** (`No Outline`) when using `Fly In (From Bottom)` on bars.
- **ALWAYS** group each icon with its infographic slice (`Ctrl+G`) *before* rotating or Morphing.
- **ALWAYS** remove chart outlines after ungrouping a `Paste Special` chart into 3D shapes.

### NEVER DO
- **NEVER** flatten native charts into **static pictures** if you need `By Series` / `By Category` animations or editable chart datasheets.
- **NEVER** animate every individual bar one click at a time on a 20-bar chart—animate **`By Series`** or group into context vs. highlight.
- **NEVER** leave a visible `Shape Outline` on a baseline-masking rectangle.
- **NEVER** click a new effect in the main Animations gallery when layering effects—always use **`Add Animation`**.

## Universal Language & Script Execution
- **Multilingual data & labels:** Conduct discovery, author chart titles, callouts, axis labels, legends, and infographic steps natively in ANY language (LTR Latin/Cyrillic/Greek/Indic/Thai, RTL Arabic/Hebrew/Persian/Urdu, or CJK Chinese/Japanese/Korean).
- **RTL chart & timeline mirroring:** For RTL decks, reverse horizontal **timelines, process cycles, and bar progression** to flow **right-to-left** (oldest/Step 1 on the right -> newest/final step on the left), mirror category axes where appropriate (`Values in reverse order` for horizontal layouts), keep `rtl="1"` and `algn="r"` on callouts, and isolate LTR formulas/tickers (`YoY +14.2%`, `Q4`) from Arabic/Hebrew prose so punctuation stays anchored.
- **Locale-aware numbers, currencies & dates:** Apply exact regional thousands/decimal separators (`.` vs `,`), currency placement, percentage spacing, and calendar/fiscal-year labels. Keep consistent numeral systems across chart axes, KPI rings, and the embedded chart datasheet.
- **Script-safe infographic typography:** Allocate extra label width/padding for expanding European languages and taller boxes for Arabic/Indic diacritics or CJK labels; use crisp sans fonts (`Segoe UI`, `Aptos`, `Dubai`, `Noto Sans`, CJK sans) and never use `Morph: Characters` on cursive labels.
- **Dual UI paths:** Reference official English PowerPoint Ribbon commands (`Edit Data`, `Effect Options > By Series`) paired with localized UI terms when relevant.

## Mandatory Interactive Discovery Interview (Ask Before Building)
Before building charts, KPI donuts, gauges, glass tubes, timelines, or infographics, ask these **6 concise questions** in the user's language (offering recommended defaults):
1. **Metric & chart goal:** What exact data story are you proving (comparison, target %, capacity fill, trend over time, or 4–8 step process/cycle)? Share real numbers or confirm placeholder structure. *(Default: neutral-gray context + top-insight highlight chart)*
2. **Visual format & aesthetic:** Native highlighted bar/column chart, `360 × %` spinning Donut KPI, segmented Ratio Gauge with counterweight needle, 3D Glass Tube liquid fill, SmartArt-to-shape cycle, 3D staircase pie, or horizontal timeline? *(Default: clean consulting Gray+1-Accent chart + 1 hero KPI ring)*
3. **Color palette & brand HEX:** Canvas color (light clean vs. dark keynote), neutral baseline gray HEX, and 1 focal accent HEX (plus semantic status colors only if required)? *(Default: clean light canvas, `#CBD5E1`/`#64748B` grays, 1 deep brand accent)*
4. **Target language, locale & script direction:** Language(s), LTR/RTL/CJK reading direction, currency/unit/decimal format, and fiscal period labels? *(Default: user's prompt language and standard regional format)*
5. **Motion, direction & timing specs:** Static print-ready visual OR progressive reveal? Specify animation trigger (`On Click` vs `With Previous`), `By Series`/`By Category`, donut/needle target angle, Morph duration (`0.8–1.2 s`), and whether return/backward playback is needed. *(Default: subtle `Fade`/`Wipe`, axes first, `Smooth End` on KPI rings, zero `Bounce`)*
6. **Data source & output format:** Editable embedded chart datasheet, native editable PowerPoint shapes, `python-pptx` automated build, or print/PDF export? *(Default: native editable PowerPoint charts and shapes)*

- **Fast-Track Skip Rule:** If the user says `"use recommended defaults"`, proceed immediately with clean Gray+1-Accent defaults and label any sample figures clearly as `[SAMPLE]`.
- **Pre-Build Confirmation Brief:** Confirm chart type, exact data math (e.g., `360 × %` donut angle, `180° × ratio` needle angle, `height ÷ 10` block unit), color palette, locale/direction, and animation choreography before building.

## Anti-AI-Slop Craft & Verification Gate
- **Ban flashy AI dashboard clichés:** Never wrap generic KPI percentages in dark-navy neon-cyan glowing rings, rainbow 3D pie explosions, bouncy business bar charts, fake unscaled bars that distort ratios, or cluttered 20-slice infographics.
- **Post-build verification checks:** (1) **Math integrity:** Every bar height, `360 × %` donut spin angle, `180° × ratio` needle angle, and `10%` liquid block matches the underlying numbers exactly; (2) **Baseline & masking hygiene:** Zero visible `Shape Outline` on baseline masks, zero clipped axis labels, grouped icon+slice pairs (`Ctrl+G`); (3) **Editability integrity:** Native charts remain editable inside PowerPoint's built-in Chart Data Editor, not pasted as dead bitmaps; (4) **Restraint check:** Only `Appear`, `Fade`, or `Wipe` on executive charts (`By Series`/`By Category`, axes before data); (5) **Locale & contrast:** Every label passes contrast and matches target numeral/direction rules.
- **Multi-skill handoff:** Pair with consulting Action Titles, Motion Paths, Glassmorphism, or automated `python-pptx` decks through [`../powerpoint-studio-orchestrator/SKILL.md`](../powerpoint-studio-orchestrator/SKILL.md).
