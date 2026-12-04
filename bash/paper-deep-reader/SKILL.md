---
name: paper-deep-reader
description: >-
  Generate a standalone interactive HTML deep-reading monograph from a research paper PDF
  (local file, Zotero item, arXiv, or OA DOI) with verified equations, flowcharts, and charts.
  Explicit invocation only — use only when the user names paper-deep-reader or explicitly asks
  for an interactive HTML paper deep-reading page; do not auto-trigger for quick Q&A or summaries.
license: MIT
metadata:
  version: "2.5.0"
---

# Paper Deep Reader (`paper-deep-reader`)

Turn a research paper PDF into a standalone, interactive HTML monograph that **fully replaces reading the source PDF** while being **far clearer and lower-friction to understand**.

**North-Star Principle — Source Layer vs. Mentor / Reading-Aid Layer**:
- **Source Layer (replaceability)**: Every section, core definition/claim/theorem, numbered equation, figure, table, appendix, and substantive footnote is faithfully conveyed in plain, restrained academic prose with traceable original numbering (secondary bulk folds into `<details class="deep-dive">`, never silently dropped).
- **Mentor & Reading-Aid Layer (clarity)**: Visually separated `.aside-note` commentary (with a concise `.aside-tag`), concrete walkthroughs, visual explainers, symbol reference, and interactive components exist solely to remove real comprehension barriers—never repeating what the Source Layer already stated cleanly.

*(Single-source detailed rules live in `references/`: read `academic-writing-guide.md` before drafting, and `diagram-and-layout-guide.md` + `plotting-guide.md` before creating figures or interactivity.)*

---

## Input Adapters (Zero Hard Dependencies)

Resolve the source paper via the lightest path, and **prefer the most complete edition** when multiple versions exist (e.g., an extended preprint with appendices over a truncated proceedings version; record the exact edition in `.sources-box`):

1. **Local PDF path (default)**: Read the user-supplied `.pdf` directly.
2. **Built-in zero-dependency fetcher (`scripts/fetch_paper.py`, Python stdlib only)**:
   - **arXiv ID / URL**: `python scripts/fetch_paper.py --source <arXiv_ID_or_URL> --out <workdir>`
   - **DOI (Open Access)**: `python scripts/fetch_paper.py --source <DOI> --out <workdir>` — retrieves Crossref metadata and searches legal OA PDFs (OpenAlex, Europe PMC, Semantic Scholar, optional Unpaywall via `--email`/`UNPAYWALL_EMAIL`). On paywalled papers (exit code `2`, `PAYWALL_OR_NO_OA_PDF`), **stop and ask the user for a local PDF or Zotero item**—never fabricate content from an abstract and never use unauthorized sources.
   - **Zotero 7+ Local API**: `python scripts/fetch_paper.py --zotero-query "<paper title>" --out <workdir>` (or `--source "zotero://..."` / `--zotero-key <ITEM_OR_ATTACHMENT_KEY>`) auto-detects the local Zotero port and data/attachment directories while bypassing system proxies (override via `--zotero-url` / `ZOTERO_LOCAL_URL`), resolving personal or group-library PDFs, parent metadata, and notes.
3. **Optional MCP / CLI tools**: Use installed `zotero-cli`, `zotero-mcp`, or paper-search MCP directly when available.

Store all intermediate files (extracted text, page PNGs, `reading_plan.md`, widget fragments, plotting scripts, QA screenshots) inside a dedicated temporary task directory (honoring workspace rules such as `temp/<task>/`); never litter the repository root.

---

## 4-Stage Workflow

### Stage 1 · Source Grounding & Comprehension Diagnosis
1. Verify once which Python interpreter has `pymupdf`, `matplotlib`, `numpy`, and `PIL`, then reuse it throughout. Run:
   ```bash
   python scripts/extract_pdf.py --pdf <paper.pdf> --out <workdir>
   ```
   This extracts `pdf_text.txt`, renders every page to `pdf_pages/page_NN.png` (`150 DPI`), prints `PAGE_MAP`, and writes `source_inventory.json` (`SOURCE_INVENTORY` with detected figures, tables, exact `caption_bbox`, exact `raster_images` bounds, numbered equations, and appendix start page).
