---
name: web-taste-100-audit
description: Audit any landing page, web app, or 3D interface against a quantified 100-point Anti-AI-Slop and Mobile Overflow rubric (10 dimensions x 10 verifiable items), catching generic purple-blue gradient cards, low-contrast gray-on-gray text, mobile sub-card/table truncation, decorative badge clutter, and missing interactive feedback, then emitting prioritized P0/P1/P2 line-level fixes. Use before shipping or polishing frontends; not for backend security pentests.
license: MIT
metadata:
  author: Motion3D
  version: "2.0.0"
  pillar: assets-tools
  category: agent-skills-other
  difficulty: beginner
  tier: free
  page_url: "https://motion3d.dev/assets/agent-skills/"
  tags:
    - design-audit
    - anti-ai-slop
    - mobile-qa
    - accessibility
    - ui-craft
    - ux-review
---

# Web Taste 100 Audit — Quantified Anti-AI-Slop & Mobile Overflow Rubric

> **Free MIT Frontend Design & QA Audit Skill (`Assets & Tools` / `agent-skills-other` · MIT)**
> Replaces subjective *"make it look cleaner"* feedback with an objective **100-point (10 × 10) engineering rubric**. Catches generic AI-generated template clichés, low-contrast text, mobile `390×844` horizontal overflow and sub-card/table clipping, dead buttons, and visual clutter — outputting deterministic **P0 / P1 / P2 line-level patch directives**.
> *中文触发提示：100 分制量化「去 AI 模板味（Anti-AI-Slop）」与移动端截断审计清单（10 大维度 × 10 条可核验检查项），输出按 P0/P1/P2 排序的逐行修改指令。*

---

## 1. Grading Bands & Hard Ship Gates

Score every single one of the 100 binary (`1` = Pass, `0` = Fail) criteria in [`references/100-point-audit-rubric.md`](references/100-point-audit-rubric.md):

| Score Band | Verdict | Action Required |
|---|---|---|
| `92 – 100` | **Flagship Ready** | Ship cleanly; address any optional P2 polish |
| `80 – 91` | **Solid — Polish Needed** | Resolve all P0 + P1 items before public launch |
| `65 – 79` | **Template Smell Detected** | Fix structural hierarchy, contrast, and mobile clipping first |
| `< 65` | **Fail (AI-Slop / Broken Layout)** | Block release; execute full P0/P1 refactor pass |

### Automatic P0 Release Blockers (Regardless of Total Score)
Any failure on these items MUST be flagged **P0** and blocks ship approval:
1. Horizontal page scroll or clipped sub-cards/tables at `390×844` mobile (`scrollWidth > innerWidth`).
2. Body text or CTA label below `4.5:1` WCAG 2.1 contrast (especially gray-on-gray muted text).
3. Dead or no-op primary CTA, broken nav link, or JS console error during real click/scroll interaction.
4. Hero lacks a clear above-the-fold visual focal anchor or pushes the primary headline/CTA below `y = 844px` on mobile / `y = 900px` on desktop.

---

## 2. Five-Step Audit Execution Protocol

1. **Inspect Both Viewports First:** Evaluate the page (live via Playwright/browser or full HTML/CSS source) at **`1440×900` (desktop)** AND **`390×844` (mobile)**. Run the automated DOM overflow & contrast detector in [`references/100-point-audit-rubric.md`](references/100-point-audit-rubric.md) Section 3 whenever a live DOM is available.
2. **Score All 10 Dimensions Explicitly (10 × 10 = 100):**
   - **D1.** Visual Restraint & Anti-AI-Slop Signals (`0–10`)
   - **D2.** Color Hierarchy & WCAG Contrast (`0–10`)
   - **D3.** Typography Scale, Tracking & Line Measure (`0–10`)
   - **D4.** Above-the-Fold Focal Anchor & Ratio (`0–10`)
   - **D5.** Layout Rhythm, Alignment & Whitespace (`0–10`)
   - **D6.** Mobile `390px` Overflow, Sub-Cards & Tables (`0–10`)
   - **D7.** Interactive States & Real Feedback (`0–10`)
   - **D8.** Motion Discipline & 60fps Frame Pacing (`0–10`)
   - **D9.** Media, Icon & Surface Craft (`0–10`)
   - **D10.** Copy Clarity & Signal-to-Noise Ratio (`0–10`)
3. **Never Hand-Wave:** Every deducted point MUST cite the exact file, line number (or DOM selector), measured metric (e.g., `contrast 2.8:1`, `scrollWidth 438px > 390px`, `4 decorative pills in hero`), and the failing criterion ID (`D1.2`, `D6.4`, etc.).
4. **Emit P0 / P1 / P2 Line-Level Fix Instructions:** Sort fixes strictly by severity (`P0` broken layout / contrast / dead CTA -> `P1` AI-slop visuals / hierarchy / mobile tightness -> `P2` micro-polish) using the exact patch output format in Section 3 below.
5. **Re-Score After Patching:** When asked to fix, apply the P0 + P1 edits directly, re-run the `1440×900` and `390×844` checks, and print the `Before -> After` scorecard delta.

---

## 3. Mandatory Report & Line-Level Fix Output Format

Always format audit reports identically so engineers and downstream agents can patch mechanically:

```markdown
## Web Taste 100 Audit — <Page / Component Name>

**Total Score:** `74 / 100` (Verdict: Template Smell Detected)
**Viewports Tested:** `1440×900` Desktop | `390×844` Mobile

| Dimension | Score | Failing IDs |
|---|---|---|
| D1. Anti-AI-Slop Restraint | 6/10 | D1.1, D1.3, D1.5, D1.8 |
| D2. Color & Contrast | 7/10 | D2.2, D2.4, D2.7 |
| ... | ... | ... |
| D10. Copy & Signal Ratio | 8/10 | D10.3, D10.9 |

### P0 — Release Blockers (Fix Immediately)
1. **[D6.2] Mobile pricing table overflows viewport (`462px > 390px`)**
   - **Location:** `src/styles.css:218` (`.pricing-table`)
   - **Observed:** Fixed `min-width: 440px` without scroll wrapper forces horizontal page scroll at `390px`.
   - **Exact Fix:** Wrap `<table>` in `.table-scroll { overflow-x: auto; -webkit-overflow-scrolling: touch; max-width: 100%; }` or stack rows into `<dl>` cards below `640px`.

2. **[D2.2] Muted helper copy fails WCAG AA (`2.9:1 < 4.5:1`)**
   - **Location:** `src/styles.css:44` (`--ink-muted: #525866` on `#14161D`)
   - **Exact Fix:** Raise `--ink-muted` to `#8C96AA` (`5.9:1` on `#14161D`).

### P1 — High-Impact Craft & Anti-Slop Fixes
3. **[D1.1] Generic cyan-to-purple gradient card border & heading fill**
   - **Location:** `src/components/FeatureGrid.tsx:52`
   - **Exact Fix:** Replace `bg-gradient-to-r from-indigo-500 via-purple-500 to-cyan-400` with flat `--bg-surface` (`#0F1117`) and `1px solid rgba(255,255,255,0.10)`.

### P2 — Micro-Polish
4. **[D3.7] KPI metrics jitter during count-up**
   - **Location:** `src/styles.css:309` (`.metric-value`)
   - **Exact Fix:** Add `font-variant-numeric: tabular-nums;`.
```

---

## 4. Reference File

- [`references/100-point-audit-rubric.md`](references/100-point-audit-rubric.md) — Complete 100 verifiable criteria (`D1.1` through `D10.10`) plus ready-to-run Playwright DOM/mobile audit script.
