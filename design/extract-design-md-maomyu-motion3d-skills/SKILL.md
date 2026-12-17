---
name: extract-design-md
description: Analyze any reference URL, local HTML/CSS codebase, or screenshot and extract a strict reusable DESIGN.md containing exact hex tokens, WCAG 2.1 contrast ratios, font families, type scale, radii, borders, shadows, spacing rhythm, above-the-fold ratio, and motion curve tokens. Use before building multi-page sites or cloning a visual system cleanly; not for editing backend logic.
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
    - design-system
    - design-tokens
    - design-md
    - typography
    - wcag-contrast
    - ui-architecture
---

# Extract DESIGN.md — Strict Visual Token & Architecture Specification

> **Free MIT Design System Agent Skill (`Assets & Tools` / `agent-skills-other` · MIT)**
> Turn any reference URL, local HTML/CSS project, or static UI screenshot into a deterministic, machine-enforceable **`DESIGN.md`** before writing a single page component. Eliminates token drift, arbitrary hex guesses, inconsistent type scales, and broken contrast across multi-turn agent coding sessions.
> *中文触发提示：从任意参考网页 URL、本地 HTML/CSS 项目或设计稿截图提取严格可复用的 `DESIGN.md`（色板 Hex + WCAG 对比度、字族/字阶/行高表、圆角阴影边框、间距节律、首屏黄金比例与动效曲线 tokens）。*

---

## 1. When to Activate & Input Modes

Activate this skill whenever a user provides one of three inputs and wants subsequent pages or components to inherit an exact visual language:

| Input Mode | Primary Signal Source | Precision Level | Mandatory Verification |
|---|---|---|---|
| **Mode A: Live URL / Local Dev Server** | Headless browser `getComputedStyle()` DOM sweep via [`references/token-extraction-rules.md`](references/token-extraction-rules.md) | **Exact (100%)** | Measure at `1440×900` (desktop) AND `390×844` (mobile) |
| **Mode B: Local HTML / CSS / Tailwind Repo** | `:root` CSS custom properties, `tailwind.config.*`, `@font-face`, keyframe/transition declarations | **Exact (100%)** | Cross-check computed overrides on `body`, `h1`–`h4`, `.btn`, `.card` |
| **Mode C: Screenshot / Static Image** | Pixel-cluster sampling + structural proportion audit | **Calibrated Estimate** | Mark sampled hex values `(sampled)` and verify WCAG contrast algebraically |

**Hard Rule:** Never invent vague prose such as *"clean modern palette"* or *"soft rounded corners."* Every visual attribute in `DESIGN.md` MUST be backed by a concrete numeric token (`#HEX`, `px`/`rem`, `ratio`, `cubic-bezier(...)`, `ms`).

---

## 2. Five-Step Extraction Workflow