2. Visually inspect page PNGs in **one parallel `read_file` batch** (or 2 batches for long papers) to verify equations, symbols, table values, footnotes, and figures—never read PNGs one by one. For standard papers (≤20 pages), inspect all non-bibliography pages; for long papers (>20 pages), inspect all PNGs containing equations, figures, or tables while reading pure-text routine pages via `pdf_text.txt` (always skip 100% pure bibliography PNGs).
3. **When the paper contains numeric tables, arithmetic derivations, or quantitative walkthroughs**, run one upfront Python grounding script to cross-check arithmetic and compute exact walkthrough values (skip cleanly on pure-prose or pure-theory papers); crop original figures (`extract_pdf.py --crop PAGE:x0,y0,x1,y1:name.png`, `240 DPI`) using `caption_bbox` + `raster_images` hints plus visual inspection of page PNGs (always verify cropped PNGs visually).
4. **Three-Tier Obstacle Diagnosis & Compact `reading_plan.md`** (rubric & template in `references/academic-writing-guide.md` §1 & §5):
   - **Tier 1 (Source structural diagnosis — always)**: Identify the paper's core proposed mechanism/structure, counter-intuitive design choices, and static-expression bottlenecks, matching each to the appropriate orthogonal reading-aid role(s) in `references/academic-writing-guide.md` §5 (Static Clarity, Collapsible Concrete Minimal Walkthrough, and strictly gated Dynamic Interactive Modules).
   - **Tier 2 (Optional public web calibration — open-ended queries only)**: Only when the paper carries a public identifier (arXiv ID, DOI, or published venue) and web search is available, run at most 1–2 concise open-ended queries (`<paper title>` + generic pain-point words such as `confusing / intuition / walkthrough / explained`, snippets only)—**never pre-seed specific sub-mechanism or equation names into the query**, and never query private or unpublished titles.
   - **Tier 3 (Local mentor fallback)**: When offline or unindexed, ask which points an adjacent-field graduate student would pause on in a group meeting.
   - **Fact Firewall**: External and prior knowledge discovers *what is hard and what aid to build*—never overrides Source Layer facts; non-PDF context belongs strictly inside `.aside-note`.
   - Write a compact `<workdir>/reading_plan.md` (tables & keywords only—keep Key Claims Lock, Coverage Map, Glossary Lock, and Obstacle→Aid Diagnosis Table; no paragraph pre-drafts). Run end-to-end autonomously by default; pause to confirm the Obstacle→Aid table *only* if the user asks to preview the plan first.

