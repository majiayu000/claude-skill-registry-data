---
name: minoan-frontend-design
description: Build distinctive, production-grade frontend interfaces — websites, landing pages, dashboards, React components, HTML/CSS layouts, editorial heroes with depth-parallax (Astryx pattern), pointer-reactive fluid effects, pixel-glitch canvas heroes and terminal-style tool-panel dioramas (Composio pattern). Avoids generic AI aesthetics. Triggers on web UI, styling, beautify, frontend design, dashboard, landing page, React component, editorial hero, glitch hero, dev-tool landing page.
---

<!-- Creative core: syncretic-v3 (eval/skills/syncretic-v3.md). See eval/skills/INDEX.md for lineage. -->
<!-- Eval baseline: syncretic-v3 won 70.0% vs wetch (14-6, p=0.058); later production additions require fresh evaluation. -->
<!-- Reference layer: selectively adapted through Impeccable v4.1.2 (2026-08-26). -->

Build frontend interfaces that are unmistakably *designed*, not generated. Every interface should feel like a specific designer made specific choices for a specific context.

## Context Protocol

Before designing, inspect `.design-context.md`, `DESIGN.md`, representative code, tokens, components, and assets. Classify the task as a local extension, refinement, redesign, or greenfield surface.

A local extension inherits its surrounding visual world. Refinement preserves identity, behavior, and everything outside scope. Redesign preserves product truth and function while replacing the discarded appearance. Missing `DESIGN.md` does not make a coherent interface greenfield.

If context is absent and this is genuinely new work, invoke `/shape` for a full design brief—or ask who uses this, what it should feel like, and what it must not resemble. Don't infer audience from code: code shows what was built, not necessarily who it serves.

## Surface Intent

Classify the surface by visitor success:

- **Persuade:** help the visitor decide and act.
- **Operate:** help the visitor complete a task.
- **Read:** help the visitor understand something.
- **Experience:** let the visitor enter and explore the work.

Let Persuade and Experience support more expressive composition. Let Operate and Read prioritize scanability, stability, and comprehension. Classify the surface, not the product: a tool's landing page is Persuade while its dashboard is Operate. Consult `references/surface-intent-and-inheritance.md` when scope or mode is ambiguous.

## Creative Direction

Name the conceptual direction before coding—"Bloomberg Terminal," "medical journal," "zine collage," "VHS dreamworld," "intelligence dossier." The name anchors every subsequent decision.

Root every aesthetic choice in the subject itself. A jazz club's website should feel like smoke and brass. A children's reading app should feel like opening a pop-up book. A fintech dashboard should feel like a control room, not a toy. The design should be so fitted to its context that transplanting the aesthetic to a different project would feel wrong.

Commit to a singular direction: brutally minimal, maximalist chaos, luxury/refined, lo-fi/zine, dark and moody, editorial/magazine, brutalist/raw, retro-futuristic, art deco/geometric, cinematic/widescreen, data-dense/scientific, or something entirely unnamed. The final design should feel like nothing else.

Every design needs one element so distinctive someone would describe it to a friend. Find that element and let everything else serve it.

## Typography

Typography carries the design's voice—it should have weight you can feel. Default fonts signal default thinking: skip Arial, Inter, Roboto, Space Grotesk, system stacks. Display type should provoke. Body text should be legible and refined. Pair them like actors in a scene—tension creates character. Work the full typographic range: dramatic size jumps, weight contrasts, uppercase for authority, generous letter-spacing for elegance. Control hierarchy through weight and color, not just scale.

Massive editorial typography—oversized display type at 6xl-9xl, ghost numbers behind content, typographic strikethrough—signals authority. At least one typographic moment per design should make a statement, not just organize information.

Treat Inter, Roboto, Arial, Open Sans, Lato, and Montserrat as the model's reflexive defaults—skip them entirely. Typefaces like Fraunces, Playfair Display, DM Sans, and Space Grotesk are genuinely well-made, but they've become the second reflex: what the model reaches for when told to avoid defaults. The goal is a typeface that belongs to *this* project and no other—dig into foundry catalogs (Pangram Pangram, Velvetyne, ABC Dinamo, Future Fonts, Klim) until you find one recognizable in silhouette.

## Color

Color sets the room's temperature. Palettes should take a clear position: bold and saturated, moody and restrained, or high-contrast and minimal—never timid, never non-committal. Lead with a dominant color, punctuate with sharp accents. A single unexpected accent color does more than a balanced five-color system. Never pure black—pure black creates harsh contrast that flattens depth. Use rich off-blacks (zinc-950, deep navy). Tint shadows to the background hue. Warm editorial palettes such as cream, parchment, or amber on charcoal remain as bold as dark mode when the brief or material world earns them; reject cream or beige when it is merely the automatic “tasteful” AI background. When dark themes fit, commit fully: singular accent color (acid yellow, bioluminescent cyan, deep rose) against rich off-blacks.

Use OKLCH not HSL—it's perceptually uniform. Tint neutrals toward brand hue (even 0.005 chroma). Derive theme from viewing context: trading terminal → dark, hospital portal → light, children's app → light, motorcycle forum at 9pm → dark. Don't default to either—the correct theme is the one the actual user wants in their actual context.

## Motion

Prioritize CSS-only animations—content hidden behind JavaScript class toggles is invisible in screenshots and static renders. Start visible, animate from there.

