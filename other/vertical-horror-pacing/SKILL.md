---
name: vertical-horror-pacing
description: Plan a vertical rules-thriller from the user's premise, runtime, existing footage, and platform. Time the rule, near-miss, sound dropout, and hard-cut reveal, then hand off to existing OpenTV skills without generating media.
---

# Vertical Horror & Rules-Thriller Pacing (竖屏规则惊悚节奏)

Plan a 20–60 second `9:16` short around one explicit rule and one delayed reveal. This skill is **plan-only**, with **zero generation spend**.

## Execution boundary

Read existing context with `opentv_list_assets`, `opentv_inspect_media`, `opentv_get_canvas`, `opentv_get_node` and `opentv_list_models` when relevant. Without a project, mark named files `unverified`; do not invent media properties.

Never generate, import, stitch or write canvas nodes here. In particular, do not call `opentv_run_node`, `opentv_run_workflow`, `opentv_stitch_video`, `opentv_import_asset`, `opentv_add_node`, `opentv_batch_build_workflow`, `opentv_extract_entities` or `opentv_analyze_reference`. Stop after the plan and hand off only when the user asks for the next step.

## Intake

Collect the premise (verbatim rule, who can break it, one final reveal fact), target seconds, existing footage/audio or explicit `none`, and destination platform. Ask for missing inputs. Do not invent a second rule, creature or backstory. Platform is a delivery label, not a ranking or views promise.

A full clock needs rule, near-miss, delay and reveal. Under 20s, offer a longer runtime or a 3-second opening via `/drama-hook`; over 60s, split into parts ending on a reveal rather than an explanation.

## Suspense clock

| Phase | Picture | Sound motif |
| --- | --- | --- |
| Rule | Readable or audible before anyone tests it | Establish one practical sound |
| Obedience (optional) | Character follows the rule; no hidden threat | Motif stays |
| Near-miss | One physical action starts and stops before completion | Motif stays |
| Delay | Hold; no new picture fact | Motif drops out |
| Reveal | Hard cut; exactly one new fact true on frame 1 | Motif returns altered |

Use matching framing on either side of the reveal. Do not bridge it or the delay with video extension. In-shot timing is prompt intent; node boundaries provide the hard cuts.

Prefer 5s generated slots (normally 3–6s); use measured durations for kept clips. Counted duration must be within 2s of target, excluding alternates and unusable/unverified media. Fit speech at roughly 3.5–4.5 Chinese characters or 2.2–2.8 English words per second, or put the rule on a prop.

First/last-frame generation is for a near-miss or other non-reveal state change with both poses specified. Wire the second image with **`targetHandle: 'last_frame'`**; use this canonical handle in both MCP and built-in Agent handoffs. The reveal stays a hard cut.

## Picture and continuity

Use `comp-vertical-rule-thirds`: subject in the upper two-thirds, bottom 20–25% clear for subtitles, rule prop in the upper third. Keep a larger user-requested caption margin. Mark a kept `16:9` still for `/reframe-prompt` rather than cropping it here.

Choose one camera move or `no move`. A dolly can emphasize the rule or near-miss; keep the reveal still. Use `comp-dutch-suspense` only for an on-screen violation. Preserve rule wording, prop state, practical light, threat side, eyeline, wardrobe and the 180-degree axis. Sound dropout does not imply a lighting change.

Classify inspected assets as `keep` (known duration), `reframe` (wrong aspect), or `blocking` (failed/zero duration). Uninspected files stay `unverified` and do not contribute to the runtime.

## Sound and production handoff

Return a cue sheet with event, shot, `startSec`, prepared duration and motif state. Silence is an explicit interval with no audio event. A continuous BGM bed would defeat a deliberate silent beat.

The editor maps one audio node to a shot only via **`scriptShots[i].audioNodeId`**. Unbound `sfx` tracks align sequentially from shot 1; edge order does not preserve a silence gap. For multiple SFX per shot or deliberate silences, hand off explicit **`opentv_stitch_video` `audioPaths[].startSec`** values or timeline placements. Prepare/trim the clips to their cue durations first: `audioPaths` has no duration field. This skill never performs the stitch. Editor BGM begins at 0, loops and is ducked to 0.25.

Hand off to one existing skill: `/storyboard-script` for idle canvas nodes, `/short-drama` for later generation/stitching, `/drama-hook` for the first 3s, `/shot-designer` for camera prompts, `/reframe-prompt` for reframing, or `/canvas-audit` for wiring review. URL adaptation goes through `opentv://skills/drama-adaptation`. Follow the receiving skill's confirmation rules before writes or spend.

In a later first/last-frame workflow, use two image nodes and the canonical `last_frame` edge. Video nodes carry the planned duration, aspect and preset IDs; bind models only when `opentv_list_models` reports them available. Keep the shot/audio bindings or explicit cue times in the handoff, not just a list of audio edges.

## Deliverable and readiness

Return intake lock, rule card, suspense clock, shot table, sound cue sheet, continuity audit, one handoff and a readiness checklist. Shot rows include in-time, duration, source, camera/presets, picture fact and model/prompt intent. Mark checks pass/fail/waived with reasons:

- Rule precedes the near-miss; delay adds no picture fact; reveal adds exactly one.
- Motif is on, out, then altered; explicit audio times preserve every silent interval.
- Duration matches the target; spoken lines fit; kept media was inspected.
- Continuity and subtitle clearance hold; final-frame wiring uses `last_frame`.
- No generation, import, stitch or node write ran; the handoff names one next skill.

For a table-format sample, model/cost sketch and explicit sound timings, read [the worked 30-second example](references/worked-example.md). Adapt it to the user's premise.
