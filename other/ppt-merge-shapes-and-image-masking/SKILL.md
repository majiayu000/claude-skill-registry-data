---
name: ppt-merge-shapes-and-image-masking
description: >-
  Masters PowerPoint boolean shape operations (Merge Shapes: Union, Combine,
  Fragment, Intersect, Subtract), Text Masking cutouts, unified multi-shape
  photo fills, custom-shaped Slide Master picture placeholders, Edit Points
  bezier curves, Remove Background foreground splits, Crop to Shape, and
  overlapped hero typography. Use when designing custom vector silhouettes,
  magazine-style cutout cover slides, hexagonal photo grids, or custom image
  masks directly inside PowerPoint without Photoshop or Illustrator.
---

# PowerPoint Merge Shapes & Image Masking

Create Photoshop-grade photo cutouts, magazine-cover text masks, and reusable custom-shaped picture placeholders natively using **`Shape Format > Merge Shapes`** and **`Picture Format`**.

## When to Use This Skill
- Punching transparent letters out of a solid overlay (**Text Masking**) to reveal a background photo or sweeping visual.
- Filling multiple geometric shapes (hexagons, rounded columns, diagonal slices) with **one unified seamless photograph**.
- Building **one-click custom-shaped Picture Placeholders** inside Slide Master (no manual cropping for teammates!).
- Designing **3D folded ribbons**, **half-circles**, **cut-away badges**, or **curved wave overlays** (`Edit Points`).
- Isolating foreground subjects via **`Remove Background`** or creating **overlapped letter-by-letter** title posters.

## Reference Guide
- [Merge Shapes, Text Masking & Custom Placeholders Playbook](./references/merge-shapes-and-masking-recipes.md) — Exact selection-order rules for all 5 boolean operators (`Union`, `Combine`, `Fragment`, `Intersect`, `Subtract`), Text Masking, Unified Photo Fill (`Clipboard` + `Tile` offset), Slide Master Custom Picture Placeholders, Overlapped Letters, and Background Removal recipes with expected visual results.

## Golden Rule: Selection Order Controls the Result
In **`Shape Format > Merge Shapes`** (Desktop PowerPoint, 2+ objects selected with `Shift`/`Ctrl`):
- **`Union`:** Fuses shapes → inherits fill/outline of **1st** selected object.
- **`Combine`:** Fuses shapes & **punches out overlap** → select **rectangle FIRST, text SECOND** for Text Masking!
- **`Fragment`:** Slices every crossing path into independent editable pieces.
- **`Intersect`:** Keeps **only overlap** → select **Picture Placeholder FIRST, custom shape SECOND** to preserve placeholder behavior!
- **`Subtract`:** Cuts 2nd shape out of 1st → select **base shape FIRST, cutter SECOND**!

## Core Recipes Quick Table
| Goal | Click Path | Critical Order | Expected Visual Result |
| :--- | :--- | :--- | :--- |
| Cutout text window | `Merge Shapes > Combine / Subtract` | Shape **1st**, Text **2nd** | Photo shows cleanly inside hollow letters |
| Unified multi-shape photo | `Union` → `Format Shape > Fill > Picture > Clipboard` | Select all shapes | One continuous image spans separate panels |
| Reusable shaped image slot | `Slide Master > Insert Placeholder > Picture` → `Intersect` | Placeholder **1st**, Shape **2nd** | One-click auto-cropped hexagon/grid photo |
| Curved wave divider | `Right-click Shape > Edit Points` | Drag white Bezier handles | Smooth organic wave frame over full-bleed photo |
| Quick single photo crop | `Picture Format > Crop > Crop to Shape` | 1 image selected | Crisp circle/hexagon/arrow photo cutout |
| Subject cutout layer | `Picture Format > Remove Background > Keep Changes` | Mark Keep/Remove zones | Foreground isolated for layered text-behind effects |

## ALWAYS DO / NEVER DO

### ALWAYS DO
- **ALWAYS** spellcheck and finalize text *before* running `Merge Shapes > Combine / Subtract` (merging converts text into permanent vector paths).
- **ALWAYS** double-check **selection order** (`1st object = surviving host properties`).
- **ALWAYS** set `Shape Outline > No Outline` after merging unless creating intentional stroked frames.
- **ALWAYS** refine framing after dropping a photo into a custom shape via `Picture Format > Crop`.

### NEVER DO
- **NEVER** select the text box *before* the overlay rectangle when subtracting/combining a Text Mask (destroys the overlay!).
- **NEVER** select the custom vector shape *before* the `Picture Placeholder` in Slide Master when clicking `Intersect` (loses one-click placeholder behavior!).
- **NEVER** expect `Merge Shapes` in PowerPoint for the Web—boolean merging is a **Desktop PowerPoint** feature.
- **NEVER** leave visible outline borders around `Tile picture as texture` seams when building unified multi-panel masks.

