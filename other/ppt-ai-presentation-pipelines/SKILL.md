---
name: ppt-ai-presentation-pipelines
description: >-
  Orchestrates end-to-end AI presentation workflows separating deep research and
  structured storylining from visual rendering. Covers the 3-step Deep Research
  + LLM + Gamma pipeline, Microsoft Copilot (@PowerPoint, Custom Skills, Design
  Ideas, interactive slides), ChatGPT (PowerPoint Add-in, Canva Connector,
  ClassPoint, AIPRM), Claude (Connectors, HTML Slides, .md style guides), Canva
  Magic Design, Kimi Slides (Arabic RTL), PopAI, Napkin AI editable .pptx
  diagrams, Nano Banana 2 2K infographics, and Word-for-the-Web 1-click export.
  Use when choosing AI slide tools, building Arabic or English decks rapidly, or
  turning raw notes and sketches into editable PowerPoint slides.
---

# PowerPoint AI Presentation Pipelines

Combine **grounded research & consulting storylining** with the right **AI visualization engine** so decks look agency-grade while staying accurate, editable, and **Arabic RTL-ready**.

## Golden Rule: Research ≠ Visualization
Never expect strategic depth from a 1-line prompt inside a slide generator:
1. **Deep Research & Facts:** Run **Deep Research** (Gemini / ChatGPT) or upload verified PDFs/CSV datasets.
2. **Structured Storyline:** Prompt **Claude / ChatGPT** using *Outline + Context + Guardrails* (SCQA / Pyramid, 1 Action Title + 2–4 concise bullets per slide).
3. **Visual Rendering:** Send the approved outline to **Gamma**, **Microsoft Copilot**, **Napkin AI** (`.pptx`), **Kimi Slides** (Arabic RTL), **Canva Magic Design**, **PopAI**, or **Nano Banana 2**.

## Progressive Disclosure Reference
- [AI Presentation Workflows & Tool Comparison Matrix](./references/ai-deck-workflows.md) — Step-by-step workflows for Gamma, Claude, ChatGPT, Copilot, Canva Magic Design, Kimi Slides, PopAI, Napkin AI, Nano Banana 2, Julius AI, AnyGen, Word-to-PPT, and Arabic RTL recovery fixes.

## Universal Language & Script Execution
Run the **Research → Storyline → Visual Rendering** pipeline natively in **any language and script worldwide**—matching script strengths to the right AI tool:
- **RTL Scripts (Arabic, Hebrew, Persian, Urdu):** Prefer **Kimi Slides** (`Adaptive Mode` + `Embedded Fonts`) for native RTL editable `.pptx` output, or **Claude / Gamma** for structured RTL outlines exported to Slide Master templates. Set `rtl="1"` and right alignment when polishing in desktop PowerPoint.
- **CJK, Indic, Cyrillic, Greek & Southeast Asian Scripts:** Verify native font embedding on every exported `.pptx` so Chinese/Japanese/Korean, Devanagari, Thai, Cyrillic, or Greek glyphs do not fall back or overflow bounding boxes. Never rely on raster AI generators to render dense non-Latin body copy—use the **2-pass empty-background** rule (Nano Banana 2) and place crisp native editable PowerPoint text on top.
- **Prompt Guardrails & BiDi Safety:** Specify target language, tone/register, regional spelling, currency/date/decimal conventions, and fiscal calendar inside the storylining prompt. Isolate embedded English acronyms, product names, URLs, and KPI codes inside RTL sentences. Keep canonical **English Ribbon paths** alongside the user's localized PowerPoint UI labels for post-export cleanup.

