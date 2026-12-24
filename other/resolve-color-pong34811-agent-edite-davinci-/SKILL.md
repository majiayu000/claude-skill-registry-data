---
name: resolve-color
description: Color grading and look work in the DaVinci Resolve MCP. Apply when grading, correcting, matching shots, developing looks, or applying LUTs, CDLs, DRX grades, or copied grades in a running Resolve project. Routes to the current color tools and project craft guidance.
version: 0.3.1
author: Warit (pong34811), Hermes Agent
license: MIT
platforms: [windows]
metadata:
  hermes:
    tags: [Color, Grade, LUT, Resolve]
---

# Resolve Color / Grade

Bridges color *craft* to this repo's *tools*. This skill does not duplicate the

manuals — it tells you which one to open and the rules that always apply.

- **Craft / taste** — `docs/guides/color-decision-guide.md` (project-owned color

  guidance and API boundaries). The global `colorist` / `colorist-assistant`

  skills add colorist philosophy; use them for *how to see*, not tool mechanics.

- **Live tool mechanics** — `docs/kernels/color-grade-kernel.md` (the

  `timeline_item_color` boundary layer).

## Live Resolve route

Use `timeline_item_color`, `graph`, `gallery_stills`, and `color_group` for supported grade actions. Inspect the attached schema and build gates before offering a change.

## What this build cannot do (check before you offer it)

The scripting API changes per **patch** release, so "Resolve 21" is not a usable

label. Read `resolve_control get_version` → `build.unavailable_on_this_build`

before offering a gated surface; `check_version_support` asks about one named

symbol. Gated in *this* domain:

| Surface | Needs | If absent |
|---|---|---|
| `TimelineItem.ResetAllNodeColors` | 20.2 | Clear node colors one at a time via the `graph` node-color setter, or leave them |

An empty `unavailable_on_this_build` means **nothing recorded is missing**, not

that everything exists — most of the API has never been version-bisected. A

symbol with no gate returns `unknown`, which means probe it. Probe with

`name in dir(obj)`, never bare `hasattr`: on a Resolve object `hasattr` returns

`True` for every name, real or invented, so it can only say yes.

If a requested grade action is absent from the live schema, report the gap and check `scripts/INDEX.md` before proposing a separate script. Do not assume an offline fallback.

## The frame-first rule (non-negotiable — see AGENTS.md)

Before applying any grade, look, shot match, LUT, CDL, DRX, or copied grade to a

real timeline, **inspect representative Resolve-rendered frames** (thumbnails,

contact sheets, Gallery stills, marker frames, or a scratch-only visual report).

Compare bypass/current/after at matched timecodes when the API allows, and

restore the prior version/node state after any temporary bypass. Never grade

from metadata, graph availability, or a style label alone unless the user

explicitly asks for a blind/global pass. Preserve a recoverable grade version and

report which frames informed the change. Frames extracted for offline compute go

to scratch/analysis locations only — **never touch source media** (AGENTS.md).

## Did the grade damage the image? (`media_analysis assess_grade`)

A readback shows that Resolve applied the grade. This asks *is the result any
good* — a grade can land perfectly and still be flat, milky, crunchy or

banded.

    media_analysis(action='assess_grade', params={

      source_path, graded_path | lut_path, time_seconds, working_space })

Deterministic numpy on a decoded frame of the **real** result (a rendered file,

or the source pushed through the LUT by ffmpeg) — never a simulated transform,

because LUT interpolation and encode rounding are where banding is introduced.

Returns `acceptable`, `flags` (each with a remedy), the raw measurements, and a

`grade_shift_delta_e2000` magnitude.

- Flags: `flat`, `milky`, `washed_out`, `noisy`, `clipped`, `posterized`,

  `banding`. **Read them and reject your own grade** rather than shipping the

  first look that rendered.

- **Display-referred only.** ACEScct / S-Log3 / LogC are *refused*, not

  converted — the right transform depends on camera and project colour

  management, which a frame cannot tell you. Convert first, then re-run.

- `vision` in the result says whether a paid second opinion is warranted.

  Content-dependent flags (`banding` on a real sky gradient, a deliberate

  `washed_out`) escalate; unambiguous damage does not. A clean grade costs zero

  tokens.

`media_analysis grade_loop` retries a look LUT at lower strength until every sampled
frame clears, or returns `needs_human`. It does not touch the project; see
`docs/guides/color-decision-guide.md`.

## Live tool gotchas

- **Apply targeting.** `safe_apply_drx` defaults to video track 1 / item 0 —

  **always pass `track_type`/`track_index`/`item_index` explicitly**, and grab a

  still/`.drx` backup first (it does not snapshot). `ApplyGradeFromDRX` *replaces*

  the graph — no append mode.

- **Guards are load-bearing.** Read a "refused" result and the current MCP schema before retrying; check exact value ranges, build support and missing inputs.

## Tool selection (MCP first)

Before any script, check the davinci-resolve MCP catalog; write a Resolve Python scripting-API script only after a stated `MCP-GAP:` line shows the MCP lacks the tool/action. Follow `AGENTS.md` "Tool selection" and run `python scripts/resolve_preflight.py --need <tool[.action]>`.
