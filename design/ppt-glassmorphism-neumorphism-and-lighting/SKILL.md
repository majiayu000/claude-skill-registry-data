---
name: ppt-glassmorphism-neumorphism-and-lighting
description: >-
  Creates modern UI surfaces and depth inside PowerPoint without external editors:
  dynamic Glassmorphism frosted-glass cards (Slide background fill + Blur),
  frosty white inner-edge shadows, specular 45-degree corner glows, Morph-able
  frosted lenses, soft-UI Neumorphic floating cards, ambient radial glows, dark
  scrim overlays, and elevated drop-shadow presets. Use when modernizing hero
  slides, KPI overlays, SaaS/product showcases, or dark-mode executive cards.
---

# Glassmorphism, Neumorphism & UI Lighting in PowerPoint

Elevate flat slides into modern translucent, tactile UI surfaces using native **`Artistic Effects > Blur`**, **`Slide background fill`**, **`Inside` shadows**, **specular gradient rims**, and **calibrated drop-shadow depth**.

## When to Use This Skill
- Designing translucent **Glassmorphic KPI cards** over vibrant hero photography where text must stay crisp.
- Building movable/Morph-able **frosted-glass spotlight lenses** drifting across bold typography.
- Crafting soft, tactile **Neumorphic cards** with dual opposing highlights and shadows on neutral canvases.
- Balancing busy photographic backgrounds using **dark scrim gradients**, **ambient outer glows**, and **clean card elevation**.

*(Skip heavy blur/glass aesthetics for dense financial spreadsheets or printouts requiring maximum black-on-white contrast.)*

## Reference Guide
- [Glassmorphism, Frosty Edge, Neumorphism & Shadow Specs](./references/glass-neumorphism-and-shadows.md) — Exact numeric recipes for dynamic `Slide background fill` glass cards, specular `45°` white gradient rims, Morph-able frosted lenses, exact `#ECEFF1` Elevated & Inset dual-shadow Neumorphism, Hanging Pendulum Cards with top-rail + vertical strings + floor reflection, dark scrim overlays, and calibrated shadow presets with expected live motion outcomes.

## Surface Recipe Quick Matrix
| Aesthetic Surface | Core Mechanism | Key Numeric Spec | Expected Visual Result |
| :--- | :--- | :--- | :--- |
| **Dynamic Glass Card** | Blurred BG in `Format Background > Clipboard` + `Slide background fill` | Blur radius **`30–100`** (`40` ideal) | Real-time frosted blur adapts when dragged |
| **Frosty Glass Edge** | `Shadow > Inside Top/Center` + `45°` gradient rim | White `#FFFFFF`, **`0%` transp.**, **`20 pt` blur** | Subtle icy specular rim catching light |
| **Morph Frosted Lens** | Blurred screenshot + circle → `Merge Shapes > Intersect` | `1 pt` white rim (`20%` transp.), `!!lens1` | Gliding glass magnifying circle across slides |
| **Neumorphic Elevated (`#ECEFF1`)** | Canvas-matched `#ECEFF1` + dual opposite `Outer` shadows | Light `225°` `#FFFFFF` + dark `45°` `#B0BEC5` | Tactile convex card extruded cleanly upward |
| **Neumorphic Inset (`#ECEFF1`)** | Canvas-matched `#ECEFF1` + dual opposite `Inside` shadows | Dark `Inside Top Left` `#B0BEC5` + white `Inside Bottom Right` | Recessed concave well / pressed toggle button |
| **Hanging Pendulum Card** | Top rail + vertical strings + mirror pivot + floor reflection | Sway `±4°–8°`, reflection `72–82%` transp. | Gallery card swings from rail with floor sheen |
| **Photo Contrast Scrim** | Black rectangle / 2-stop gradient above photo | `40–60%` transp. (or `40% → 100%` left→right) | Vivid photo with effortless white-text legibility |
| **Elevated Modern Card** | Soft diffused Outer Shadow (never harsh default!) | Blur **`10–22 pt`**, Dist **`5–20 pt`**, Transp. **`50–80%`** | Crisp floating elevation, zero muddy black halos |

## Core Dynamic Glass Workflow (6 Fast Steps)
1. Crop hero photo to `16:9` (`Picture Format > Crop > Aspect Ratio > 16:9`).
2. Duplicate photo (`Ctrl+D`) → apply `Picture Format > Artistic Effects > Blur` (**Radius `40`**; up to `100` for ultra-soft frost).
3. Cut blurred twin (`Ctrl+X`) → right-click canvas → **`Format Background > Fill > Picture or texture fill > Clipboard`**.
4. Center the original sharp photo on top.
5. Draw a Rounded Rectangle (`No Outline`) → set **`Format Shape > Fill > Slide background fill`**.
6. Add white **`Inside`** shadow (`0%` transparency, `20 pt` blur) + optional duplicate `45°` white gradient sheen (`White 1 pt, 50% transparency` outline).

## ALWAYS DO / NEVER DO

### ALWAYS DO
- **ALWAYS** paste the blurred background copy into **`Format Background > Clipboard`** so `Slide background fill` tracks pixels dynamically as cards move.
- **ALWAYS** pair translucent cards with crisp high-contrast typography and generous internal padding.
- **ALWAYS** use soft, high-blur, high-transparency shadows (`50–80%` transparency, `10–22 pt` blur) instead of harsh default Office shadows.
- **ALWAYS** rename Morph-able glass lenses with **`!!`** (`!!lens1`) in `Selection Pane` before duplicating slides.

