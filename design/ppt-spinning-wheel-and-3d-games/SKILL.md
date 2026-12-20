---
name: ppt-spinning-wheel-and-3d-games
description: >-
  Builds interactive spinning wheels, gamified menus, rotating cards, and 3D
  dice games inside PowerPoint — including zero-wobble DIY Pie-Chart Wheels of
  Fortune, custom-shape wheels, 8-slice spinning navigation menus with ungrouped
  hamburger icons, 3D flipping photo cards with Morph, 6-layer 3D rotating dice,
  and ClassPoint / web classroom spin wheels. Use for workshops, raffles,
  icebreakers, classroom gamification, and creative interactive decks.
---

# PowerPoint Spinning Wheel & 3D Games

Gamify workshops, trainings, classrooms, and interactive portfolios with **zero-wobble spinning wheels**, **8-slice rotating navigation menus**, **3D flipping cards**, and **3D tumbling dice**—built natively in PowerPoint (plus instant add-in/web options).

## When to Use This Skill
- Creating a **DIY Wheel of Fortune / Random Name Picker** with 12+ equal slices that starts and stops unpredictably on click.
- Building an **8-slice spinning wheel navigation menu** with animated hamburger bars and `Morph (1.00 s)`.
- Designing **3D flipping photo cards** (`180°` Morph rotation + size scale) or **rotating interactive cards** for team bios and product specs.
- Adding **interactive 3D rotating dice** (`1–6` stacked 3D models or Morph tumbling roll) for board games and icebreakers.
- Launching an instant **ClassPoint** classroom spin wheel (with Stars, Auto Pick, Emoji Cards) or **AhaSlides / Wheel of Names** fallback for 30+ live phone entries.

## Progressive Disclosure Reference
- [Spinning Wheels, 8-Slice Menus, 3D Cards & Rotating Dice Recipes](./references/wheel-dice-and-cards.md) — Step-by-step builds with official English Ribbon paths, exact timings/angles, wobble-fix instructions, custom shapes method, and ClassPoint/web alternatives.

## Universal Language & Script Execution
Design spinning wheels, gamified menus, flipping cards, and 3D dice natively in **any language and script worldwide**:
- **RTL Scripts (Arabic, Hebrew, Persian, Urdu):** Mirror the 8-slice spinning menu pointer/reading order (so active slices rotate naturally into the RTL reading position), right-align flip-card back descriptions and bios (`rtl="1"`), use complex-script fonts, and avoid **`Morph: Characters`** on cursive RTL card headings (use **`Objects`** or **`Words`**).
- **CJK, Indic, Cyrillic, Greek & Southeast Asian Scripts:** Check radial legibility of every slice label *before* flattening native Pie Charts (`Ctrl + X` → `Paste as Picture`)—use concise labels, clean sans fonts, and slightly smaller radial font sizes to prevent clipping of tall diacritics (Arabic/Devanagari/Thai) or dense CJK characters.
- **BiDi & Cross-Locale Consistency:** Keep internal **`Selection Pane`** trigger IDs in clean ASCII (`Btn_Spin`, `Wheel_Pic`, `Anchor`, `Btn_Roll`, `dice 1..6`) so animations remain intact across localized PowerPoint versions, while localizing all visible labels (`SPIN`/`STOP`, `ROLL`, slice entries, dice challenges, card specs, numerals). Show canonical **English Ribbon paths** alongside the user's localized UI labels.