Execute in strict order and write the final output to `./DESIGN.md` (or the user's requested path) following [`references/design-md-template.md`](references/design-md-template.md):

### Step 1 — Capture Ground-Truth Signals
- **Live URL / Local Server:** Run the zero-dependency DOM extraction snippet in [`references/token-extraction-rules.md`](references/token-extraction-rules.md) inside Playwright or Chrome DevTools Console at both `1440×900` and `390×844`.
- **Local Repo:** Grep `:root`, `@theme`, `@font-face`, `border-radius`, `box-shadow`, `transition`, and `@keyframes`. Deduplicate by frequency; any token appearing `< 2` times goes into *Exceptions*, not *Core Tokens*.
- **Screenshot Only:** Sample at least 7 distinct regions: page canvas, elevated surface, primary text, secondary/muted text, hairline border, primary CTA fill + label, and accent highlight. Measure header height, hero headline height, and fold coverage as percentages of viewport height.

### Step 2 — Normalize Color System & Compute WCAG 2.1 Contrast
1. Convert all `rgb()`/`rgba()`/`oklch()`/`hsl()` colors to canonical uppercase `#RRGGBB` (plus alpha notation `rgba(...)` for translucent overlays).
2. Group into semantic roles (`--bg-canvas`, `--bg-surface`, `--bg-elevated`, `--ink-primary`, `--ink-secondary`, `--ink-muted`, `--border-subtle`, `--border-strong`, `--accent-primary`, `--accent-fg`, `--status-ok`, `--status-warn`, `--status-err`).
3. Compute the exact **WCAG 2.1 Contrast Ratio** `(L1 + 0.05) / (L2 + 0.05)` for every Foreground × Background pair using the formula in [`references/token-extraction-rules.md`](references/token-extraction-rules.md):
   - Body text (`< 18px` regular / `< 14px` bold): **MUST be `>= 4.5:1`** (AA). Flag any pair below `4.5:1` with a recommended compliant hex adjustment.
   - Display headings (`>= 24px` regular / `>= 18.66px` bold) and UI interactive borders/icons: **MUST be `>= 3.0:1`**.
   - Never promote decorative low-contrast gray (`< 3.0:1`) as a readable body or caption token.

### Step 3 — Audit Typography, Type Scale & Line Measure
Record exact computed metrics for `Display / H1`, `H2`, `H3`, `Body`, `Caption`, `Mono / Data`, and `Micro / Kicker`:
- Font stack (primary family + fallback stack + `font-display: swap` check)
- Desktop & Mobile `font-size` (`clamp(...)` if fluid), `font-weight`, unitless `line-height`, `letter-spacing` (`em`), and `text-transform`
- Compute the **Type Scale Ratio** (`H1 / Body`, typically `2.75×–4.5×` for editorial/hero pages, `1.75×–2.5×` for dense app dashboards)
- Record maximum readable prose measure (`max-width: 56ch–68ch`) and verify `font-variant-numeric: tabular-nums` on KPI counters, prices, and tables.

### Step 4 — Extract Geometry, Elevation, Spacing Rhythm & Fold Ratio
1. **Spacing Base Unit:** Compute the greatest common divisor (GCD) of section padding, card padding, and grid gaps — almost always `4px` or `8px`. Document the active spacing ladder (e.g., `4 / 8 / 12 / 16 / 24 / 32 / 48 / 64 / 96px`).
2. **Radii Hierarchy:** Enforce concentric nesting (`inner_radius = max(0, outer_radius - padding)`). Record explicit tiers: `radius-xs`, `radius-sm`, `radius-md`, `radius-lg`, `radius-pill`.
3. **Borders & Shadows:** Separate *Dark-Mode Elevation* (1px translucent borders `rgba(255,255,255,0.08–0.16)` + subtle surface luminance step) from *Light-Mode Elevation* (layered ambient + contact shadow). Never mix neon glow shadows into minimal editorial systems.
4. **Above-the-Fold Ratio (`1440×900` desktop / `390×844` mobile):**
   - Measure `navHeight / viewportHeight` (healthy band: `6%–9%`, `56px–80px`).
   - Measure visual focal anchor coverage vs copy block area vs negative space (`>= 30%` breathing room for premium hero compositions).
   - Confirm primary value proposition + primary CTA sit completely above `y = 900px` (desktop) and `y = 844px` (mobile).

### Step 5 — Extract Motion Grammar & Lock Anti-Drift Rules
- Capture every active transition duration (`120ms–180ms` micro-hover, `240ms–360ms` drawer/modal, `500ms–800ms` scroll/hero entrance) and easing curve (`cubic-bezier(...)` or spring `stiffness / damping / mass`).
- Document `prefers-reduced-motion: reduce` fallback policy.
- Append a **Hard Constraints & Forbidden Drift** block (e.g., max accent hues = 2, zero unapproved gradient fills, zero arbitrary Tailwind `text-[#...]` overrides outside `DESIGN.md`).

---

## 3. Downstream Enforcement Contract

After emitting `DESIGN.md`, instruct the implementation workflow to obey three rules on every subsequent edit:
1. **Single Source of Truth:** Mirror every token from `DESIGN.md` Section 2–5 into `:root` CSS custom properties (`tokens.css`) or Tailwind `@theme` before writing markup.
2. **Zero Magic Numbers:** Reject hardcoded hex colors, off-scale spacing values (e.g., `17px`, `23px`), or unapproved border radii in PRs/components.
3. **Viewport Parity Check:** Re-verify `1440×900` and `390×844` after each page is built; pair with `web-taste-100-audit` before final handoff.

---

## 4. Reference Files

- [`references/design-md-template.md`](references/design-md-template.md) — Drop-in canonical `DESIGN.md` structure with complete tables and CSS `:root` export block.
- [`references/token-extraction-rules.md`](references/token-extraction-rules.md) — Executable Playwright/DevTools extraction script, WCAG 2.1 luminance math, and screenshot sampling protocol.

---

## 5. Verification Checklist

- [ ] Every color in `DESIGN.md` has an exact `#RRGGBB` value and semantic token name.
- [ ] Every Text × Surface combination lists a computed WCAG 2.1 contrast ratio (`>= 4.5:1` for body, `>= 3.0:1` for large text/UI).
- [ ] Typography table specifies desktop + mobile sizes, weights, unitless line-heights, and letter-spacing for all 6+ text tiers.
- [ ] Spacing ladder declares a consistent base unit (`4px` or `8px`) and explicit container max-width / gutter widths.
- [ ] Above-the-fold measurements cover both `1440×900` and `390×844`.
- [ ] Motion section defines exact durations, easing curves, and `prefers-reduced-motion` degradation.
- [ ] Ready-to-paste `:root { ... }` CSS variables block matches every table row 1:1.
