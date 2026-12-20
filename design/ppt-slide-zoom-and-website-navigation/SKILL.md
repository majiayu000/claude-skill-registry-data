---
name: ppt-slide-zoom-and-website-navigation
description: >-
  Designs non-linear, app-like PowerPoint presentations and executive dashboards
  using Summary, Section, and Slide Zoom (Prezi-style hubs), Infinite Zoom,
  collapsible website-style sidebar menus (Motion Path sliding drawers and Fade
  toggles), persistent Morph icon navigation bars, clickable hyperlinks with
  ScreenTips, invisible Action Button overlays, and Mouse-Over Hover Zoom cards.
  Use when converting linear decks into interactive hubs, kiosks, portfolios, or
  clickable web-style prototypes.
---

# PowerPoint Slide Zoom & Website Navigation

Transform linear slide decks into clickable, web-app-style experiences and Prezi-like zoom hubs using native PowerPoint **Zoom**, **Hyperlinks**, **Action Settings**, **Selection Pane**, **Motion Paths**, and **Morph**—zero coding required.

## When to Use This Skill
- Building non-linear **Summary Zoom**, **Section Zoom**, **Slide Zoom**, or **Guide Map** hubs for executive Q&A and workshops.
- Creating continuous, self-advancing **Infinite Zoom** camera dives.
- Designing persistent **Morph icon navigation bars** where an active indicator glides smoothly across sections.
- Adding **collapsible website-style sidebar menus** (sliding drawer or fade toggle) on top of content slides.
- Wiring **invisible Action Button overlays**, **ScreenTips**, and PDF-safe internal slide links.
- Building **Mouse-Over Hover Zoom** cards for desktop kiosks and product showcases.

## Progressive Disclosure Reference
- [Zoom Dashboards, Collapsible Sidebars & Navigation UX](./references/zoom-and-sidebar-ux.md) — Complete step-by-step builds, exact English Ribbon paths, XML/PDF behavior, timing specs, device warnings, and troubleshooting.

## Universal Language & Script Execution
Operate natively in **any language and script worldwide**—matching the user's conversation language for discovery, labels, ScreenTips, and deliverables without assuming English-only slides:
- **RTL Scripts (Arabic, Hebrew, Persian, Urdu):** Mirror collapsible sidebar drawers to the **right** edge (invert `Motion Paths > Lines` X-offsets), place persistent Morph icon docks and Home/Back corner buttons on the mirrored leading edge, flip directional arrows, and set native paragraph direction (`rtl="1"`, right alignment) with complex-script font pairing. Never use `Morph: Characters` on cursive RTL titles—use **`Objects`** or **`Words`**.
- **CJK, Indic, Cyrillic, Greek & Southeast Asian Scripts:** Select native font stacks with matching metrics (clean sans for CJK with `1.25–1.35×` line height, clear ascender/descender clearance for Devanagari/Thai diacritics, verified Cyrillic/Greek glyphs) and budget `20–35%` extra drawer/button width for European or agglutinative text expansion.
- **Mixed BiDi & Locale Formatting:** Isolate embedded LTR acronyms, URLs, codes, and KPI numerals inside RTL navigation captions; respect local date, currency, and decimal conventions.
- **Cross-Locale Reliability:** Keep internal **`Selection Pane`** trigger IDs in clean ASCII (`Btn_Menu`, `Drawer_Panel`, `Hit_Home`) while localizing visible slide text and ScreenTips. Retain canonical **English Ribbon paths** alongside the user's localized PowerPoint UI labels whenever giving click instructions.