### NEVER DO
- **NEVER** leave the blurred photo sitting on the slide canvas instead of setting it as the Slide Background (makes `Slide background fill` appear solid white!).
- **NEVER** drag the **black crop handles** when moving a Morph-able frosted lens on Slide 2—drag the inner shape so refraction stays aligned!
- **NEVER** apply heavy frosted blur under tiny low-contrast body text (`<12 pt`) or dense tabular reports.
- **NEVER** mix pure harsh `#000000` drop shadows at `0–20%` transparency onto light UI slides.

## Universal Language & Script Execution
- **Native language delivery:** Interview, explain lighting calibration, and write card labels natively in ANY language worldwide (LTR Latin/Cyrillic/Greek/Indic/Thai, RTL Arabic/Hebrew/Persian/Urdu, or CJK Chinese/Japanese/Korean).
- **RTL lighting & directional alignment:** Flip **left-to-right contrast scrims** (`40% -> 100%`) to **right-to-left** for RTL hero slides so text sits cleanly over the darkened right edge while the photo breathes on the left. Mirror card inner padding, KPI label alignment (`algn="r"`, `rtl="1"`), hanging pendulum rail numbering, and specular rim orientation cleanly while keeping a coherent single light source across the slide.
- **Typography over blur & soft UI:** Translucent frosted glass and low-contrast Neumorphic `#ECEFF1` cards require **stronger stroke weights** and crisp fonts (`>= 12 pt` body, semi-bold weights for thin-stroke CJK, clean Arabic/Indic scripts with generous line spacing `1.2–1.35×` so descenders never clip inside rounded glass rims).
- **Locale-aware labels & UI paths:** Format overlaid KPIs, currency symbols, and percentages in the user's locale, anchor English Ribbon paths (`Picture Format > Artistic Effects > Blur`, `Format Shape > Fill > Slide background fill`) alongside localized Office labels, and use `Morph: Objects` (never `Characters`) on cursive scripts.

## Mandatory Interactive Discovery Interview (Ask Before Building)
Before building frosted glass, Neumorphic surfaces, scrims, or hanging pendulum cards, ask these **6 concise questions** in the user's language (offering recommended defaults):
1. **Surface aesthetic & depth style:** Dynamic frosted Glassmorphism over photography, tactile `#ECEFF1` Neumorphic soft-UI (elevated/inset), Movable Morph frosted lens, Hanging Pendulum gallery card, or crisp elevated dark-scrim cards? *(Default: crisp frosted glass over dark-scrim hero photo OR clean light Neumorphic cards)*
2. **Color palette & canvas HEX:** Exact base canvas HEX (e.g., `#ECEFF1` light cool gray or photo-driven palette), text foreground HEX, and 1 subtle accent HEX for specular rims/highlights? *(Default: cohesive neutral canvas + high-contrast ink + 1 restrained accent)*
3. **Target language, script direction & card density:** Language(s), LTR/RTL/CJK direction, font pairing, and number of KPI/content cards per slide (max 3–4 recommended)? *(Default: user's prompt language, 3 airy cards, `>= 14 pt` text)*
4. **Lighting calibration & legibility target:** Blur radius (`30–100`), scrim opacity (`40–60%`), ambient glow restraint, and shadow softness (`50–80%` transp., `10–22 pt` blur)? *(Default: `Blur 40`, `50%` scrim, `20 pt` white inner rim, soft `65%` transp. shadow)*
5. **Motion & Morph behavior:** Static refined UI, gliding `!!lens` frosted spotlight Morph (`0.7–1.0 s`), Neumorphic elevated-to-inset press transition, or gentle pendulum sway (`±4°–8°`) + return behavior? *(Default: subtle `0.85 s` `byObject` Morph with crisp 1:1 `!!` naming)*
6. **Delivery & print constraints:** Screen-only keynote, PowerPoint Desktop live editability, PDF/print fallback (note heavy blur flattens poorly in print), or `python-pptx`/OOXML lighting spec? *(Default: Desktop PowerPoint 365 `16:9` screen deck)*

- **Fast-Track Skip Rule:** If the user says `"use recommended defaults"`, proceed immediately using calibrated production presets above.
- **Pre-Build Confirmation Brief:** List the chosen surface style, canvas/rim/accent HEX values, blur & shadow parameters, language/script direction, and Morph motion behavior in 4–6 concise lines before building.

## Anti-AI-Slop Craft & Verification Gate
- **Ban cliché dark-neon AI glass:** Never produce dark-navy slides stacked with cheap glowing cyan/magenta neon-bordered boxes, muddy `#000000` drop shadows, over-saturated rainbow blobs behind tiny unreadable text, or fake "glass" that is just a flat semi-transparent gray rectangle.
- **Post-build verification checks:** (1) Confirm blurred twin lives inside `Format Background > Clipboard` (not stacked on canvas) so `Slide background fill` refracts dynamically when moved; (2) Verify WCAG AA text contrast (`>= 4.5:1`) directly against the brightest underlying photo pixel; (3) Verify opposing Neumorphic highlights (`225°` light / `45°` dark) share one consistent global light direction; (4) Confirm zero black-crop-handle mistakes on Morph-able `!!lens` objects; (5) Play transitions live in Slide Show (`Shift+F5`) to confirm smooth refraction and crisp edges.
- **Multi-skill handoff:** Combine seamlessly with Morph sequences, 3D models, charts, or automated `.pptx` builds via [`../powerpoint-studio-orchestrator/SKILL.md`](../powerpoint-studio-orchestrator/SKILL.md).
