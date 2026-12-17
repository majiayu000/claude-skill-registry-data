---
name: code-diff-devtool-launch
description: Direct a 20s 16:9 architectural developer-tool launch film with a floating matte-dark terminal, live syntax code-diff morph, animated proof cards, and CLI install endplate. Self-contained offline starter + deterministic 1080p MP4 renderer. Use when promoting dev tools, CLIs, or open-source releases; not for mobile consumer app demos.
license: MIT
metadata:
  author: Motion3D
  version: "2.0.0"
  pillar: video-skills
  skill_group: commercial
  category: ui-demo
  difficulty: intermediate
  tier: free
  aspect_ratio: "16:9"
  resolution: "1920x1080"
  default_duration_s: 20
  render_protocol: window.__KINO_RENDER__
  tags:
    - devtool
    - code-diff
    - terminal-ui
    - cli-launch
    - metric-cards
    - html-to-mp4
---

# Code Diff Devtool Launch

> **Self-Contained Offline Video Skill (`1920×1080` · `16:9` · `20s` · MIT)**
> Directs and locally renders a deterministic 1080p developer-tool launch film: warm architectural chalk canvas (`#F2F1EB`) + floating matte-dark terminal → smooth monolith code-diff workbench morph → editorial engineering thesis → 3 anchored white proof cards → CLI install lockup.
> *中文触发提示：开发者工具 / CLI / 开源发布宣传片、代码 Diff 演示视频（16:9 横屏 20 秒，全离线开箱直渲 1080p MP4）。*

---

## 1. Style Identity & Scope

Built specifically for **developer tools, CLIs, code review engines, compilers, and open-source releases**—deliberately rejecting generic neon-on-black hacker tropes in favor of **industrial-design gallery minimalism**:

1. **Warm Studio Chalk × Sculpted Matte Charcoal**: A quiet alabaster-chalk canvas (`#F2F1EB`) with a subtle `48px` architectural dot matrix frames a dark anodized-aluminum terminal monolith centered with soft dual-layer elevation shadows.
2. **Single-Take Monolith Morph**: A compact command pill smoothly expands into a full `1440×730` unified code-diff workbench, visually proving the causal loop from one natural-language prompt or CLI command to real syntax-aware code verification.
3. **Proof-Card Triad + One-Line CLI Lockup**: Three pixel-anchored pure-white proof cards (streaming step bars → live tabular progress bar → oversized benchmark delta) establish engineering credibility before returning to a compact dark pill typing `npx <tool> init`.

**Use When:**
- Launching PR reviewers, automated changelogs, refactoring engines, static analyzers, linters, or build-speed tools.
- Producing GitHub README hero clips, release-note announcement videos, or Product Hunt / X launch trailers.

**Out of Scope:**
- Multi-device consumer mobile app showcases (search `floating-device-canvas-demo` via `motion3d-mcp`).
- Dark conversational AI workspace walkthroughs (search `prompt-to-output-ai-showcase` via `motion3d-mcp`).

---

## 2. Brief & Parameter Contract (`CONFIG`)

Create a small JSON override file (for example `brand.json`) to customize every copy slot, diff line, metric, and palette without touching rendering math:

| Field | Required | Default Example | Constraints & Notes |
|---|---|---|---|
| `brandName` | Yes | `PATCHFLOW` | Brand wordmark rendered with tracked uppercase styling on the endplate |
| `palette` | Optional | `terracotta-chalk` | Built-in presets: `terracotta-chalk` · `cobalt-vellum` · `amber-graphite` (plus optional `paletteOverrides`) |
| `repoPath` / `prTitle` | Optional | `patchflow / core` / `patchflow / core · pr/318 · 36 files changed` | Top terminal chrome repository breadcrumb & expanded workbench title |
| `initialPrompt` / `repoTag` | Yes | `review PR #318 for the zero-copy parser refactor` / `@patchflow/core` | Opening command bar prompt and context pill |
| `diffFile` / `diffLines[]` | Optional | 12-line unified diff array (`{ oldLn, newLn, type: "ctx"\|"del"\|"add", code }`) | Focus on 1 architectural diff hunk; keep each line `<= 64` chars |
| `statementEyebrow` / `statementBody` | Yes | `— WHAT CHANGED` + concise 1–2 line engineering payoff | Strictly `<= 18` English words (or `<= 34` CJK chars) |
| `consoleCmd` | Optional | `patchflow notes pr/318` | Mid-film CLI command typed in Shot 4 (`CONSOLE-TRACE`) |
| `card1Title` / `card2Title` / `card2Total` | Optional | `Streams instead of buffering` / `Progress you can trace` / `50000` | Proof Cards 01 & 02 headings and live tabular counter target |
| `card3Title` / `card3Hero` / `card3Compare` / `card3Delta` | Optional | `Half the peak memory` / `0.8` / `GB  ← 2.1 GB` / `-62% HEAP` | Proof Card 03 headline, hero metric, comparison readout, and green delta badge |
| `installCmd` | Yes | `npx patchflow init` | Final closing one-line install or run command |

---

## 3. Visual Design System

Full machine-readable tokens ship in [references/design-tokens.json](references/design-tokens.json).

### Built-In Original Color Presets
| Preset | Studio Canvas | Terminal Surface | Proof Card | Primary Accent |
|---|---|---|---|---|
| `terracotta-chalk` *(default)* | `#F2F1EB` | `#181B17` | `#FCFCF9` | `#D45D3A` (Terracotta) |
| `cobalt-vellum` | `#EFF2F7` | `#111621` | `#FFFFFF` | `#2C68F6` (Cobalt) |
| `amber-graphite` | `#F4F0E8` | `#1C1A17` | `#FFFDF9` | `#D9841A` (Warm Amber) |

### Typography & Surface Craft
- **Display Sans Stack**: `'SF Pro Display', 'Inter', 'Helvetica Neue', system-ui, sans-serif` (zero external font latency).
- **Code Monospace Stack**: `'SF Mono', 'JetBrains Mono', 'Menlo', 'Monaco', 'Consolas', monospace`.
- **Tabular Numerals Discipline**: All line numbers, row counters, and benchmark readouts enforce `tabular-nums` alignment so fast counters never jitter horizontally.
- **Architectural Depth**: Subtle `48px` drafting dots (`3.5%` opacity) plus soft radial studio vignetting keep light frames tactile rather than flat white; the charcoal monolith pairs dual ambient shadows with a `1px` low-contrast inner highlight rim.

---

## 4. Shot Grammar & 20s Timeline (116 BPM)

Full 7-shot choreography specs ship in [references/shot-grammar.md](references/shot-grammar.md):

| Timecode | Shot Code | Visual Action |
|---|---|---|
| `0.00s – 2.25s` | `PROMPT-PILL` | **Frame-0 Poster**: Centered dark command pill completes a live PR review prompt, attaches `@patchflow/core`, and fires the accent submit dot |
| `2.25s – 6.40s` | `WORKBENCH-MORPH` | Pill smoothly expands to a `1440×730` code-diff workbench, stepping through highlighted `-`/`+` diff lines with a rolling module-verification status bar |
| `6.40s – 9.15s` | `GALLERY-THESIS` | Clean hard cut to uncluttered warm canvas displaying a 2-line plain-English engineering payoff |
| `9.15s – 11.75s` | `CONSOLE-TRACE` | Medium charcoal console returns, typing `patchflow notes pr/318` and printing structured summary metrics |
| `11.75s – 13.50s` | `PROOF-BARS` | White Card 01: 9 staggered streaming bars rise in sequence, illuminating the peak bar in accent color |
| `13.50s – 15.20s` | `PROOF-PROGRESS` | White Card 02: Smooth progress rail advances while tabular row counters climb to `46,840 / 50,000 rows` |
| `15.20s – 17.20s` | `PROOF-METRIC` | White Card 03: Oversized metric `0.8 GB ← 2.1 GB` locks alongside a `-62%` improvement badge |
| `17.20s – 20.00s` | `CLI-LOCKUP` | Compact dark pill returns, typing `npx patchflow init` with an accent check seal above the tracked brand wordmark |