### Stage 2 · Synthesis & Main-Thread Modular Authoring
Read `references/academic-writing-guide.md` before drafting `body.html`, and `references/diagram-and-layout-guide.md` before planning interactive components or custom SVGs.
- **Main-thread single-agent execution (default)**: Keep `body.html`, static `.diag-svg`/`.fig-steps`, Matplotlib charts, and interactive `.lab-box` widgets in the main conversation (warm prompt cache, ~40–50% lower token cost, zero handoff drift, and seamless follow-up widget edits/additions).
  - Follow the 3-part flow (**Entry** → **Body** following the paper's own spine → **Closing**), separating Source Layer prose from `.aside-note` mentor commentary, weighting length strictly by comprehension difficulty, tagging source figures/tables with `data-src="figN"` / `data-src="tabN"`, and matching headings with `<span class="src-sec">§N</span>`.
  - Write `body.html` (leaving clean `@@WIDGET_N@@` placeholders) in **1 write** for short/medium papers or **2–3 logical chunks** for long papers—never cram interactive widget JS into the same write turn as `body.html`.
  - **High-bar modular widgets (Demand-Driven, Zero Quota/Cap)**: Build bespoke interactive modules **only** when they pass all Three Hard Gates in `references/diagram-and-layout-guide.md` §5 (grounded & verifiable, irreplaceable interactive gain, demand-driven with zero count quota or cap); keep static linear walkthroughs cleanly decoupled in collapsible `<details class="deep-dive">` drawers. Author heavy widgets in their own `widget_N.html` / `widget_N.js` / optional `widget_N.css` in dedicated turns (tiny lightweight widgets may share a turn, always separate from `body.html`).
  - **Opt-in subagent fallback only**: Dispatch interactive widgets to parallel `inherit` subagents *only* when the host environment has a tight context window (e.g., ~200k on long papers) or the user explicitly requests parallel speedup; never spawn subagents for static SVGs or `.fig-steps`, and never let subagents re-read the source PDF.
  - Use the Native Class Quick-Reference in `references/diagram-and-layout-guide.md` §6 directly without spending turns reading `assets/theme-morandi.css`.

### Stage 3 · Visuals, Figures & Assembly
Read `references/diagram-and-layout-guide.md` and `references/plotting-guide.md` before generating visuals.
- **When quantitative plots are warranted** (skip Matplotlib entirely on pure-theory or non-quantitative papers), generate all Matplotlib vector SVGs + preview PNGs in **one consolidated plotting script**, inspect all preview PNGs in **one parallel `read_file` batch**, fix any hard defects (clipping, overlaps, glyph issues) until clean, and cap purely cosmetic tweaks at 1 pass.
- Account for every source figure visibly (redraw data-backed charts when clearer; high-DPI crop fidelity-dependent visuals and pair them with a flow-ordered `.fig-guide` visual reading key whenever cross-language labels, multi-part structure, or non-verbal visual encodings appear—never leaving a cropped source figure with only a bare page-number caption).
- Reuse `assets/widgets.js` for all built-in infrastructure (collapsible sidebar, Lightbox with optional `.fig-guide` drawer, right-rail floating `.fig-guide` panels, interactive tables, toggleable KaTeX symbol hover cards & rail-aligned symbol sheet, uniform prose+KaTeX highlights/marginalia, `.fig-steps` steppers, `data-set-view`) and `assets/theme-morandi.css` `.lab-*` primitives for bespoke interactive widgets.
- Assemble the single-file HTML via `scripts/assemble_html.py` using `@@TOKEN@@` placeholders (repeatable `--frag`, `--svg`, `--img`, `--extra-css`, `--extra-js`; bundles local offline KaTeX from `assets/katex/` by default for zero-network reliability—pass `--cdn-katex` only when minimizing file size for hosted web demos; never write ad-hoc base64 scripts):
  ```bash
  python scripts/assemble_html.py --title "..." --lang zh-CN --body <workdir>/body.html --out <output/paper.html> \
    [--frag WIDGET_1=<workdir>/widget_1.html] \
    [--svg SVG_PLOT1=<workdir>/plot1.svg] [--img IMG_FIG1=<workdir>/crops/fig1.png] \
    [--extra-css <workdir>/widget_1.css] [--extra-js <workdir>/widget_1.js] [--cdn-katex]
  ```

### Stage 4 · Dual-Layer QA & Delivery
1. Chain assembly + static QA (with `--inventory` and `--claim-check`) + headless-Chrome audit/screenshots in **one shell command** (using your host shell's sequential chaining syntax):
   ```bash
   python scripts/qa_static.py <output/paper.html> --inventory <workdir>/source_inventory.json --claim-check
   python scripts/qa_browser_shots.py --html <output/paper.html> --out <workdir>/qa_shots
   ```
   - Fix every `FAIL` and geometric/runtime audit issue (`qa_browser_shots.py` measures true unclipped page height, checks runtime errors, overflow, broken images, KaTeX errors, `.diag-svg` and `.lab-box` SVG geometry plus HTML DOM integrity—such as unescaped unknown tags or empty buttons/headers—across interactive smoke clicks, slices full page height into `2500px` PNGs, and emits `lab_states.png` whenever `.lab-box` widgets have non-default discrete modes).
   - **Resolve every source-coverage and equation-symbol `WARN`**: add any missing source figure/table with `data-src` (or verify false positives in `source_inventory.json`), ensure `<table data-sym-table>` uses KaTeX `$...$`, and unpack or index any equation symbol flagged as unexplained locally and absent from the symbol table.
   - **Verify rendered claims against the source (`--claim-check`)**: Review the final rendered KPI cards, abstract, conclusion, and any optional `data-claim-review` blocks echoed by `qa_static.py --claim-check` directly against the source paper. Use `reading_plan.md` only to locate evidence—never as authority over the source: if the supporting source passage is not in view, reopen `pdf_text.txt` or the corresponding `pdf_pages/page_NN.png` (preferring the page image whenever table headers, footnotes, or notation determine scope). Confirm every whole claim's numbers, comparators, and essential scope/conditions hold standalone, and fix any drift in the HTML before delivery.
   - Inspect all QA slices (plus `lab_states.png` if generated) in **one parallel `read_file` batch**; fix any hard defect (broken render, overlap, clipped text, JS error, unclear state switch) until clean, and cap purely cosmetic polish at 1 pass.
2. **Delivery & Fast Hot-Update Protocol**:
   - **Initial run**: Deliver standalone HTML only; never overwrite an earlier unrelated file, and never export PDF unless explicitly requested.
   - **Follow-up targeted edits**: When the user asks to redesign, fix, or add a specific widget or section on the current deliverable, edit **only** the affected `widget_N.*` or local `body.html` block, re-assemble in place, and re-run Stage 4 QA—never re-run Stage 1–3 from scratch.

---

## Execution & Browser Performance Guardrails

- **Context discipline**: Main agent owns the full pipeline by default (PDF reading, compact `reading_plan.md`, prose, static SVGs, modular per-turn widgets, Matplotlib batch plotting, `--crop`, and final QA); opt-in subagents are reserved strictly for tight-context hosts or explicit parallel speedup requests, scoped to standalone `.lab-box` widgets with zero PDF re-reads.
- **Minimal turn overhead**: Batch PNG reads without `ls` turns (`extract_pdf.py` prints `PAGE_MAP` and `SOURCE_INVENTORY`); keep grounding, plotting, and QA-chaining consolidated.
- **Browser rendering safety**:
  - Zero render-blocking Google Fonts `<link>` tags and zero `backdrop-filter: blur(...)`;
  - Keep `ignoredTags: ['script','noscript','style','textarea','pre','code','svg']` in KaTeX auto-render and escape `<` as `&lt;` inside math;
  - Pass `rasterized=True` on Matplotlib artists with >500 scatter markers or >2,000 polyline vertices; keep `data-flow` particles to at most 1 flowchart per page.

---

## Anti-Patterns to Never Ship

- **Silent source omissions**: Dropping a source figure, table, or appendix without accounting for it visibly on the page.
- **Cross-component repetition & webpage self-talk**: Repeating the same numbers across summary, table, chart, prose, and closing; repeating `.fig-guide` inside `<figcaption>`; adding webpage-tour chatter ("how to read this page", "hover to preview", "click to zoom").
- **Unbalanced prose register**: Either dense AI-jargon noun piles harder to read than the original paper, or casual tech-blog slang and clickbait hype; backstage QA noise (`核验口径`, `全量复核`, `[原文核验事实]`, `校验通过`).
- **Secondary details hijacking Entry**: Letting secondary footnotes, routine setup tweaks, or minor edition discrepancies crowd Hero or `.exec-summary` instead of keeping Entry focused on the paper's central thesis and key findings.
- **Broken, ungrounded, or redundant interactivity**: Fabricating ungrounded proxy behavior to make qualitative claims clickable, duplicating adjacent static visuals, shipping dead controls, hardcoding light-only colors that break Dark Mode, or conflating illustrative examples with measured experimental data.
- **Crowded visuals or unverified numbers**: Squeezing dense multi-item plots into crowded dual panels, stacking two `<figure>` blocks without bridging prose, or copying numbers from OCR/memory without checking rendered PDF PNGs.
