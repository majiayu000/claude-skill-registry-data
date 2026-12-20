---
name: ppt-slide-master-and-brand-themes
description: >-
  Configures PowerPoint Slide Master hierarchies, reusable child layouts with real
  placeholders, 12-slot custom theme color palettes, theme font pairings (including
  multilingual corporate typography), Hyperlink/Followed Hyperlink color locks,
  default shape/text-box styling, Slide Sorter cleanup, and safe template import
  hygiene. Use when creating corporate templates, rebranding multi-slide decks,
  locking recurring logos/footers, or eliminating manual slide-by-slide formatting.
---

# PowerPoint Slide Master & Brand Themes

Build reusable, brand-locked `.pptx` / `.potx` foundations where updating a color, font, logo, or layout **once** cascades automatically across every slide in the deck.

## When to Use This Skill
- Setting up a new corporate, client, or recurring presentation template from scratch.
- Rebranding an existing presentation in minutes using custom **12-slot Theme Colors** and **Theme Fonts**.
- Locking logos, legal disclaimers, slide numbers, and Home buttons across all layouts without bloating file size.
- Designing custom content and picture placeholder layouts for non-designers on your team.
- Importing slides from external templates safely without spawning duplicate Slide Masters.

## Reference Guide
- [Master Layouts, Theme Color Tokens & Typography Reference](./references/master-layouts-and-tokens.md) — Step-by-step parent vs. child master workflow, 12-slot theme color architecture, Hyperlink color lock, corporate font pairings, bold display placeholder math, Slide Sorter cleanup, and `Use Destination Theme` rules.

## Core Execution Workflow
1. **Open Slide Master:** `View > Slide Master` (Shortcut: **`Shift + Normal View icon`** in bottom-right status bar).
2. **Edit the Top Parent Master First:** Select the largest top thumbnail (Theme Slide Master) to apply global fonts, colors, logo, footer, and disclaimers—keeping all **5 core placeholders** intact (`Title`, `Text`, `Date`, `Footer`, `Slide Number`).
3. **Define 12-Slot Theme Colors:** `Slide Master > Colors > Customize Colors` → lock 4 Light/Dark base slots, populate `Accent 1–6` with brand HEX values, and copy `Hyperlink` HEX into `Followed Hyperlink`.
4. **Define Theme Fonts:** `Slide Master > Fonts > Customize Fonts` → bind `+Headings` and `+Body` (e.g., `Segoe UI` / `Poppins` / `Arial` for clean corporate decks, or `Dubai` for multi-script decks).
5. **Build Clean Child Layouts:** Duplicate layouts, add editable **`Insert Placeholder`** boxes (never static shapes!), check `Hide Background Graphics` on cover/divider layouts, rename clearly, and delete unused defaults.
6. **Lock Defaults & Apply:** Set `Set as Default Shape` and `Set as Default Text Box`, click `Close Master View`, and apply layouts via `Home > Layout` + `Home > Reset`.

## Expected Visual Result
Every slide shares pixel-identical margins, logo placement, slide numbers, and cohesive brand colors. Switching a single Theme Color or Font instantly re-skins shapes, charts, tables, and headers across the entire deck with zero manual reformatting.

## ALWAYS DO / NEVER DO

### ALWAYS DO
- **ALWAYS** apply global logos, footers, fonts, and colors on the **top-most parent Slide Master**, not on individual child layouts.
- **ALWAYS** preserve all 5 core placeholders (`Title`, `Text/Content`, `Date`, `Footer`, `Slide Number`) on the parent master to protect inheritance when merging decks.
- **ALWAYS** select colors from the **Theme Colors** top row (never `Recent Colors` / hardcoded RGB) so global theme switching cascades automatically.
- **ALWAYS** set `Hyperlink` and `Followed Hyperlink` to the same HEX code so clicked navigation buttons never turn purple.
- **ALWAYS** paste external slides using **`Use Destination Theme`** to avoid duplicate Slide Masters and bloated files.

### NEVER DO
- **NEVER** draw regular shapes (`Insert > Shapes`) or static pictures on a child layout expecting collaborators to type or drop photos inside them—use **`Insert Placeholder`**.
- **NEVER** paste company logos manually onto every individual slide (bloats file size and breaks alignment).
- **NEVER** override fonts manually slide-by-slide instead of editing **Theme Fonts**.
- **NEVER** leave unused clutter layouts in a shared corporate `.potx` template.

