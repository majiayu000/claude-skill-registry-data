---
name: vertical-velocity-sting
description: Direct a 12s 9:16 vertical UI motion sting featuring macro card push-ins, deterministic typing, oversized tabular metric rolls, and cursor popover animations. Self-contained offline starter + deterministic 1080x1920 MP4 renderer. Use when making Reels, Shorts, or X/TikTok SaaS promos; not for desktop dashboards or long tutorials.
license: MIT
metadata:
  author: Motion3D
  version: "2.0.0"
  pillar: video-skills
  skill_group: commercial
  category: social-short
  difficulty: intermediate
  tier: free
  aspect_ratio: "9:16"
  resolution: "1080x1920"
  default_duration_s: 12
  render_protocol: window.__KINO_RENDER__
  tags:
    - vertical-video
    - reels
    - shorts
    - ui-motion
    - saas-promo
    - html-to-mp4
---

# Vertical Velocity Sting

> **Self-Contained Offline Video Skill (`1080×1920` · `9:16` · `12s` · MIT)**
> Directs and locally renders a crisp 12-second vertical UI micro-choreography sting for Reels, Shorts, TikTok, and X: geometric emblem pulse → macro card camera push-in with deterministic typing → oversized `156px` metric roll → staggered nav alignment lock → bezier cursor popover click → loop-friendly brand outro.
> *中文触发提示：9:16 竖屏 SaaS / App 产品微交互快闪宣传片（抖音 / 小红书 / Reels / Shorts，12 秒全离线开箱直渲 1080×1920 MP4）。*

---

## 1. Style Identity & Scope

Built for **Instagram Reels, YouTube Shorts, TikTok, and X mobile feeds**. Rather than cramming cluttered phone bezels or sticker overlays into a vertical frame, this skill stages **four signature product micro-interactions** directly on an uncluttered studio cyclorama—relying on bold scale contrast, soft multi-layer elevation shadows, and crisp rhythmic hard cuts to establish modern software craft inside 12 seconds.

**Use When:**
- Launching SaaS tools, AI apps, developer platforms, asset vaults, or mobile productivity apps in 9:16 feeds.
- Creating high-retention 3-second ad hooks or loopable mobile landing-page hero videos.

**Out of Scope:**
- Wide desktop BI tables, dense multi-panel recordings, or 30s+ narrated tutorials.
- Keep copy disciplined inside each shot (`<= 5` nav items, `<= 3` popover actions, short punchy labels).

---

## 2. Brief & Parameter Contract (`CONFIG`)

Create a lightweight JSON override file (for example `app-config.json`) to swap all brand text, metrics, nav items, and color presets:

| Field (`CONFIG`) | Type | Default Example | Constraints & Notes |
|---|---|---|---|
| `brandName` | `string` | `"VOLTIX"` | Primary wordmark (recommended 3–10 characters) |
| `taglineLead` | `string` | `"Every signal,"` | Two-tone outro tagline first clause (high-contrast ink) |
| `taglineTail` | `string` | `" in one place."` | Two-tone outro tagline second clause (muted ink) |
| `palette` | `string` | `"cobalt-studio"` | Built-in presets: `cobalt-studio` · `tangerine-paper` · `obsidian-volt` (or `customColors`) |
| `cardTitle` | `string` | `"Quick access"` | Shot 2 floating access card heading |
| `typedHandle` | `string` | `"studio@voltix.io"` | Text typed deterministically during the `1.38x` macro camera push-in |
| `cardButton` | `string` | `"Continue"` | Full-width accent button label on Shot 2 card |
| `metricLabel` | `string` | `"Assets in your vault"` | Small eyebrow label above the oversized Shot 3 counter |
| `metricTarget` | `number` | `14820` | Target numeric value (auto-formatted with thousands separators) |
| `navItems` | `string[]` | 5 short labels | Shot 4 vertical navigation stack paired with `navActiveIndex` (default `2`) |
| `ctaLabel` | `string` | `"+ Create"` | Shot 5 centered pill button clicked by the vector cursor |
| `popoverItems` | `string[]` | 3 action items | Dropdown menu items cascading out after cursor click |

---

## 3. Visual Design System

Full tokens ship in [references/design-tokens.json](references/design-tokens.json).

### Built-In Original Studio Palettes
1. **`cobalt-studio` *(default)***: Porcelain studio canvas `#F6F7FA`, pure-white cards `#FFFFFF`, obsidian ink `#12131A`, electric cobalt accent `#4B3DF5`, soft lavender active pill `#EAE8FF`. Clean flagship software aesthetic.
2. **`tangerine-paper`**: Warm art-paper canvas `#FBF8F3`, crisp white cards `#FFFFFF`, espresso ink `#181412`, signal tangerine `#EC5524`, pale apricot highlight `#FCEAE3`. Ideal for creative tools and consumer brands.
3. **`obsidian-volt`**: Deep carbon `#0D1017`, elevated slate `#171B26`, snow ink `#F5F7FB`, electric volt `#C7F33C`. Ideal for dark-mode dev tools, audio engines, and hardware ecosystems.