## Universal Language & Script Execution
- **Work in the user's language:** Deliver boolean recipes, cutout plans, and vector naming instructions natively in ANY language (LTR Latin/Cyrillic/Greek/Indic/Thai, RTL Arabic/Hebrew/Persian/Urdu, or CJK Chinese/Japanese/Korean).
- **Script-aware Text Masking rules:** Choose **ultra-bold geometric display fonts** with wide solid counters before running `Merge Shapes > Combine/Subtract`—and respect script mechanics:
  - **RTL cursive scripts (Arabic/Urdu/Persian):** Confirm connected ligatures shape correctly and use generous tracking only if unlinked—never break cursive connections with manual spaces or letter-spacing! Keep a hidden editable backup copy (`Eye icon` off) because merging freezes vector paths.
  - **CJK scripts (Chinese/Japanese/Korean):** Prefer heavy sans/Gothic faces with clean stroke separation so small inner counters don't vanish when punched out over busy photos.
  - **LTR/Cyrillic/Greek/Indic:** Verify diacritics/tone marks stay inside the overlay rectangle frame before subtracting.
- **Directional mirroring:** Mirror diagonal slices, wave sweeps, staircase ribbons, and photo-mask focal zones horizontally for RTL compositions so visual momentum moves naturally right-to-left.
- **Dual UI labeling & Morph note:** Keep canonical English click paths (`Shape Format > Merge Shapes > Intersect`) alongside localized PowerPoint menu labels; note that masked vector text should use `Morph: Objects` (never `Characters`).

## Mandatory Interactive Discovery Interview (Ask Before Building)
Before slicing vectors, punching text cutouts, or modifying Slide Master placeholders, ask these **6 concise questions** in the user's language (offering recommended defaults):
1. **Masking effect & visual aesthetic:** Magazine Text Mask cover, unified multi-shape photo mosaic (hexagons/slices/diagonal grid), custom Slide Master Picture Placeholder, curved wave divider, or `Remove Background` layered cutout? *(Default: editorial unified multi-panel mask or bold cover Text Mask)*
2. **Source assets & photo aspect ratio:** Exact text/title word(s), photo subject/orientation, or logo vector shape? Confirm Desktop PowerPoint availability (since `Merge Shapes` is Desktop-only). *(Default: high-res `16:9` hero photo, bold display headline)*
3. **Color palette & overlay treatment:** Solid overlay HEX color (or gradient scrim), canvas background color, and stroke rule (`No Outline` vs. hairline accent rim)? *(Default: crisp white or brand-dark solid overlay with `No Outline`)*
4. **Target language, script & font weight:** Exact copy to mask, LTR/RTL/CJK script direction, and preferred heavy display typeface? *(Default: user's prompt language with heavy script-native sans font)*
5. **Reusability & downstream animation:** One-off static hero cover, reusable Slide Master one-click Picture Placeholder, or Morph-ready mask moving/expanding across slides? *(Default: clean reusable layout with hidden editable text backup)*
6. **Output format & constraints:** Step-by-step Desktop UI recipe, custom OOXML/SVG geometry guide, or `python-pptx` asset specification, plus print/file-size limits? *(Default: exact selection-order recipe + layer stack)*

- **Fast-Track Skip Rule:** If the user answers `"use recommended defaults"`, proceed immediately with the defaults above.
- **Pre-Build Confirmation Brief:** Confirm the exact boolean operator (`Union`/`Combine`/`Fragment`/`Intersect`/`Subtract`), **selection order (`1st` vs `2nd`)**, color/overlay HEX, script font, and backup layer plan before executing.

## Anti-AI-Slop Craft & Verification Gate
- **Ban tacky AI cutout defaults:** Never use neon-glowing outlines on photo masks, dark-navy generic hexagon matrices with glowing cyan edges, distorted/stretched stock photos, or jagged automatic `Remove Background` hairlines left unrefined.
- **Post-build verification checks:** (1) Selection order verified (`Shape 1st -> Text 2nd` for cutouts; `Placeholder 1st -> Shape 2nd` for Slide Master masks); (2) Spelling, diacritics, and cursive ligatures verified *before* conversion, with editable backup preserved and hidden via `Selection Pane`; (3) Zero stray outlines, hairline tile seams, or stretched photo aspect ratios; (4) Focal subject sits cleanly inside the mask window with high contrast against surrounding typography; (5) Tested at full-screen Slide Show scale.
- **Multi-skill handoff:** For combining masked photos with Glassmorphism, parallax reveals, Slide Master templates, or Morph transitions, route via [`../powerpoint-studio-orchestrator/SKILL.md`](../powerpoint-studio-orchestrator/SKILL.md).