## Universal Language & Script Execution
- **Native multilingual execution:** Conduct discovery, label child layouts, write usage guidelines, and populate sample placeholders in ANY language the user requests (LTR Latin/Cyrillic/Greek/Indic/Thai, RTL Arabic/Hebrew/Persian/Urdu, or CJK Chinese/Japanese/Korean).
- **Script-safe Theme Font slots:** Always bind all three OOXML theme font families (`a:latin` for Latin/Cyrillic/Greek, `a:cs` for RTL/Arabic/Hebrew/Indic complex scripts, and `a:ea` for CJK) with matched optical weights and generous line spacing (`1.15–1.35×` for tall diacritics or dense glyphs). Pair clean system/corporate faces (`Segoe UI`, `Aptos`, `Noto Sans`, `Dubai`, `Microsoft YaHei`, `Yu Gothic`, `Malgun Gothic`).
- **True RTL master mirroring:** When building RTL masters, mirror title/logo/footer/slide-number coordinates horizontally, anchor navigation rails on the right, set default paragraph direction `rtl="1"` and alignment `algn="r"` on every text placeholder, and keep BiDi isolation around embedded Latin KPIs, URLs, or HEX codes.
- **Locale-aware tokens & UI labels:** Adapt date placeholders, numbering formats, and sample currency symbols to the target locale, and list canonical English Slide Master paths (`View > Slide Master`) alongside the user's localized UI labels.
- **Morph compatibility note:** Remind template authors never to apply `Morph: Characters` to cursive or connected-script placeholders; default to `Objects` or `Words`.

## Mandatory Interactive Discovery Interview (Ask Before Building)
Before designing a Slide Master, `.potx` template, or brand re-skin, ask these **6 concise questions** in the user's language (offering recommended defaults):
1. **Brand aesthetic & tone:** Editorial minimal, Swiss corporate, modern SaaS/product, warm academic, or dark executive keynote? *(Default: crisp light editorial corporate with high contrast)*
2. **Color palette & brand HEX codes:** Share exact primary, secondary, neutral canvas, and 1 focal accent HEX (plus Hyperlink HEX to lock), or ask for a tailored 12-slot palette proposal. *(Default: neutral warm light canvas + deep slate text + 1 brand accent)*
3. **Target language(s), script direction & typography:** Single language or bilingual? Specify LTR/RTL/CJK, font pairing preferences, or corporate licensed fonts. *(Default: user's prompt language with safe cross-platform Latin + complex/CJK fallback)*
4. **Required child layouts & Slide Master inventory:** Cover, Section Divider, Title + Content, 2/3-Column Grid, Chart + Insight, KPI Dashboard, Custom Photo Grid, Quote, Closing/Legal? *(Default: 8 core reusable layouts)*
5. **Global locked assets & navigation:** Logo placement, legal disclaimer, date/footer format, slide number style, and persistent Home/menu button? *(Default: clean corner logo + thin source footer + subtle slide number)*
6. **Delivery format & team constraints:** Reusable `.potx` template, rebranded `.pptx` deck, `python-pptx` token spec, aspect ratio (`16:9` vs `4:3`/A4), and B&W print needs? *(Default: `16:9` widescreen `.potx` specification)*

- **Fast-Track Skip Rule:** If the user answers `"use recommended defaults"`, proceed immediately with the defaults above.
- **Pre-Build Confirmation Brief:** Present the 12-slot color map, font slots (`latin`/`cs`/`ea`), script direction, layout list, and locked global elements in a compact summary before generating the master.

## Anti-AI-Slop Craft & Verification Gate
- **Ban generic AI template clichés:** Never default to cliché dark-navy backgrounds with cyan/purple neon-bordered bullet cards, gradient rainbow headers, or cluttered stock watermarks. Use disciplined negative space, intentional typographic scale, and theme-locked surfaces.
- **Post-build verification checks:** (1) All 5 core parent placeholders (`Title`, `Text`, `Date`, `Footer`, `Slide Number`) remain intact; (2) Every color uses Theme Color slots (zero rogue hardcoded RGBs) and `Hyperlink == Followed Hyperlink`; (3) Child layouts use genuine `Insert Placeholder` boxes (not static shapes), with zero duplicate Slide Masters; (4) `Home > Reset` snaps every test slide cleanly onto its layout without clipping across target scripts; (5) Contrast passes WCAG AA (`>= 4.5:1` body text) and `View > Grayscale` stays legible.
- **Multi-skill handoff:** If combining the master with consulting storylines, custom masked placeholders, charts, or automated `.pptx` builds, route through [`../powerpoint-studio-orchestrator/SKILL.md`](../powerpoint-studio-orchestrator/SKILL.md).
