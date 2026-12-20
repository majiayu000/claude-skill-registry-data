---
name: ppt-3d-showcase-deck-generator
description: >-
  Generates a 22-slide 16:9 widescreen animated PowerPoint showcase deck via
  python-pptx featuring 8 multi-slide live Morph and 3D motion demos
  (<p159:morph option="byObject"/>), Segoe UI LTR typography, custom Bezier
  liquid curves, Z-order drawer masking, dual Neumorphic shadows, counterweight
  gauge needles, translucent glass cylinders, and OOXML <a:scene3d> card flips,
  with automated PowerShell COM export to looping animated GIFs and hero PNGs.
---

# 3D Motion Showcase Deck Generator

Build a **22-slide 16:9 PowerPoint showcase deck** in crisp English LTR (`Segoe UI` / `Segoe UI Semibold`) containing **8 live multi-slide Morph and 3D motion sequences** — ready to open in PowerPoint or export as lightweight looping animated GIFs and hero keyframe PNGs.

## Included Resources

| File | Purpose |
| --- | --- |
| [generate_showcase_deck.py](./scripts/generate_showcase_deck.py) | Standalone `python-pptx` builder creating all 22 slides with 13 schema-valid `<mc:AlternateContent><p159:morph option="byObject"/></mc:AlternateContent>` transitions |
| [visual-results-explained.md](./references/visual-results-explained.md) | Live GIF demos, keyframe flows, exact mechanical build tricks, and OOXML parameters for all 8 motion sequences |

## The 8 Live Motion Demos (22 Slides)

| # | Slides | Demo | Live Motion Technique |
| --- | --- | --- | --- |
| 01 | 1–3 | Liquid-Wave Vertical Sidebar | Custom `<a:custGeom>` Bezier wave bulge + color-wash background morph (`#D8256A` → `#FAD05A` → `#0F766E`) |
| 02 | 4–6 | Accordion Sliding Folder Tabs | 5 full-height colored folder panels gliding horizontally across left/right edges |
| 03 | 7–9 | Interlocking Sliding Drawer Cards | Z-order masked white drawers sliding cleanly out from behind colored right-rail pills |
| 04 | 10–12 | 3D Perspective Orbiting Agenda | 5 circular medallions orbiting clockwise along a perspective ellipse (`rx=4.65"`, `ry=1.02"`) |
| 05 | 13–14 | Neumorphic Soft-UI Motion | Dual opposite outer shadows (`#FFFFFF` + `#90A4AE`) morphing into `<a:innerShdw>` sockets |
| 06 | 15–17 | Hanging Pendulum Cards | Top metallic rail with pins `1..5`, stretching strings, tilted tags, and floor reflections |
| 07 | 18–19 | Segmented Ratio Gauges | Exact `<a:prstGeom prst="blockArc">` wedges + counterweight-pivoted rotating needles |
| 08 | 20–22 | 3D Glass Tubes & Card Flip | Layered translucent cylinders with rising meniscus + OOXML `<a:scene3d>` editorial card flip |

## Quick Usage

### 1. Build the 22-Slide Showcase PPTX
```bash
python skills/ppt-3d-showcase-deck-generator/scripts/generate_showcase_deck.py
# Custom output path:
python skills/ppt-3d-showcase-deck-generator/scripts/generate_showcase_deck.py --output ./my_showcase.pptx
```

### 2. Verify OOXML Integrity & Morph Count
```bash
python -c "
import zipfile, re
from lxml import etree
p = 'templates/PowerPoint_3D_Motion_Showcase.pptx'
with zipfile.ZipFile(p) as z:
    assert z.testzip() is None
    slides = [n for n in z.namelist() if re.match(r'^ppt/slides/slide\d+\.xml$', n)]
    morphs = sum(etree.fromstring(z.read(s)).find('.//{http://schemas.microsoft.com/office/powerpoint/2015/09/main}morph') is not None for s in slides)
    print(f'Slides: {len(slides)} | Morph transitions: {morphs}')
"
```
Expected output: `Slides: 22 | Morph transitions: 13` (on slides `2, 3, 5, 6, 8, 9, 11, 12, 14, 16, 17, 19, 21`).