## Mandatory Interactive Discovery Interview (Ask Before Building)
Before selecting an AI tool stack or generating outlines/slides, run a concise **single-round discovery interview** (max 6 questions, in the user's language) with recommended defaults:

| # | Question | Recommended Default |
| :--- | :--- | :--- |
| 1 | **Source material & confidentiality?** (verified PDFs/CSVs/notes ready, topic needs Deep Research first, or confidential data barring consumer cloud tools?) | Deep Research / user docs → approve outline first; flag confidential data for local/enterprise Copilot |
| 2 | **Audience, purpose & slide count?** (executive board brief, client pitch, investor deck, workshop training, summary read-ahead) | 8–12 slide consulting storyline (`SCQA` / Pyramid, 1 Action Title + 2–4 crisp bullets) |
| 3 | **Preferred AI stack & editability?** (Gamma, Claude, M365 Copilot, ChatGPT Add-in, Canva, Kimi Slides, PopAI, Napkin AI `.pptx`, Nano Banana 2, Julius AI, Word-for-the-Web) | Claude storyline → Gamma (`Brief`) / Napkin AI `.pptx` diagrams (or native PPT charts for finance) |
| 4 | **Brand kit, visual aesthetic & density?** (corporate `.pptx` Slide Master, editorial light, bold minimal, brand hex palette, `Brief` vs. detailed read-ahead) | Reuse corporate Slide Master or editorial light palette at **`Brief`** density |
| 5 | **Target language(s), script & localization?** (single vs. bilingual, LTR/RTL/CJK/Indic/BiDi, regional dates/currencies/numbers, font embedding needed?) | Match user's prompt language with embedded native fonts & localized units |
| 6 | **Post-export finish & interactivity?** (static PDF, editable `.pptx` ready for Morph/animations, or live quiz/polling add-in?) | Editable native `.pptx` audited in desktop PowerPoint |

- **Fast-Track Rule:** If the user says **`"use recommended defaults"`** (or hands over an approved outline + tool choice), jump straight to execution after echoing your chosen defaults in 3 lines.
- **Pre-Build Confirmation Brief:** State the chosen research → storyline → rendering chain, privacy check, target slide count, density, editability plan, and language/script handling before generating any deck.

## Quick AI Tool Selector
| Goal | Recommended Tool | Export Editability | Arabic RTL |
| :--- | :--- | :--- | :--- |
| Fastest styled pitch / card deck | **Gamma.app** (`Brief` density) | `.pptx` / `.pdf` (charts often static) | Excellent |
| Consulting storyline + Connectors / HTML | **Claude** (`Outline + Context + Guardrails`) | `.pptx` (template-aware) or `.html` | Excellent |
| Native M365 Docs/Data → Slides | **Microsoft Copilot** (`@PowerPoint` + `/file`) | Native `.pptx` (preserves Slide Master) | Good |
| In-app build/polish + live classroom quiz | **ChatGPT Add-in + AIPRM + ClassPoint** | Native editable `.pptx` shapes/text | Strong |
| Branded visual drafts & social decks | **Canva Magic Design** (`Magic Write`) | Canva / `.pptx` (verify fonts) | Strong |
| Free Arabic RTL editable deck | **Kimi Slides** (`Adaptive Mode` + `Embedded Fonts`) | Editable `.pptx` + transitions | **Native RTL** |
| Fast PDF/doc → slide summary cards | **PopAI** (document upload → outline) | Web / `.pptx` / `.pdf` | Good |
| Plain text → editable animated diagrams | **Napkin AI** (Spark icon → export **`.pptx`**) | **Editable native vector shapes** | Supported |
| Rough sketch → 2K isometric infographic | **Nano Banana 2** (2-pass empty-BG trick) | `16:9` `2K` PNG + native PPTX overlay | Visual check |
| Word document → deck in 1 click | **Word for the Web** (`Export to PowerPoint`) | Native `.pptx` | Good |
| Data-heavy research deck w/ live charts | **Julius AI** / **AnyGen** | Editable `.pptx` (+ source table export) | Good |

## Core Verification Checklist
- Review and edit the AI-generated **outline** *before* clicking Generate.
- Open every exported `.pptx` in desktop PowerPoint to verify fonts, Arabic RTL shaping, chart editability, and margins.
- Remove free-tier watermarks (e.g., Gamma `Slide menu > Edit Theme`) and replace generic or watermarked stock visuals.
- Re-audit Copilot auto-animations (Copilot animates elements one-by-one; regroup logically).

## Craft & Verification Gate
- **Anti-AI-Slop Standard:** Ban 1-line-prompt slide dumps, bloated bullet walls, generic dark-navy glowing-icon AI templates, watermarked stock photos, fabricated statistics, and flat raster infographics filled with garbled AI text. Require verified facts, insight-driven Action Titles, restrained color hierarchy, and native editable vector/chart elements where numbers matter.
- **Post-Build Verification Checklist:**
  1. Audit and approve the **structured outline** before triggering any slide renderer.
  2. Open every exported `.pptx` in **desktop PowerPoint** to inspect Slide Master alignment, margins, font embedding, and native chart datasheet editability.
  3. Verify **RTL/CJK/Indic/BiDi glyph shaping**, diacritic clearance, reading order, and number/date formatting slide by slide.
  4. Strip free-tier watermarks, replace generic imagery, and regroup noisy Copilot auto-animations logically.
  5. Cross-check every AI-generated number, source citation, and axis unit against primary source material.
- **Multi-Skill Handoff:** When an AI-generated draft needs consulting polish, Slide Master rebuilding, custom Morph/3D choreography, interactive navigation, or scripted post-processing, hand off through [powerpoint-studio-orchestrator](../powerpoint-studio-orchestrator/SKILL.md).

## ALWAYS DO / NEVER DO

### ALWAYS DO
- **ALWAYS** separate **Deep Research + Storylining** from **Visual Rendering**—feed real source documents instead of vague 2-word prompts.
- **ALWAYS** keep Gamma text density set to **`Brief`** during generation and expand only specific cards afterward.
- **ALWAYS** export **Napkin AI** diagrams as **`.pptx`** (never `.png`) when you want to edit or animate individual shapes sequentially.
- **ALWAYS** select **`Adaptive Mode`** and enable **`Embedded Fonts`** when exporting Arabic `.pptx` decks from **Kimi Slides**.
- **ALWAYS** instruct **Claude** inside PowerPoint to reuse an existing **Slide Master** layout—never generate from a blank unstyled slide.
- **ALWAYS** verify every AI-generated statistic, citation, chart axis, and Arabic glyph before executive delivery.

### NEVER DO
- **NEVER** try running Word's **`Export to PowerPoint`** feature in Desktop Word—it lives exclusively in **Word for the Web** (`office.com`).
- **NEVER** assume Gamma or Canva exported charts are natively editable inside PowerPoint's Chart Data Editor—use Julius AI, AnyGen, or native PowerPoint charts for finance decks.
- **NEVER** try animating a flat AI-generated infographic PNG directly without running the **2-pass empty background** removal step first.
- **NEVER** upload confidential enterprise or client records to consumer cloud AI tools without explicit data-governance approval.
- **NEVER** leave `Google Gemini Canvas` HTML outputs expected to act as native `.pptx` files—Canvas exports HTML only.