## Mandatory Interactive Discovery Interview (Ask Before Building)
Before constructing any wheel, rotating menu, flip card, or 3D dice deck, run a concise **single-round discovery interview** (max 6 questions, in the user's language) with recommended defaults:

| # | Question | Recommended Default |
| :--- | :--- | :--- |
| 1 | **Gamification mechanic?** (offline Pie-Chart spin wheel, custom-shape vector wheel, 8-slice spinning Morph menu, 3D flipping photo/bio cards, 6-layer 3D rotating dice, ClassPoint Name Picker, or web AhaSlides/Wheel of Names) | Pie-Chart Wheel of Fortune (flattened as Picture) for offline raffles |
| 2 | **Entries, slices, or card count?** (exact participant names/topics, 8 menu labels, dice challenge prompts, or card front/back fields; equal vs. weighted odds) | 8–12 equal-value slices (`1` in Column B for exact symmetry) |
| 3 | **Motion physics & controls?** (fast anti-gaming `0.50 s` spin + manual click brake, `1.00 s` Morph menu rotation, `2.00 s` 180° flip, backward/forward Q&A Morph) | `0.50 s` continuous `Spin` (`Until Next Click`) + same-trigger `Appear` brake |
| 4 | **Delivery environment & crowd size?** (offline laptop presenter, Windows desktop ClassPoint + Stars, or 30+ live phone participants) | Offline desktop PowerPoint (`Shift + F5`); suggest web wheel for 30+ live entries |
| 5 | **Visual aesthetic, 3D depth & palette?** (editorial light studio cards, bold matte-pastel game wheel, monochrome + 1 accent, brand hex codes, shadow/bevel preference) | Studio light canvas + harmonious 3–4 tone alternating palette + crisp top pointer |
| 6 | **Language, script direction & fonts?** (language(s), LTR/RTL/CJK/BiDi, localized `SPIN`/`ROLL`/`FLIP` labels, numeral format, display/body font stack) | Match user's prompt language with native legible fonts sized inside each slice |

- **Fast-Track Rule:** If the user says **`"use recommended defaults"`** (or supplies exact slices/mechanic upfront), proceed directly after echoing your chosen defaults in 3 lines.
- **Pre-Build Confirmation Brief:** Confirm the exact mechanic, slice/card count, timing & brake stack, palette, delivery environment, and language/script formatting before assembling the slide.

## Quick Gamification Selector
| Deliverable | Best Technique | Critical Setting | Expected Visual Result |
| :--- | :--- | :--- | :--- |
| Fair raffle / name picker (offline) | Pie-Chart Spin Wheel | Cut & **Paste as Picture** + `Spin 0.50 s` + `Appear` brake | Centered rapid spin; second click brakes cleanly under pointer |
| Custom-branded wheel art | Custom Shapes Wheel | `4.5"` circle + `0.01"` dividers + `Ctrl + G` | Bespoke vector wheel with exact brand palette |
| 30+ live phone entries | AhaSlides / Wheel of Names | Live audience input / quiz import | Crowd adds own names live from phones in seconds |
| Zero-setup classroom picker | ClassPoint Add-in | `Name Picker` toolbar icon (desktop PPT only) | Instant wheel / Emoji Cards / Auto Pick + Stars over any slide |
| Creative 5–8 topic menu | 8-Slice Spinning Menu | `80%` transparent inactive slices + `Morph 1.00 s` | Wheel rotates active slice to pointer as hamburger morphs |
| Team bio / spec card reveal | 3D Flipping Photo Card | `180°` 3D rotation + size scale + `Morph 2.00 s` | Card pops forward & flips 180° to reveal details on back |
| Board game / icebreaker roll | 3D Rotating Dice | 6 stacked `dice 1..6` + `0.50 s` `ROLL` trigger | Snappy tumbling cycle landing cleanly on faces 1–6 |

## Core Build Workflow
1. **Center & Flatten Before Spinning:** Always convert live native Pie Charts to a static **Picture** (`Ctrl + X` → `Paste as Picture`) so text label widths never shift the rotation center.
2. **Rename Trigger Elements First:** Open `Selection Pane` (`Alt + F10`) and name `Btn_Spin`, `Anchor`, `Wheel_Pic`, `Btn_Roll`, `dice 1..6` before adding animations.
3. **Wire Dual Start/Brake Stacks Safely:** Apply `Emphasis > Spin` (`0.50 s`, `Repeat: Until Next Click`), then click **`Animations > Add Animation`** (never the main gallery!) to add **`Entrance > Appear`** as the brake under the **exact same Trigger**.
4. **Lock Slide Advance:** Disable `Transitions > Timing > Advance Slide > On Mouse Click` on wheel/dice slides so missed clicks never skip ahead.
5. **Test Rotation & Centering (`Shift + F5`):** Run at least 5 consecutive start/stop clicks to verify zero wobble, unpredictable stops, and clean alignment with the top pointer triangle.

## Craft & Verification Gate
- **Anti-AI-Slop Standard:** Ban raw rainbow default pie charts, off-center wobbling spins, generic dark-navy neon-ring wheels, muddy 3D bevels, unreadable upside-down micro-labels, and jarring mismatched clip art. Maintain cohesive palette harmony, crisp pointer-to-slice contrast, clean studio shadows, and legible radial typography.
- **Post-Build Verification Checklist:**
  1. Confirm live Pie Charts were **Cut & Pasted as Picture** and run **5+ consecutive `Shift + F5` start/stop clicks** checking zero wobble, unpredictable stopping angles, and clean top-pointer alignment.
  2. Verify the brake effect (`Entrance > Appear`) coexists with `Emphasis > Spin` under the **exact same Trigger** (stacked via **`Animations > Add Animation`**).
  3. Confirm **`Advance Slide > On Mouse Click`** is disabled on wheel/dice slides so missed clicks never advance the deck.
  4. For 3D flipping cards, verify **`Transitions > Morph`** is applied to **both** slides so forward and backward Q&A navigation reverses cleanly.
  5. Inspect dice face cycling (`dice 1..6`), shadow overlap, and radial text legibility/script shaping at full-screen projection resolution.
- **Multi-Skill Handoff:** When gamified slides sit inside a broader branded deck with custom Slide Masters, zoom hubs, quiz scoring, or Python-generated slides, coordinate via [powerpoint-studio-orchestrator](../powerpoint-studio-orchestrator/SKILL.md).

## ALWAYS DO / NEVER DO

### ALWAYS DO
- **ALWAYS** enter **identical numeric values** (e.g., `1`, `15`, or `20`) in Column B of PowerPoint's built-in Chart Data Editor so every slice has equal win probability.
- **ALWAYS** **Cut & Paste as Picture** when spinning a Pie Chart—eliminates bounding-box wobble completely.
- **ALWAYS** set spinning wheel duration to **`0.50 s` (Very Fast)** with **`Repeat: Until Next Click`** so participants cannot time their stop click.
- **ALWAYS** use **`Animations > Add Animation`** when stacking the **`Appear`** brake under `Spin`.
- **ALWAYS** apply **`Transitions > Morph`** to **both** slides for 3D Flipping Photo Cards if presenters will navigate backward and forward during Q&A.
- **ALWAYS** link icons/slices on Slide 1 *before* duplicating across all 8 slides of an 8-slice spinning menu.

### NEVER DO
- **NEVER** apply a `Spin` animation directly to a live native Pie Chart (causes off-center wobble and ignores label bounding fixes).
- **NEVER** set wheel spin duration to `2.0 s`–`3.0 s` (participants can visibly track and game the stop slice).
- **NEVER** forget `Repeat: Until Next Click`—without it, the wheel stops rigidly after a single 360° turn.
- **NEVER** use the main Animations gallery to add `Appear` on top of `Spin`—it overwrites and deletes the `Spin` animation.
- **NEVER** leave ClassPoint running in PowerPoint Online—install the Windows desktop add-in.