### 9:16 Social Safe-Zone & Material Discipline
- **Feed Overlay Safe Zone**: Every card, counter, nav stack, and CTA lives inside the central golden band (`18% – 76%` vertical height, `>= 8%` horizontal margin) so Reels/TikTok/Shorts captions and right-rail icons never cover key copy.
- **Layered Soft Elevation**: Outer card radius `28px`, input radius `14px`, button radius `16px`, paired with wide low-opacity studio shadows (`blur 56px, offsetY 22px`)—zero harsh dark outlines.
- **Offline System Typography**: Zero network font dependencies; tabular numeral spacing keeps high-speed counters locked on center.

---

## 4. Shot Grammar & 12s Timeline (128 BPM)

Full 6-shot choreography specs ship in [references/shot-grammar.md](references/shot-grammar.md):

| Timecode | Shot Code | Rhythm Role | Visual Action |
|---|---|---|---|
| `0.00s – 1.40s` | `EMBLEM_PULSE` | Frame-0 Poster Hook | Layered geometric emblem + bold brand wordmark locked dead-center |
| `1.40s – 3.70s` | `CARD_PUSH_TYPE` | Macro Interaction | Floating access card springs in, then camera pushes to `1.38x` during live deterministic typing |
| `3.70s – 5.45s` | `METRIC_SNAP` | Scale Proof Peak | Oversized `156px` counter accelerates and snaps cleanly onto `14,820` |
| `5.45s – 7.80s` | `NAV_ALIGN_LOCK` | Structural Groove | 5 staggered nav items glide onto a crisp left axis; soft accent pill wraps the active item |
| `7.80s – 10.20s` | `CURSOR_POPOVER` | Tactile Peak | Curved vector cursor clicks `+ Create`; dropdown popover springs open with 3 staggered actions |
| `10.20s – 12.00s` | `OUTRO_LOCKUP` | Seamless Loop Close | Matching geometric emblem returns with two-tone tagline, looping seamlessly back to `0.00s` |

---

## 5. Audio & SFX Cue Sheet (Optional Post-Mix)

Pair with **minimal tactile foley over a clean `128 BPM` plucked synth/marimba groove**:
- `0.00s`: Soft ascending triad startup chime.
- `1.45s`: Airy card spring pop.
- `2.15s – 3.15s`: Subtle soft mechanical keystrokes synced to character reveals.
- `3.70s – 4.75s`: Rapid mechanical odometer tick resolving in a crisp single bell at `4.75s`.
- `5.55s – 6.45s`: Five light sliding ticks as nav rows align + gentle tactile snap on pill lock.
- `8.65s`: Crisp mouse click + soft pneumatic popover unfurl.
- `10.25s`: Bright resolving chord tailing cleanly into `0.00s` loop replay.

---

## 6. Deterministic Local Preview & 1080×1920 MP4 Render Workflow

This skill is **100% self-contained offline**—[references/starter-template.html](references/starter-template.html), [scripts/render_video.mjs](scripts/render_video.mjs) (zero-Python Node 22+ & Chrome CDP), and [scripts/render_video.py](scripts/render_video.py) (Python Playwright + Chrome fallback) ship directly inside this directory:

```bash
# 0. Preflight check (verifies browser + FFmpeg and prints exact 1-line fixes if needed)
node scripts/render_video.mjs --check-env
# (or Python: python3 scripts/render_video.py --check-env)

# 1. Generate a 6-frame 9:16 visual QA contact sheet (~3s)
node scripts/render_video.mjs \
  references/starter-template.html \
  --qa-sheet out/qa_vertical_velocity.png

# 2. Customize via JSON and render native 1080x1920 MP4
node scripts/render_video.mjs \
  references/starter-template.html \
  --config app-config.json \
  --out out/vertical_9x16.mp4
```

*(Prefer Python? Replace `node scripts/render_video.mjs` with `python3 scripts/render_video.py` — core rendering, `--config`, `--qa-sheet`, `--stills-dir`, and `--pass` flags are identical; note that `--flicker-audit` is exclusive to `scripts/render_video.mjs`. Local MP4 exports are **silent visual masters by default** so you can drop platform music in TikTok/Reels/Shorts without copyright issues; use Section 5's cue sheet if mixing custom audio. You can also open `references/starter-template.html` directly in a browser to preview and scrub frames live.)*

---

## 7. Visual QA & Anti-Slop Checklist

Inspect `out/qa_vertical_velocity.png` before publishing:

- [ ] **Native `1080×1920` Sharpness**: Crisp vector typography, cursor edges, and rounded cards with zero scaling artifacts.
- [ ] **Frame-0 Feed Hook**: At `t = 0.0s`, full brand mark + bold wordmark are already legible (zero black or empty opener).
- [ ] **Zero Crop During Macro Push-In**: At `1.38x` zoom in Shot 2, the typed handle and primary button stay cleanly readable inside the frame.
- [ ] **Exact Nav Axis Alignment**: Once Shot 4 settles, all 5 labels share an exact left vertical edge with balanced pill padding.
- [ ] **Deterministic Clean Output**: Interactive scrubber UI is hidden automatically in headless mode, zero console errors, pixel-identical re-renders.
- [ ] **Safe Customization Discipline (Important for Text-Only Agents)**: Prefer customizing via `--config app-config.json` before rewriting `starter-template.html` from scratch; if you add extra DOM lines or QA labels, keep `>= 12px` spacing from primary buttons and never stamp badges over HUD corners. Generate `--qa-sheet` first (~3–5s) before exporting full 360-frame 1080×1920 MP4.