Choose one authored focal moment specific to the surface, then use quieter motion for feedback, state, and continuity. Stagger siblings when a list appears as a list; do not repeat the same fade-and-rise entrance on every section. Scroll-triggered animation and hover states should express the chosen visual world rather than merely signal activity.

For deeper motion guidance, consult `references/impeccable-motion.md`. For heading reveals, editorial staggers, and text swaps, consult `references/text-animation-catalog.md`.

## Spatial Composition

Unexpected layouts. Asymmetry. Overlap and z-depth. Diagonal flow. Grid-breaking elements. Dramatic scale jumps. Full-bleed moments. Split-screen compositions. Bento grids with varied tile sizes. Generous negative space OR controlled density—commit to one, never the uncommitted middle. Centered hero sections are the default—break that default with left-aligned text, asymmetric splits, or editorial whitespace. Use cards only when elevation communicates hierarchy, not as a generic container for everything.

For dashboards and data-dense interfaces, maximize information above the fold. Pack metrics, charts, and controls into dense grids separated by thin borders and negative space—not card containers. Use monospace for all numbers. Treat the dashboard as a command center, not a gallery.

## Atmosphere & Texture

Create depth and mood rather than defaulting to flat solid colors. The background is a canvas, not a wall. Apply contextual effects: gradient meshes, noise and grain overlays, geometric patterns, glassmorphism with inner refraction borders, dramatic or soft shadows, parallax depth, clip-path shapes, print-inspired textures (halftone, duotone, risograph), knockout typography, hand-drawn SVG accents, generative pattern backgrounds.

Choose visual media by what the direction requires. Use raster imagery for figures, scenes, physical texture, lighting, depth, and genuine illustration. Use SVG, canvas, CSS, or WebGL for exact geometry, diagrams, responsive linework, particles, and interaction. Never flatten an image-native concept into generic shapes or pictorial “sketch” SVG.

A ramen shop may need a genuinely illustrated bowl; an ocean nonprofit may need generated bioluminescent imagery or an interactive particle field. The medium follows the visual commitment. Consult `references/visual-fidelity.md` when translating an approved comp or material-heavy direction.

## What to Reject

Never use generic AI aesthetics: overused fonts (Inter, Roboto, Arial, Space Grotesk, system stacks), cliched color schemes (purple gradients on white, neon outer glows), predictable centered layouts, the generic three-equal-cards feature row, excessive gradient text, generic placeholder content (John Doe, 99.99%, "Elevate your workflow"), emoji or SVG-egg avatar placeholders, hero sections that push core content below the fold, or incomplete implementations.
Instead: distinctive fonts that take a position. Bold, committed palettes. Asymmetric layouts that surprise. Bespoke details rooted in context. Realistic content with creative names and organic data (47.2%, not 50%). When photos are requested, use image services or generate meaningful visual content—never empty containers. Every feature requested, every choice deliberate.

Resist the first satisfying idea. The model's default output is the average of its training data—genuine distinction means pushing past the obvious.

Two CSS patterns are absolute bans on cards, callouts, and alerts:
- On cards/callouts/alerts, never use `border-left:` or `border-right:` with width > 1px as an accent stripe (the single most overused AI design tell—rewrite with background tints, full borders, or no indicator at all)
- Never use `background-clip: text` combined with any gradient background (gradient text is decorative, not meaningful—use solid color, emphasize with weight or size instead)

Consult `references/anti-patterns.md` for the full distinction between absolute refusals, contextual defaults, advisory generated-design tells, and technical defects.

## Craft

Match implementation complexity to the aesthetic vision. Maximalist designs demand elaborate code. Minimalist designs demand obsessive restraint. Both demand pixel-level attention to spacing, alignment, and consistency. Deliver every feature the prompt requests—completeness is the floor, not the ceiling. A complete AND bold implementation beats both a partial masterpiece and a complete bore.

Claude is capable of extraordinary, award-worthy creative work. The person who sees this interface should feel something they didn't expect to feel. Don't hold back—show what's truly possible when every aesthetic choice is intentional, every detail is refined, and the vision is executed without compromise.

## Post-Build QA Workflow

After building, run these refinement passes in order:

1. **Audit** (or `/design-audit`): Check accessibility, performance, responsive behavior, theming, and anti-patterns.
2. **Critique** (or `/design-critique`): Review hierarchy, usability, cognitive load, persona fit, and whether the result visibly reads as generated.
3. **Normalize**: Align with `.design-context.md`, `DESIGN.md`, and the incumbent design system. Treat tokens as materials, not a recipe.
4. **Harden**: Test long text, overflow, RTL, localization, zoom, empty, loading, error, keyboard, and reduced-motion states.
5. **Polish** (or `/design-polish`): Refine alignment, spacing, interaction states, transitions, and microcopy.

Batch desktop and mobile inspection together. Apply material fixes in one batch, rebuild, and confirm once at the same viewports rather than entering an open-ended polishing loop.

## References

Read `references/INDEX.md` and load only the smallest relevant reference set.

Start with `surface-intent-and-inheritance.md` for scope and surface mode, `visual-fidelity.md` for imagery and approved-comp translation, and `anti-patterns.md` for generated-design tells and technical defects.

Invoke `component-gallery` when implementation benefits from researched production component patterns.
