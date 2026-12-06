---
name: ppt-master
description: Architect, author, and deliver structured PowerPoint (.pptx) presentation decks with executive narrative flow, visual hierarchy, clean slide density, and speaker notes. Use for PPT, pitch deck, keynote, or business presentation tasks.
license: MIT
source: hugohe3/ppt-master
---

# PPT Master Presentation Workflow

Adapted for ApexCluster from `hugohe3/ppt-master` (MIT) and `anthropics/skills` (`skills/pptx`, Apache-2.0).

## Purpose

Transform raw topics, briefs, or session documents into well-structured, visually balanced native PowerPoint (`.pptx`) decks with crisp messaging, scannable layouts, and ready-to-deliver speaker notes.

## Step 1: Storyboard & Slide Outline First

Before generating slides, establish the presentation blueprint:

1. **Audience & Goal**: Clarify who is reading/listening (executive briefing, technical review, academic talk, product pitch) and the single core takeaway.
2. **Narrative Arc**: Structure slides into a coherent arc—Cover → Context/Problem → Key Insights/Evidence → Solution/Architecture → Comparison/Metrics → Action Plan/Next Steps.
3. **One Message Per Slide**: Every slide title must state a takeaway assertion (for example, "Unified Routing Cuts Median Latency by 42%"), not a vague label ("Results").

## Step 2: Slide Density & Visual Layout Rules

- **Strict Word Budget**: Target 30–60 words per content slide (maximum 3–5 concise bullets of `<= 12` words each). Split dense material across two slides rather than shrinking font sizes.
- **Layout Variety**: Alternate structural patterns across consecutive slides—title + key metric callouts, two-column comparison, process timeline, data table, or diagram + takeaway—so the deck never feels repetitive.
- **Theme Cohesion**: Choose a restrained palette (`background`, `text`, `accent`) with high readability and one consistent font family. When generating via ApexCluster `document_create` (`formats: ["pptx"]`), supply clean 6-digit hex `document.theme` (`background`, `text`, `accent`, `font`) and keep speaker `notes` concise and conversational.
- **Visual Integrity**: Reference only verified session image `fileId`s or structured tables/diagrams; never fabricate image paths or placeholder charts with invented numbers.

## Step 3: Generation & ApexCluster Document Pipeline

- When `document_create` is available, generate the `.pptx` directly with structured slides, clear titles, bounded body blocks, tables, and speaker `notes`.
- When PDF distribution is also requested, convert the generated `.pptx` via `document_convert` and verify page count and text extraction with `document_read`.
- If running inside a code workspace that requests scripted `.pptx` generation (such as `pptxgenjs` or `python-pptx`), pin clean coordinates, generous margins (`>= 0.5 in`), explicit contrast, and verify the output file exists and opens cleanly.

## Step 4: Quality Gate Before Delivery

Check every slide before finalizing:
- [ ] Every slide carries one clear message and no overflowing text walls.
- [ ] Facts, numbers, and citations match source materials (or are explicitly marked as illustrative placeholders when requested).
- [ ] Speaker notes expand on talking points without duplicating bullets verbatim.
- [ ] Final delivered `.pptx` (and optional `.pdf`) is verified with `document_read` or file checks and reported with exact filename and slide count.
