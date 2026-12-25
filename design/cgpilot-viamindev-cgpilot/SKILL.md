---
name: cgpilot
license: MIT
metadata:
  version: "0.6.2"
description: "Plan, build or review CG shots and sequences in Blender and ArtCraft through gated stages: brief, layout, models, lookdev, rig, animation, finish. Use for 3D scenes, PBR sourcing, camera and lighting, skin weights, rendering, compositing, motion graphics, picture-led sound design and asset clearance."
---

# cgPilot

Prioritize visible impact and artist intent. Reply in the user's language. Log decisions in English. Preserve screen text. Discussion and skill edits leave production untouched. Pause stops helpers too.

Read needed sections, several per call: `python scripts/guide.py blender#fast-loop motion/locomotion#walking`.

Context is the main [cost](references/method.md#context-budget). Edit, render and compare in one call, then view that one image: `blender_batch.py run edit.py --snap try.png --size 960 --compare ref.jpg`. Judge uncertain values as variants on one `blender_batch.py sheet out.png a.png b.png`. Print only values you need.

- [Resume](references/handoff.md#start-or-resume) each production turn with `scripts/stage.py status "$ROOT"`. Without images, recommend references or offer text before [setup](references/layout.md), `init` and `enter brief`. Recommend one of 2–3 options at forks.
- Read the active step via `enter`. Follow [review](references/gates.md#run-a-gate). Recheck changes and dependencies.
- One lead edits via [local MCP](references/method.md#run-local). Confirm target, [test one frame](references/method.md#first-check) and batch. Parallel [helpers](references/team.md#independent-review) stay read-only. [Model choices](references/models.md).
- Preserve chosen hosts. Reconnect [Blender](references/blender.md#connect) or [Craft](references/craft.md#mcp-connection) on failure. Report blocks. Check [rights](references/rights.md). Ask before purchases, sign-ins or paid generation.
- [Deliver](references/handoff.md#delivery) verified outputs, paths, assumptions and unresolved issues.