### 3. Export Hero PNGs via PowerPoint COM (Windows)
```powershell
$ppt = $null; $pres = $null
try {
    $ppt = New-Object -ComObject PowerPoint.Application
    $pres = $ppt.Presentations.Open((Resolve-Path "templates/PowerPoint_3D_Motion_Showcase.pptx").Path, -1, 0, 0)
    $pres.Export("./scratch_pngs", "PNG", 1920, 1080)
} finally {
    if ($pres) { $pres.Close(); [void][Runtime.InteropServices.Marshal]::ReleaseComObject($pres) }
    if ($ppt)  { $ppt.Quit();   [void][Runtime.InteropServices.Marshal]::ReleaseComObject($ppt) }
}
```
> **Locale Tip:** PowerPoint names exported PNGs using the OS display language. Always rename by matching the trailing slide integer `(\d+)$` so output filenames stay ASCII-safe.

### 4. Render Two-Pass Looping GIFs (`ffmpeg`)
Export the deck through PowerPoint COM to a temporary `.mp4`, inspect duration with `ffprobe`, slice each demo window at `800px` width and `12 fps`, and optimize with two-pass `palettegen` / `paletteuse`:
```bash
ffmpeg -ss <start> -t <len> -i temp.mp4 -vf "fps=12,scale=800:-1:flags=lanczos,palettegen=stats_mode=diff" -y pal.png
ffmpeg -ss <start> -t <len> -i temp.mp4 -i pal.png -lavfi "fps=12,scale=800:-1:flags=lanczos[x];[x][1:v]paletteuse=dither=bayer:bayer_scale=3" -loop 0 out.gif
```

## ALWAYS DO / NEVER DO

### ALWAYS DO
- **ALWAYS** prefix matched Morph objects with `!!` (strict `1:1` uniqueness per slide) for smooth physical glides.
- **ALWAYS** normalize OOXML angles (`blockArc`, `scene3d/camera/rot`, `outerShdw/dir`) to `[0 .. 21600000)` (`(deg % 360) * 60000`).
- **ALWAYS** place `<mc:AlternateContent><p159:morph/>` right after `<p:clrMapOvr>` and verify by opening inside real PowerPoint.
- **ALWAYS** run PowerPoint COM inside `try/finally` with `Close()`, `Quit()`, and `ReleaseComObject()`.
- **ALWAYS** inspect exported keyframes visually and check frame-to-frame pixel deltas on generated GIFs.

### NEVER DO
- **NEVER** pass negative values to `shape.adjustments` on `MSO_SHAPE.BLOCK_ARC` — write exact OOXML `<a:gd>` formulas in 60,000ths of a degree.
- **NEVER** commit temporary `.mp4` exports into the repository — keep only lightweight `< 2.5 MB` GIFs and crisp PNGs.
- **NEVER** hardcode personal filesystem paths inside scripts or documentation.

## Universal Language & Script Execution
- **Multilingual showcase customization:** While the bundled reference script outputs crisp English LTR (`Segoe UI`), customize slides, demo titles, sidebar labels, callouts, and export documentation natively in ANY language the user requests (LTR Latin/Cyrillic/Greek/Indic/Thai, RTL Arabic/Hebrew/Persian/Urdu, or CJK Chinese/Japanese/Korean).
- **Script-safe OOXML text formatting:** When localizing `generate_showcase_deck.py` for non-English decks, set exact BCP-47 `lang` tags on `<a:rPr>`, bind `a:cs` complex-script fonts (e.g., `Dubai`/`Noto Sans Arabic`/`Noto Sans Devanagari`) for RTL/Indic and `a:ea` fonts (e.g., `Microsoft YaHei`/`Yu Gothic`/`Malgun Gothic`) for CJK, and widen pill/medallion widths for expanding scripts.
- **True RTL showcase mirroring:** Mirror Liquid-Wave Sidebar Bezier curves onto the **right edge**, flip Accordion Folder Tab expansion direction, reverse Interlocking Drawer slides, counter-rotate the 3D Orbiting Agenda ellipse, orient Ratio Gauge needles right-to-left if requested, and set `rtl="1"` + `algn="r"` on paragraph properties (`<a:pPr>`). Keep `option="byObject"` across all Morph transitions (never `byChar` on cursive scripts).
- **Locale-safe COM exports & numerals:** Always rename PowerPoint COM exported PNGs by matching the trailing slide integer `(\d+)$` (never hardcoding English `"Slide"` prefix) and format demo KPI/percentage callouts in the target locale.

