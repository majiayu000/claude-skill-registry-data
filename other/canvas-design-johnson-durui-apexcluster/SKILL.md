---
name: canvas-design
description: Craft high-impact visual posters, infographics, brand boards, SVG illustrations, and art-directed graphic compositions with museum-grade layout and typography. Use for art design, visual posters, banners, logos, and graphic layouts.
license: Apache-2.0
source: anthropics/skills
---

# Canvas & Visual Graphic Design

Adapted for ApexCluster from `anthropics/skills` (`skills/canvas-design`, Apache-2.0).

## Purpose

Create polished visual compositions—posters, architectural infographics, editorial covers, social graphics, brand identity sheets, and crisp vector/HTML canvases—guided by intentional art direction rather than cluttered templates.

## Step 1: Formulate a Visual Philosophy

Before placing any graphic element, write a concise 3-line visual philosophy (internally or in your design brief):

1. **Concept & Mood**: Define the central visual metaphor and emotional tone (for example: Swiss typographic constructivism, botanical archival plate, Bauhaus geometric balance, or contemporary monochrome exhibition poster).
2. **Composition Grid**: Choose an explicit structural grid (golden ratio split, 12-column Swiss grid, radial focal point, or asymmetric editorial margin) and reserve at least 30–40% breathing room as deliberate negative space.
3. **Chromatic Restraint**: Limit the core palette to 2–3 harmonized tones plus neutrals (paper/ink). Use a single accent color sparingly to anchor focal hierarchy.

## Step 2: Visual Execution Craft

- **Typography as Architecture**: Treat headlines, numerals, and labels as primary graphic forms. Pair bold display hierarchy with refined micro-typography (captions, coordinates, issue markers, metadata rules) aligned strictly to grid lines.
- **Vector & Canvas Precision**:
  - For crisp scalable graphics (logos, diagrams, icons, posters), author clean inline **SVG** with explicit `viewBox`, reusable `<defs>` gradients/patterns, and exact coordinate geometry.
  - For printable posters or visual boards, author self-contained **HTML/CSS + SVG** with exact aspect ratios (`A4`, `16:9`, `4:5`, `1:1`) and `@page` print rules.
  - When `image_generate` is explicitly enabled and configured in ApexCluster, craft detailed art-directed prompts specifying composition, lighting, material texture, palette, and negative constraints; never invent unverified image URLs.
- **Minimal Text Discipline**: Keep poster/graphic copy sparse and scannable—visual hierarchy should communicate the theme within 2 seconds.

## Step 3: Visual Audit & Refinement

Inspect the finished composition systematically before delivery:
- [ ] Zero overlapping text, clipped borders, or uneven margins.
- [ ] Strong figure-ground contrast across every text and icon layer.
- [ ] Clear primary → secondary → tertiary visual reading order.
- [ ] Output format matches user intent (SVG, self-contained HTML artboard, PDF-ready layout, or verified generated image artifact).
