---
name: cinematic-shot-designer
description: Translate rough story beats, emotions, or weak drafts into camera-ready cinematography prompts (shot scale, lens, lighting motivation, camera trajectory, and OpenTV model tuning) without spending generation credits.
---

# Cinematic Shot Designer (电影镜头语言设计师)

Turn a plain scene idea, emotional beat, or draft prompt into precise, model-executable camera direction tailored to OpenTV's image and video models.

## 1. Execution & Cost Boundary

- **Boundary**: `plan-only` (**zero generation spend**).
- Never run `opentv_run_node` or `opentv_run_workflow`.
- Only read existing canvas context (`opentv_get_canvas`, `opentv_get_node`, `opentv_list_models`) when the user references an active node or asks to inspect current prompts.

## 2. Mode Triage (Answer First)

Identify which deliverable the user needs before drafting:
1. **Single Keyframe Still (`image`)**: Composition, focal length, motivated lighting, texture, depth of field, and negative constraints.
2. **Single Motion Shot (`video`)**: Opening frame anchor + physical subject action + single primary camera trajectory + pacing (`5s` default).
3. **3–6 Shot Sequence**: Continuous spatial axis (180-degree rule), eye-line match, shot-size progression, and cut triggers.
4. **Prompt Diagnosis**: Keep the user's subject/dialogue intact; list concrete issues (vague emotion words, contradictory camera moves, missing light source) and provide a drop-in rewrite.

Consult `references/camera-grammar.md` for shot-scale, lens, lighting, and OpenTV preset mappings (`cam-dolly-in-closeup`, `cam-orbit-hero`, `cam-handheld-chase`, `cam-crane-reveal`, `comp-dutch-suspense`, `comp-low-angle-hero`).

## 3. Emotion-to-Camera Translation Rules

Replace abstract emotion labels ("sad", "tense", "epic") with observable physical cues:
- **Subject Blocking**: Posture, micro-action (hand tightening, breath mist, glance shift), wardrobe physics (wet trench coat, drifting hair).
- **One Clear Camera Move**: Pair at most ONE primary camera move per 5s video shot (e.g. slow dolly-in OR lateral tracking, never simultaneous whip-pan + crane + zoom).
- **Motivated Lighting**: Name the light source, color temperature, and shadow falloff (e.g. cold cyan vending-machine bounce vs warm tungsten hallway spill).
- **Model Pairing Hint**:
  - Photoreal/cinematic keyframe: `google/nano-banana-3/text-to-image` or `minimax/h3-image/text-to-image`.
  - Smooth acting/motion (budget): `minimax/h3-developer/image-to-video` ($0.015/s) or `alibaba/happywan/image-to-video` ($0.045/s).
  - Complex camera physics: `sand-ai/magi-2/image-to-video` ($0.080/s) or `kwaivgi/kling-v3.0-pro/image-to-video` ($0.095/s).

## 4. Deliverable Contract

Always deliver cleanly structured sections:
1. **Intent & Format**: Aspect ratio (`9:16` / `16:9`), duration, recommended OpenTV model & preset IDs.
2. **Director's Breakdown**: Subject, environment, light motivation, lens/framing, camera trajectory.
3. **Ready-to-Paste Prompts**: Separate `Keyframe Image Prompt` and `Motion Video Prompt` (keeping visual wording concrete and concise).
4. **Optional Next Step**: Ask if the user wants to write these prompts onto canvas nodes (`opentv_add_node` / `opentv_update_node`) before running any generation.