## Mandatory Interactive Discovery Interview (Ask Before Building)
Before running, customizing, or extending the 22-slide generator and its GIF/PNG export pipeline, ask these **6 concise questions** in the user's language (offering recommended defaults):
1. **Deck scope & demo selection:** Generate all **8 demos (22 slides)** as-is, OR customize specific demos (Liquid-Wave Sidebar, Accordion Tabs, Sliding Drawers, Orbiting Agenda, Neumorphic UI, Pendulum Cards, Ratio Gauges, Glass Tubes / 3D Card Flip)? *(Default: all 8 demos / 22 slides)*
2. **Color palette & aesthetic skin:** Keep the vibrant editorial showcase palette (`#D8256A` / `#FAD05A` / `#0F766E` + `#ECEFF1` soft UI) OR re-skin using custom brand HEX tokens (canvas, primary, neutral, accent)? *(Default: built-in calibrated showcase palette)*
3. **Target language, script direction & copy:** English LTR (stock script), localized RTL/CJK/other language with real content, or bilingual labels? Share font preference if overriding `Segoe UI`. *(Default: English LTR, `Segoe UI`)*
4. **3D depth, motion timing & return behavior:** Standard `1.0–1.5 s` `byObject` Morph timing and clockwise orbits, OR custom slide durations, eased camera angles (`<a:scene3d>`), reversed direction, or added return-to-origin slides? *(Default: 13 schema-valid `byObject` Morph transitions)*
5. **Output artifacts & export pipeline:** `.pptx` file only, `.pptx` + `1920×1080` hero PNGs (PowerPoint COM), OR full `.pptx` + PNGs + two-pass `800px` `12 fps` looping GIFs (`ffmpeg`)? *(Default: `.pptx` + automated OOXML integrity verification)*
6. **File-size, path & platform constraints:** Custom `--output` path, target GIF cap (`< 2.5 MB` each), and confirmation of Windows + Desktop PowerPoint + `ffmpeg` availability for COM/GIF export? *(Default: relative repo paths, `< 2.5 MB` GIF cap)*

- **Fast-Track Skip Rule:** If the user says `"use recommended defaults"`, proceed immediately to build the 22-slide `.pptx` and verify OOXML/ZIP integrity.
- **Pre-Build Confirmation Brief:** Summarize selected demos/slide count, palette HEX tokens, language/script direction & font slots, output artifacts (`.pptx`/PNG/GIF), and Morph/OOXML specs in 4–6 concise lines before executing.

## Anti-AI-Slop Craft & Verification Gate
- **Ban lazy AI slide-deck output:** Never replace these engineered Bezier/OOXML/3D mechanics with flat dark-navy slides stuffed with neon-bordered bullet cards, generic placeholder clipart, unverified negative `BLOCK_ARC` adjustments, or bloated >10 MB GIF exports.
- **Post-build verification checks:** (1) ZIP integrity (`z.testzip() is None`), exact `Slides: 22` and `Morph transitions: 13` (on slides `2, 3, 5, 6, 8, 9, 11, 12, 14, 16, 17, 19, 21`); (2) Every OOXML angle normalized to `[0 .. 21600000)` and `<mc:AlternateContent><p159:morph>` placed right after `<p:clrMapOvr>`; (3) Strict `1:1` `!!` names per slide verified; (4) COM wrapped cleanly in `try/finally` with `Close()`, `Quit()`, and `ReleaseComObject()`, and exported PNGs renamed via `(\d+)$`; (5) Visual inspection confirms zero clipping, crisp text in target script, measurable GIF frame deltas, and every GIF `< 2.5 MB`.
- **Multi-skill handoff:** For custom decks combining this generator with Slide Masters, consulting storylines, interactive quizzes, or advanced Python/VBA automation, route through [`../powerpoint-studio-orchestrator/SKILL.md`](../powerpoint-studio-orchestrator/SKILL.md).