## Mandatory Interactive Discovery Interview (Ask Before Building)
Before designing any Zoom hub, sidebar, or navigation deck, run a concise **single-round discovery interview** (max 6 questions, in the user's language) with recommended defaults clearly labeled:

| # | Question | Recommended Default |
| :--- | :--- | :--- |
| 1 | **Navigation pattern?** (Summary/Section Zoom hub, Slide Zoom map, Infinite Zoom, persistent Morph icon bar, sliding/fade sidebar drawer, or Mouse-Over hover kiosk) | Summary Zoom hub + persistent corner Home/Back button |
| 2 | **Section count, depth & return behavior?** (number of sections, max dive depth, auto `Return to Zoom` vs. linear section walkthrough) | 4–6 top-level sections, `Return to Zoom` enabled on single-slide zooms |
| 3 | **Target device & export format?** (presenter desktop mouse, touchscreen/tablet kiosk, or read-ahead PDF) | Desktop presenter (`Mouse Click` triggers; PDF-safe links if read-ahead) |
| 4 | **Motion feel & drawer mechanics?** (Motion Path slide vs. Fade drawer, Morph duration/easing, hover reset zone) | `0.50 s` Morph icon bar / smooth `0.40 s` sliding drawer on `Shift`-locked line |
| 5 | **Visual aesthetic & brand palette?** (editorial light studio, corporate minimal, bold color-blocked, frosted glass over imagery, hex codes) | Editorial light canvas (`#F7F8FA`) + deep slate text + 1 crisp accent color |
| 6 | **Language, script direction & typography?** (language(s), LTR/RTL/mixed BiDi, sidebar anchor edge, numeral style, font pairing) | Match user's prompt language with native font stack and mirrored RTL layout if applicable |

- **Fast-Track Rule:** If the user says **`"use recommended defaults"`** (or supplies a complete brief upfront), skip directly to execution after stating your chosen defaults in 3 lines.
- **Pre-Build Confirmation Brief:** Summarize the finalized navigation map, device constraints, drawer/Morph motion spec, palette, and language/script direction in a compact confirmation block before building the slides.

## Quick Navigation Pattern Selector
| Goal | Best Pattern | Primary Ribbon Path | Expected Visual Result |
| :--- | :--- | :--- | :--- |
| Executive Q&A / chapter hub | Summary / Section Zoom | `Insert > Zoom > Summary / Section Zoom` | Clicking a tile zooms smoothly into the chapter and returns to the hub |
| Visual map / document callouts | Slide Zoom + Custom Icon | `Insert > Zoom > Slide Zoom` → `Change Image` | Map pins dive into detail slides with zero gray border frames |
| Continuous nested dive | Infinite Zoom | `Transitions > Morph` + `After: 00:00.00` | Seamless self-advancing camera dive without stalling for clicks |
| App-like section dock | Morph Icon Bar | `Ctrl + K` (link **first**) + duplicate + `Morph (0.50 s)` | Active pill glides fluidly to the selected icon while content slides in |
| Website-style drawer | Collapsible Sidebar | `Motion Paths > Lines` or `Fade` + `Trigger > On Click of` | Hamburger button slides or fades a full-height drawer open/closed |
| Grouped `Icon + Text` button | Invisible Action Overlay | `Insert > Shapes > Action Buttons > Custom` | Entire button zone is clickable with zero underlines or color shifts |
| Desktop hover showcase | Mouse-Over Hover Zoom | `Insert > Action > Mouse Over` + BG reset | Hovering inflates/flips a card; moving off-card resets to resting hub |

## Core Build Workflow
1. **Plan Sections & Layers:** Group slides into named Sections (`Home > Section > Add Section`) and rename every toggle/cover shape inside `Selection Pane` (`Alt + F10`) *before* wiring triggers or actions.
2. **Lock Linear Advance:** On interactive hub/menu slides, uncheck `Transitions > Timing > Advance Slide > On Mouse Click` so stray clicks cannot break flow.
3. **Link Before Duplicating:** Assign all `Ctrl + K` hyperlinks, `ScreenTips`, and `Action Settings` on Slide 1 *first*, then duplicate (`Ctrl + Shift + D` for slides / `Ctrl + D` for objects) to avoid multiplying manual edits.
4. **Cover Groups with Invisible Hit Zones:** Place a `100%` transparent solid-fill rectangle (`No Outline`) over grouped `Icon + Text` buttons instead of linking groups directly.
5. **Audit Full Navigation:** Run `Shift + F5` and test every link, hover reset, `Return to Zoom` toggle, and back-to-home corner button (and test exported PDF links if delivering a read-ahead).

## ALWAYS DO / NEVER DO

### ALWAYS DO
- **ALWAYS** remove the default gray frame on Zoom thumbnails (`Zoom > Zoom Border > No Outline`) and turn off default reflections (`Zoom Effects > Reflection > None`).
- **ALWAYS** link navigation icons *before* duplicating slides across sections (`N` links instead of `N × N`).
- **ALWAYS** use a **100% transparent Solid Fill** rectangle (`No Outline`) over grouped `Icon + Text` cards for reliable hit-testing across all PowerPoint builds.
- **ALWAYS** rename hamburger toggles and hover cover rectangles in `Selection Pane` (`Alt + F10`) before attaching `Trigger` or `Action` links.
- **ALWAYS** add a `Mouse Over > Slide 1` reset trigger on the background behind Hover Zoom cards.
- **ALWAYS** hold **`Shift`** when dragging `Motion Paths > Lines` endpoints for collapsible drawers to prevent vertical drift.

### NEVER DO
- **NEVER** attach a hyperlink directly to a **Grouped** `Icon + Text` object (PowerPoint disables hyperlinks on groups) or rely only on exact letter strokes.
- **NEVER** leave `Return to Zoom` checked on a multi-slide section when presenters need to advance linearly through subsequent sub-slides.
- **NEVER** leave `Advance Slide: On Mouse Click` enabled on an auto-advancing **Infinite Zoom** slide or branching hub slide.
- **NEVER** rely on **`Mouse Over`** hover actions for tablets, iPads, phones, or touchscreens—build a `Mouse Click` variant instead.
- **NEVER** forget a persistent **Home / Back** button (placed on the `Slide Master` or top corner) on deep-dive slides where `Return to Zoom` is unchecked.

## Craft & Verification Gate
- **Anti-AI-Slop Standard:** Ban generic dark-navy neon-border hub tiles, cramped button clusters, default gray Zoom frames/reflections, raw underlined link dumps, and microscopic hit targets. Favor cohesive editorial grids, high contrast (`>= 4.5:1`), generous breathing room, and tactile clickable hit zones equivalent to `>= 44 px` height.
- **Post-Build Verification Checklist:**
  1. Run **`Shift + F5`** and traverse *every* Zoom tile, sidebar toggle (open + close), invisible hit-zone rectangle, and Back/Home return button.
  2. Click empty slide background deliberately to confirm **`Advance Slide > On Mouse Click`** is unchecked on hub/menu slides.
  3. Test Hover Zoom reset behavior (desktop only) and confirm zero `Mouse Over` reliance if targeting touch/tablet devices.
  4. Verify exported PDF internal hyperlinks if delivering a read-ahead copy.
  5. Confirm RTL/CJK/BiDi mirroring, arrow orientation, zero truncated labels, and clean `Selection Pane` naming.
- **Multi-Skill Handoff:** When a navigation hub also requires slide-master theming, custom 3D motion graphics, quizzes, or scripted generation, coordinate via the master studio agent at [powerpoint-studio-orchestrator](../powerpoint-studio-orchestrator/SKILL.md).

## Official References
- Microsoft Support — Use Zoom for PowerPoint: https://support.microsoft.com/en-us/office/use-zoom-for-powerpoint-to-bring-your-presentation-to-life-9d6c12ad-f7ea-47cf-a1fb-b1b792978935
- Microsoft Support — Morph transition tips and tricks: https://support.microsoft.com/en-us/office/morph-transition-tips-and-tricks-bc7f48ff-f152-4ee8-9081-d3121788024f