---

## 5. Audio & SFX Cue Sheet (Optional Post-Mix)

Pair with **dry minimal percussion or soft Rhodes synth grooves (`112–120 BPM`)**:

| Cue Time | Event | Sonic Texture |
|---|---|---|
| `0.00s – 1.70s` | Opening prompt typing | Crisp muted tactile mechanical keystrokes |
| `2.25s – 2.85s` | Workbench morph unfold | Tight low-end mechanical air-whoosh |
| `3.00s – 5.80s` | Diff line scan | Subtle precision pulse ticks aligned to active rows |
| `6.40s` | Gallery thesis hard cut | Half-beat music drop + dry wood rim click |
| `9.15s` | Mid console enter | Soft matte card thud |
| `11.75s / 13.50s / 15.20s` | 3 proof cards | Ascending three-note plucked triad |
| `17.20s` / `18.35s` | CLI lockup + check seal | Matching keystrokes resolving into a clean harmonic chime |

---

## 6. Deterministic Local Preview & 1080p MP4 Render Workflow

This skill is **100% self-contained offline**—[references/starter-template.html](references/starter-template.html), [scripts/render_video.mjs](scripts/render_video.mjs) (zero-Python Node 22+ & Chrome CDP), and [scripts/render_video.py](scripts/render_video.py) (Python Playwright + Chrome fallback) ship directly inside this directory:

```bash
# 0. Preflight check (verifies browser + FFmpeg and prints exact 1-line fixes if needed)
node scripts/render_video.mjs --check-env
# (or Python: python3 scripts/render_video.py --check-env)

# 1. Generate a 3x2 visual QA contact sheet first (fast, ~3s)
node scripts/render_video.mjs \
  references/starter-template.html \
  --qa-sheet out/qa_code_diff.png

# 2. Customize brand copy / diff / metrics via JSON and render 1920x1080 MP4
node scripts/render_video.mjs \
  references/starter-template.html \
  --config brand.json \
  --out out/launch_1080p.mp4
```

*(Prefer Python? Replace `node scripts/render_video.mjs` with `python3 scripts/render_video.py` — core rendering, `--config`, `--qa-sheet`, `--stills-dir`, and `--pass` flags are identical; note that `--flicker-audit` is exclusive to `scripts/render_video.mjs`. Local MP4 exports are **silent visual masters by default** so you can add music or voiceover cleanly in post; use Section 5's cue sheet if mixing custom audio. You can also open `references/starter-template.html` directly in any browser to scrub the timeline live.)*

---

## 7. Visual QA & Anti-Slop Checklist

Inspect `out/qa_code_diff.png` before delivering the final MP4:

- [ ] **Frame-0 Poster Guarantee**: At `t = 0.00s`, the warm canvas and dark command pill are already centered with real pre-filled text and a visible cursor—never a blank frame.
- [ ] **Clean Monolith Morph**: Between `2.25s` and `2.85s`, width/height interpolation shows zero clipped text, border-radius jitter, or flicker.
- [ ] **Scannable Unified Diff**: Added (`+`) and removed (`-`) lines are legible at `>= 19px` with aligned monospace line numbers and restrained contrast.
- [ ] **Locked Proof-Card Anchor**: Cards 01, 02, and 03 share the exact same center coordinate with zero vertical/horizontal drift.
- [ ] **Zero Console Errors or Neon Clutter**: Clean studio surface, no glowing neon borders, no truncated text, zero console errors in headless render mode.
- [ ] **Safe Customization Discipline (Important for Text-Only Agents)**: Prefer customizing via `--config brand.json` before rewriting `starter-template.html` from scratch; if you add extra DOM lines or QA labels, keep `>= 12px` spacing from primary buttons and never stamp badges over HUD corners. Generate `--qa-sheet` first (~3–5s) before exporting full 1080p MP4.
