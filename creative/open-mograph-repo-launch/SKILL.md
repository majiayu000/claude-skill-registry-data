---
name: open-mograph-repo-launch
description: >-
  Use when planning or making factual launch trailers and README GIFs for repositories, CLIs, developer tools and SaaS products with open-mograph.
license: MIT
compatibility: Remotion 4+, Node.js 22+, open-mograph
---

# `open-mograph-repo-launch` — SaaS & GitHub Launch Trailers

Start with the [designer workflow](../open-mograph/references/designer-workflow.md) and [capability matrix](../open-mograph/references/capability-matrix.md); route existing AEP edits and inspection to the core skill rather than rebuilding the project. Before scaffolding new creative work, [refine the brief and choose a direction](../open-mograph/references/creative-direction.md). Keep exact copy, brand and exclusions. Resolve blockers, then give the working prompt and assumptions. Compare different concepts where open. Justify type, color, movement and sound from the subject.

Create crisp 15–30 second product trailers (`1280×720` or `1920×1080` at `60 fps`) grounded 100% in the target codebase, ending with an infinite-loop `< 8 MB` README preview GIF.

Follow [motion direction](../open-mograph/references/motion-direction.md). Use `--template blank` for original work. The named starter below is a [premium morph](../open-mograph/references/premium-morph.md) example. Choose that treatment only if it helps explain the action. Preserve audio constraints.

## Non-Negotiable Grounding & Craft Rules
1. **Zero Hallucinated Claims:** Before writing `storyboard.json`, read `README.md`, `package.json`, and real test output. Every CLI command, count, benchmark, and feature pill shown on screen MUST match an observed file or test output in the target repository.
2. **Craft.** Follow the [core skill](../open-mograph/SKILL.md) and [software blueprint](../open-mograph/references/styles/06-saas-repo-launch.md). Keep the evidence legible. Bundle fonts and check the terminal at final size.
3. **1-of-1 Scene Rule:** Never repeat the same UI mockup card across acts.

## Example four-act workflow
1. **Scaffold & Beat Setup:**
   ```bash
   npx open-mograph init ./launch-video --template repo-launch
   # Replace demo content and record direction before validating the new board.
   npx open-mograph validate-storyboard ./launch-video/storyboard.json --require-direction
   ```
2. **One possible four-act structure.** Adapt the framing and pacing to the selected idea.
   - **Act 1:** Show the problem in the product’s own language and carry one shape into the solution.
   - **Act 2:** Oblique 3D glass terminal macro (`rx: 8°, ry: -14°, <GlossyFloor />`) typing real install/run command via `<CursorTypewriter>` -> locked optical zoom dive into terminal output.
   - **Act 3:** Interactive live product card (`<KineticChart>` or animated API/UI flow with moving cursor) + elevated `<Layer3D z={48}>` callout.
   - **Act 4:** Verified `<AnimatedCounter>` stats + `<TurbulentReveal>` wordmark (match Frame 0 <-> Final Frame dot for infinite README GIF loops).
3. **Pre-Flight, SFX Render, Benchmark & README GIF:**
   ```bash
   npx open-mograph preflight src/index.ts MainComp storyboard.json
   # Include audio and SFX paths only for requested tracks.
   npx open-mograph render src/index.ts MainComp out/launch.mp4 --gl=auto --chunks=auto --sfx src/sfx-cues.json
   npx open-mograph benchmark out/launch.mp4 --strict
   npx open-mograph gif out/launch.mp4 assets/launch-preview.gif --width 800 --fps 20 --max-mb 8
   ```
   Embed cleanly into the target repo's `README.md` only after inspecting `sheet_2fps.png` and `launch.mp4`.
