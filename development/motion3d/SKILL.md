---
name: motion3d
description: "Master router for Motion3D v3.3 (Taxonomy v2.1 + WebGPU/TSL + AI-Video Tri-Delivery): dispatches 8 MIT 3D craft & pipeline skills (WebGL2/WebGPU 60fps v3.1, Tri-Delivery Cinema v3.2 --pass beauty|clay|depth|normal & --flicker-audit, TSL Shaders v3.1, AI-GLB-to-WebGPU v3.1 .bake, Neural Cloth Physics, DESIGN.md, Taste 100 Audit, Image-to-3D), 26 @motion3d Shadcn blocks (12 free works + 14 free TSL blocks), unified /studio/ (/studio/?mode=ai) + 11 free browser 3D tools, 32 open watermark-free live previews (?clean=1), and 417+ live catalog assets (108 3D works + 309 video skills) via motion3d-mcp@2.3.2 (12 tools + 6 CLI commands). Use when building 3D websites, WebGPU/TSL shaders, AI GLB heroes, cloth physics, 3D camera reference videos, or deterministic 4K/1080p launch videos; not for raw camera footage editing."
license: MIT
metadata:
  author: Motion3D
  version: "3.3.0"
  taxonomy_version: "2.1.0"
  homepage: "https://motion3d.dev"
  mcp_server: "motion3d-mcp@2.3.2"
---

# Motion3D v3.3 — Master 3D Web, WebGPU/TSL & Tri-Delivery Cinema Router

> **Self-Contained Router (`8` MIT Craft/Pipeline Skills · `26` Free `@motion3d` Shadcn Blocks · `11` Free Browser 3D Tools + `/studio/?mode=ai` · `32` Open Watermark-Free Previews · `417+` Live Catalog Assets via `motion3d-mcp@2.3.2` · 12 Tools)**
> Routes interactive 3D/WebGPU/WebGL2 web builds, AI-3D GLB optimization + `.bake` radiosity, neural cloth physics, AI-video 3D camera pre-vis, and deterministic 4K/1080p HTML-to-MP4 videos to the cleanest verified asset — starting with **12 self-contained offline MIT skills** in this repo (router + 3 starters + **8 MIT Craft & Pipeline Skills**), **26 free `@motion3d` Shadcn blocks** (`12` free 3D works + `14` free TSL studio blocks), and unified **`/studio/`** (`/studio/?mode=ai`) + **11 zero-login browser 3D tools**, then querying all **`417+` verified live catalog assets** (`108` 3D works + `309` Visual Video Skills) + **18 ComfyUI camera scripts** via **`motion3d-mcp@2.3.2` (12 tools)**.
> *中文触发提示：Motion3D v3.3 总调度（Taxonomy v2.1）——覆盖 8 套 MIT 3D 工程与 WebGPU/TSL 流水线技能（含 `threejs-dual-cinema` v3.2 一码三端交付 `--pass beauty|clay|depth|normal` & `--flicker-audit`、`threejs-60fps-craft` v3.1 `GPUTierDetector`、TSL 节点着色器 v3.1、AI GLB 压缩 + `.bake` v3.1、神经布料物理等）、26 个免费 `@motion3d` Shadcn 区块（12 套免费 3D 作品 + 14 套免费 TSL 区块）、统一工作台 `/zh/studio/`（含两步 AI 接入 `/zh/studio/?mode=ai`）+ 11 款零登录在线 3D 工具、32 套无水印全屏预览（`?clean=1`），以及经 `motion3d-mcp@2.3.2`（12 大工具 + 6 条 CLI 命令）实时检索的 417+ 套全库资产（108 套 3D 作品 + 309 套视频技能）。*

---

## Step 0 — First-Run "60-Second Wow" Onboarding (For New Users)

Trigger this fast path whenever the user just installed Motion3D and asks an open exploratory question — such as *"怎么用 / 刚装好 / 测试一下 / 演示个效果看看 / 试试看 / hello world / demo / what can motion3d do / how do I use this?"*:

1. **Never respond with a dry wall of taxonomy tables or 417 slugs.** Your goal is to let the user **see a real 60fps 3D visual or 6-frame storyboard within 60 seconds** using zero API key.
2. **Offer our 4 most visually jaw-dropping free MIT experiences** (in the user's language, plain non-technical wording):
   - **Option 1 (30s · 3D Crystal Website Hero)**: Install the flagship dark 3D crystal hero `stratum-echo` into `./motion3d-demo` (or add via Shadcn `npx shadcn@latest add https://motion3d.dev/r/stratum-echo.json`), optionally swap in their product name, and give the 1-line local HTTP preview command (`node scripts/motion3d_cli.mjs preview ./motion3d-demo` or `npx serve ./motion3d-demo`, reminding them **not** to double-click `index.html`).
   - **Option 2 (15s · Dual-Output 4K Cinema + Interactive Hero)**: Open bundled `threejs-dual-cinema` (`references/dual-cinema-starter.html`) or render a 6-frame QA sheet (`render-4k-mp4.mjs --qa-sheet out/qa.png`) — one codebase outputs BOTH a 4K/1080p 60fps MP4 trailer (`max_diff === 0`) AND a live "Take Control" 3D hero!
   - **Option 3 (15s · 3D Hardware Exploded Cutaway Film)**: Install the free 16:9 3D jet-turbine cutaway skill `turbine-cutaway-exploded-view` and render `./out/demo_qa.png` (~7s) before exporting 1080p MP4.
   - **Option 4 (15s · WebGPU TSL / Neural Silk Cloth / AI GLB Optimizer)**: Launch `webgpu-tsl-blocks` (Liquid Glass, Fast GTAO, Selective Bloom), `neural-cloth-physics` (60fps silk drape with NeDO WGSL + XPBD fallback), or `ai-glb-to-webgpu` (compress 40MB Tripo/Meshy GLBs to `~1.0 MB`).
3. **If the user says "just show me the coolest one right now" / "随便演示一个最帅的看看"**: Do **not** ask follow-up questions first — immediately install `turbine-cutaway-exploded-view` (or run `threejs-dual-cinema` / `stratum-echo` if they asked for a website) and render `./out/demo_qa.png` (~7s), show the real generated preview right away, and then ask: *"Want me to replace the brand & copy with your own product?"*

---

## Step 1 — Classify User Intent Across Taxonomy v2.1 (`5 + 1` Pillars · v3.3 Catalog)

Identify which track and pillar the user needs before recommending or installing anything:

### Track A — 3D / WebGPU / WebGL2 Interactive Web (`work`, `108` live works · `12` Free MIT Works + `14` Free TSL Blocks · `32` Open Watermark-Free Previews)
| Pillar | Route | Live Count | Subcategories |
|---|---|---:|---|
| **Websites** (`websites`) | `https://motion3d.dev/templates/` | **38** | `full-website`, `ecommerce-store` *(incl. free MIT `stride-carbon-runner`)*, `portfolio-studio`, `scroll-film` |
| **Sections** (`sections`) | `https://motion3d.dev/sections/` | **33** | `hero-section`, `scroll-section`, `product-stage`, `interactive-footer` |
| **Components** (`components`) | `https://motion3d.dev/components/` | **16** | `3d-ui`, `micro-interaction`, `navigation-layout`, `data-hud` |
| **Shaders & 3D** (`scenes-shaders`) | `https://motion3d.dev/scenes-shaders/` | **21** | `3d-scene`, `webgl-shader`, `ambient-background`, **14 WebGPU/TSL blocks** |

### Track B — Programmatic Visual Video (`skill`, `309` live skills · `41` Free MIT)
| Pillar | Route | Live Count | Groups & Subcategories |
|---|---|---:|---|
| **Video Skills** (`video-skills`) | `https://motion3d.dev/skills/` | **309** | **`commercial` (208)**: `launch-film`, `ui-demo`, `brand-ident`, `social-short`<br>**`editorial-craft` (101)**: `explainer`, `motion-craft`, `shot-pack` |

### Track C — 8 MIT Craft/Pipeline Skills, Unified `/studio/` & 11 Free Browser 3D Tools (`assets-tools`)
| Shelf | Route | Live Count | Free MIT & Zero-Login Assets |
|---|---|---:|---|
| **MIT 3D Craft & Pipeline Skills** (`agent-skills-other`) | `https://motion3d.dev/assets/agent-skills/` | **8** | `threejs-60fps-craft` *(v3.1 `GPUTierDetector` + 40-point + WebGPU/TSL)* · `threejs-dual-cinema` *(v3.2 Tri-Delivery `--pass beauty\|clay\|depth\|normal` + `--flicker-audit` + `animejs@5`)* · `webgpu-tsl-blocks` *(v3.1 · 14 blocks + `animejs@5`)* · `ai-glb-to-webgpu` *(v3.1 · `.bake`)* · `neural-cloth-physics` *(v3.0)* · `extract-design-md` · `web-taste-100-audit` · `image-to-3d-hero` — all 8 bundled offline under `skills/` |
| **Unified Studio & Free Browser 3D Tools** (`browser-tools`) | `https://motion3d.dev/studio/` · `https://motion3d.dev/tools/` | **11** | [Unified Studio & 2-Step AI Connect](https://motion3d.dev/studio/?mode=ai) · [3D Camera Pre-vis Generator](https://motion3d.dev/tools/3d-camera-previs/) · [4K Cinema Recorder](https://motion3d.dev/tools/4k-cinema-recorder/) · [Neural Cloth Hero Lab](https://motion3d.dev/tools/neural-cloth-hero-lab/) · [3DGS Splat Portal](https://motion3d.dev/tools/3dgs-portal-hero-builder/) · [GLB Viewer & Compressor](https://motion3d.dev/tools/glb-viewer-and-compressor/) · [WebGL Hero Generator](https://motion3d.dev/tools/webgl-hero-generator/) · [3D Showcase Mockup](https://motion3d.dev/tools/3d-showcase-mockup/) · [VFX Flipbook Generator](https://motion3d.dev/tools/vfx-flipbook-generator/) · [3D Product Configurator Builder](https://motion3d.dev/tools/3d-product-configurator-builder/) · [Shopify 3D Embed Generator](https://motion3d.dev/tools/shopify-3d-embed-generator/) · [3D E-Commerce TCO Calculator](https://motion3d.dev/tools/3d-ecommerce-tco-calculator/) |

### Orthogonal Facets (Taxonomy v2.1)
- **8 Pure Business Industries** (web works): `ai-tech`, `saas-fintech`, `ecommerce-dtc`, `luxury-fashion`, `studio-portfolio`, `architecture-travel`, `automotive-hardware`, `culture-food-media`.
- **9 Orthogonal Capabilities** (web works): `3d-object`, `scroll-choreography`, `cursor-physics`, `configurator-cart`, `live-controller`, `audio-reactive`, `webgpu-tsl`, `soft-body-cloth`, `gaussian-splatting`.
- **Renderer** (web works & blocks): `webgpu-tsl` | `webgl2`.
- **Normalized 3-Tier Difficulty** (all works & skills): `beginner`, `intermediate`, `advanced`.
- **Themes** (web works): `dark`, `light`, `editorial-color`.

**Out of Scope:** Do **not** route raw camera footage editing, NLE color grading, audio stem mixing, or backend CRUD scaffolding here — tell the user clearly and handle with standard engineering tools.

---

## Step 2 — Match Bundled Offline Skills & Local Free Index First

Always check the **11 bundled offline sibling skills** and [catalog-index.json](references/catalog-index.json) first before hitting the network.

### Path 2A — Instant Dispatch Across All 8 MIT Craft/Pipeline Skills + 3 Offline Starters (Zero External Calls)

| Need / User Intent | Dispatch Sibling Skill | What Ships Offline |
|---|---|---|
| **One codebase → Interactive Hero + 4K MP4 + AI-Video passes** | [`skills/threejs-dual-cinema`](../threejs-dual-cinema/SKILL.md) *(v3.2)* | `references/dual-cinema-starter.html` (`seek(t)` `max_diff === 0` + Take Control + `--pass beauty\|clay\|depth\|normal`) + `threejs-pass-override.mjs` + `render-4k-mp4.mjs` (`--flicker-audit`) + optional pure-MIT `animejs@^5.0.1` |
| **Three.js r187+ `WebGPURenderer` & TSL shader nodes** | [`skills/webgpu-tsl-blocks`](../webgpu-tsl-blocks/SKILL.md) *(v3.1)* | 14 free MIT `@motion3d/tsl-*` Shadcn blocks (Zone A/B, XeGTAO, 8-Pass Bloom, Softbox Shadow, Newton SSR, TAAU, Motion Blur, Strand Physics, Reaction-Diffusion) + optional `animejs@^5.0.1` + GLSL→TSL cheatsheet + `references/tsl-starter-scene.mjs` |
| **Compress 15–40MB Tripo/Meshy/Hunyuan3D/Rodin GLB → ~1MB + `.bake`** | [`skills/ai-glb-to-webgpu`](../ai-glb-to-webgpu/SKILL.md) *(v3.1)* | `references/optimize-ai-glb.sh` (Meshopt+WebP/KTX2) + rigid-body `.bake` precomputed lighting + `references/webgpu-glb-hero.html` (A–D auditor + 5 light tents) |
| **60fps interactive silk / couture / soft-body cloth hero** | [`skills/neural-cloth-physics`](../neural-cloth-physics/SKILL.md) *(v3.0)* | `references/cloth-dual-solver.js` (NeDO ~26KB FP16 WGSL Compute + `24×24` WebGL2 XPBD fallback) + `cloth-preview.html` + Apache-2.0 NOTICE |
| **60fps WebGL2 & WebGPU/TSL performance/lighting rules** | [`skills/threejs-60fps-craft`](../threejs-60fps-craft/SKILL.md) *(v3.1)* | `GPUTierDetector` 4-tier scaling + 7 WebGL2 laws + WebGPU/TSL payload (`<=220KB gz` vs `464.8KB gz` un-treeshaken `three.webgpu.js + three.tsl.js`), `await renderer.init()` + `compileAsync()`, Compute fallback + **40-point checklist** |
| **Static product image/logo → 2.5D depth-parallax hero** | [`skills/image-to-3d-hero`](../image-to-3d-hero/SKILL.md) | Runnable `references/depth-parallax-hero-template.html` + 4 lighting recipes |
| **Reference URL/screenshot → strict `DESIGN.md` tokens** | [`skills/extract-design-md`](../extract-design-md/SKILL.md) | `references/design-md-template.md` + WCAG extraction rules |
| **100-point Anti-AI-Slop & Mobile 390px overflow audit** | [`skills/web-taste-100-audit`](../web-taste-100-audit/SKILL.md) | `references/100-point-audit-rubric.md` (P0/P1/P2 fixes) |
| **16:9 20s developer-tool & CLI launch MP4** | [`skills/code-diff-devtool-launch`](../code-diff-devtool-launch/SKILL.md) | Offline `starter-template.html` + `render_video.mjs` (preferred) / `render_video.py` |
| **9:16 12s Reels/TikTok/Shorts UI motion sting** | [`skills/vertical-velocity-sting`](../vertical-velocity-sting/SKILL.md) | Offline `starter-template.html` + `render_video.mjs` (preferred) / `render_video.py` |
| **60fps 4-color WebGL2 Bayer ordered-dither fluid shader** | [`skills/dither-tide-shader`](../dither-tide-shader/SKILL.md) | Native React `DitherTideCanvas.tsx` + 8-file vanilla demo |

Shared offline video protocol: [render-protocol.md](references/render-protocol.md), [render_video.mjs](scripts/render_video.mjs) *(preferred zero-Python CLI supporting `--pass` & `--flicker-audit`)*, and [render_video.py](scripts/render_video.py) *(core render/`--qa-sheet`/`--pass`, without `--flicker-audit`)*.

---

## Step 3 — Zero-MCP Shadcn CLI for All 26 Free `@motion3d` Blocks (`12` Works + `14` TSL Blocks)

For React / Next.js / Vite apps with Shadcn (`npx shadcn@latest init`), install any of the **26 free MIT `@motion3d` blocks** directly with zero login and zero API key:

```bash
npx shadcn@latest add https://motion3d.dev/r/<slug>.json
# e.g. npx shadcn@latest add https://motion3d.dev/r/tsl-liquid-glass-card.json
```

- **12 Free 3D / WebGL Works (`12` blocks):** `neural-silk-hero`, `stratum-echo`, `dither-tide`, `halftone-swell`, `pelagic-glass`, `noctis-loom`, `nocturne-veil`, `solaia-louvre`, `cairn-seal`, `maren-desk`, `stride-carbon-runner`, `tactile-3d-dock`.
- **14 Free WebGPU/TSL Shader Blocks (`14` blocks):** `tsl-liquid-glass-card`, `tsl-fast-gtao-stage`, `tsl-chromatic-bloom-hero`, `tsl-curl-fluid-compute`, `tsl-holographic-foil`, `tsl-noise-dissolve`, `tsl-volumetric-godrays`, `tsl-ripple-refraction`, `tsl-softbox-shadow`, `tsl-newton-ssr`, `tsl-taau-upscaler`, `tsl-motion-blur`, `tsl-strand-physics`, `tsl-reaction-diffusion`.
- **Non-Shadcn / static HTML projects:** Prefer `motion3d-mcp@2.3.2` (`list_asset_files` + `read_asset_file` for selective reading, `compose_motion3d_plan`, or Local `install_motion3d_asset` / Remote `get_motion3d_install_package`) or the bundled zero-dependency CLI (`node scripts/motion3d_cli.mjs install <slug> --dir ./my-hero`).

---

## Step 4 — Install Free Assets or Query All `417+` Live Catalog Assets via `motion3d-mcp@2.3.2` (12 Tools)

### Path 4A — Anonymous Zero-Key CLI (Skills-first Agents Without MCP)
```bash
# Search 108 live 3D works or 309 live video skills
node scripts/motion3d_cli.mjs search --type work --pillar sections --free
node scripts/motion3d_cli.mjs search --type skill --aspect 9:16 --free

# Install any free MIT asset directly into a target folder (zero API key)
node scripts/motion3d_cli.mjs install stratum-echo --dir ./my-hero
node scripts/motion3d_cli.mjs install vertical-3d-map-route-reel --dir ./my-video

# Preview locally over HTTP (avoids file:// ES module blank screen)
node scripts/motion3d_cli.mjs preview ./my-hero
```

### Path 4B — Live MCP (`motion3d-mcp@2.3.2` · 12 Composable Tools + 6 CLI Commands)
Connect in 1 line via **`npx motion3d-mcp setup <claude-code|cursor|codex|windsurf|antigravity|cline>`**, **`claude mcp add motion3d -- npx -y motion3d-mcp`**, Remote Streamable HTTP **`https://mcp.motion3d.dev/mcp`**, or the visual 2-step **AI Connect** wizard at **`https://motion3d.dev/studio/?mode=ai`**.
**6 MCP CLI subcommands:** `setup`, `login [--device]`, `activate <m3d_token>` (saves `0600` to `~/.motion3d/config.json`), `status`, `logout`, `verify <dir>`.

#### All 12 Composable Tools in `motion3d-mcp@2.3.2`
| # | Tool | Role |
|---:|---|---|
| 1 | `search_motion3d_works` | Search **108** live 3D works by `query`, `pillar`, `category`, `industry`, `capability` (9 Taxonomy v2.1 facets), `renderer` (`webgpu-tsl` \| `webgl2`), `theme`, `difficulty`, `tier`. |
| 2 | `search_motion3d_skills` | Search **309** live Video Skills (41 free MIT) by `query`, `skill_group`, `category`, `aspect_ratio`, `difficulty`, `access`. |
| 3 | `get_motion3d_asset_detail` | Fetch full metadata, `renderer`, tech stack, palettes, open preview URLs (`?clean=1`), and entitlement for one work or skill. |
| 4 | `list_asset_files` | **Prefer first before full ZIP download:** inspect file trees, module tags (`scene`/`shader`/`tsl`/`motion`/`skill-doc`/`tokens`/`render-script`), and editable brand slots for authorized assets and public MIT packages. |
| 5 | `read_asset_file` | Read bounded line slices (`start_line`/`end_line`) of individual files on demand without pulling an entire ZIP (fail-closed for unauthorized Pro assets). |
| 6 | `compose_motion3d_plan` | Compose 1–6 Motion3D assets into **Next.js App Router, Vite React, Vue 3, or Vanilla HTML** with pinned `three@0.187.0`, SSR/`'use client'`/StrictMode guards, `dispose()`, WebGPU→WebGL2 fallback, and optional pure-MIT `animejs@^5.0.1` clock. |
| 7 | `get_verify_checklist` | Return the 10-second verification checklist + `npx motion3d-mcp verify` command and optionally run static checks on a `code_snippet`. |
| 8 | `install_motion3d_asset` *(Local Stdio)* / `get_motion3d_install_package` *(Remote HTTP)* | Local Stdio extracts the standalone ZIP straight into `target_dir`; Remote HTTP returns a signed 120s ZIP URL + CLI install commands. |
| 9 | `list_motion3d_tools` | List unified `/studio/` (`/studio/?mode=ai`) and all **11** zero-login browser-local 3D tools (`suite`: `all` \| `ecommerce` \| `webgpu-vfx`). |
| 10 | `get_shadcn_tsl_block` | List all **26** `@motion3d` Shadcn blocks (`filter`: `all` \| `tsl` \| `works`) or fetch a single block's CLI command & drop-in TSX source. |
| 11 | `get_camera_previs_script` | Search **18** collision-free cinema camera pre-vis trajectories or generate a runnable **ComfyUI Three.js r180+** script (`clay`/`depth`/`normal`). |
| 12 | `get_account_entitlements` | Read the current account, or pass both `type` and `slug` for an asset decision. No claim or trial is consumed. |

1. **Search Live Catalog:**
   - **Track A (`108` Live 3D Works + TSL Blocks):**
     ```text
     search_motion3d_works(
       query="...",
       pillar="websites" | "sections" | "components" | "scenes-shaders",
       category="full-website" | "ecommerce-store" | "portfolio-studio" | "scroll-film"
              | "hero-section" | "scroll-section" | "product-stage" | "interactive-footer"
              | "3d-ui" | "micro-interaction" | "navigation-layout" | "data-hud"
              | "3d-scene" | "webgl-shader" | "ambient-background",
       industry="ai-tech" | "saas-fintech" | "ecommerce-dtc" | "luxury-fashion"
              | "studio-portfolio" | "architecture-travel" | "automotive-hardware" | "culture-food-media",
       capability="3d-object" | "scroll-choreography" | "cursor-physics"
                | "configurator-cart" | "live-controller" | "audio-reactive"
                | "webgpu-tsl" | "soft-body-cloth" | "gaussian-splatting",
       renderer="webgpu-tsl" | "webgl2",
       tier="all",
       limit=12
     )
     ```
   - **Track B (`309` Live Video Skills):**
     ```text
     search_motion3d_skills(
       query="...",
       skill_group="commercial" | "editorial-craft",
       category="launch-film" | "ui-demo" | "brand-ident" | "social-short"
              | "explainer" | "motion-craft" | "shot-pack",
       aspect_ratio="16:9" | "9:16" | "1:1",
       access="all",
       limit=15
     )
     ```
2. **Present Top 3 Verified Matches (Strict Preview URL Rule):** Show title, pillar/category, tier (`free` / `featured` / `standard`), `difficulty`, `renderer`/tech stack or aspect ratio, and verified canonical URLs:
   - **32 Open Watermark-Free Previews (12 free MIT + 20 flagship Pro):** Use the `clean_preview_url` returned by MCP (`https://motion3d.dev/preview/<slug>/?clean=1`) alongside `https://motion3d.dev/works/<slug>/`.
   - **Remaining 76 Pro Works (`clean_preview_url: null`):** Return ONLY the detail page `https://motion3d.dev/works/<slug>/` — **NEVER** blindly construct `/preview/<slug>/index.html` (edge-gated `HTTP 403`).
   - **Video Skills:** `https://motion3d.dev/skills/<slug>/`.
3. **Inspect On Demand, Compose, Install & Verify:** Prefer `list_asset_files` + `read_asset_file` + `compose_motion3d_plan` for framework integration, or call Local `install_motion3d_asset(slug="<slug>", type="work" | "skill")` (Remote HTTP: `get_motion3d_install_package`), then run `get_verify_checklist` / `npx motion3d-mcp verify <dir>`. Display the returned public action card when delivery is locked.

---

## Account and delivery

Use OAuth 2.1 in supported remote hosts. On Stdio use `npx motion3d-mcp login` or `npx motion3d-mcp login --device`. Read `get_account_entitlements` with no arguments for the plan and trial allowance, or with both `type` and `slug` for the current asset decision. AI Connect turns green after a paired, nonempty `list_motion3d_tools` or `search_motion3d_works` result.

Treat `locked_preview` as preview-only. Show its modules, slots, color swatches and returned actions, via the MCP Apps card or equivalent text. For Pro works offer the returned direct `/buy/work/<slug>/` link at **$7.20 / ¥49.90**. Pro video skills require membership. A signed-in free account may explicitly claim one reviewed Pro work study per Shanghai calendar month. Retry a purchased installation after the entitlement is granted.

Use the commercial releases feed for version and industry discovery. The owner's certificate library records the client's project alias and asset version. Members can share approved rendering output through expiring, revocable private brand review links. [AI Connect](https://motion3d.dev/studio/?mode=ai) · [Versioned releases](https://motion3d.dev/api/v2/releases/whats-new)

## Hard Boundaries & Safety Rules

- **Never fabricate previews or metrics:** Only output URLs, slugs, pillars, categories, and counts returned by [catalog-index.json](references/catalog-index.json), bundled sibling skills, or live `motion3d-mcp@2.3.2` responses. Never synthesize `/preview/<slug>/index.html` for non-whitelisted Pro works (`HTTP 403`).
- **Ask before writing heavy assets into git repos:** Confirm `target_dir` before extracting full 3D bundles or rendered 4K/1080p MP4 videos; recommend `.gitignore` or `./out/` for rendered MP4s.
- **Zero credential leakage:** Never print, log, commit, or echo a user's real `MOTION3D_API_KEY` into files, prompts, or git history.
- **Respect license tiers:** All 12 bundled skills, 26 `@motion3d` free Shadcn blocks, 41 free Video Skills, and 11 browser 3D tools are free under MIT (with Apache-2.0 NOTICE attribution for NeDO patterns inside `neural-cloth-physics`); never attempt to scrape or bypass authorization for Pro catalog packages, and never install commercial `@animatorkit/editor`.
