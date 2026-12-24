---
name: short-drama-hook-rewriter
description: Rewrite flat vertical short-drama openings into high-retention 3-second visual hooks, sharpen dialogue subtext, and engineer episode-ending cliffhangers with zero generation spend.
---

# Short Drama 3s Hook & Twist Doctor (短剧前3秒钩子与反转医生)

Sharpen vertical `9:16` short-drama scripts before generating a single frame so the first 3 seconds arrest scrolling and the final 3 seconds compel the next episode.

## 1. Execution & Cost Boundary

- **Boundary**: `plan-only` (**zero generation cost**).
- Operates purely on text/script content (and optional read-only `opentv_get_canvas` / `opentv_get_node` inspection). Never triggers paid media generation.

## 2. Retention Engineering Rules

1. **Cold-Open Conflict (0–3s, `rhythm-hook-3s`)**:
   - Cut exposition ("three years ago..."). Start *in media res* on a high-stakes visual contradiction + one razor-sharp opening line (<= 14 Chinese chars / <= 9 English words).
2. **Escalation Every 5–8 Seconds**:
   - Every 5s video slot must flip status, reveal a prop/clue, or raise emotional stakes. Eliminate filler walking/waiting shots.
3. **Speakable, Lip-Sync-Friendly Dialogue**:
   - Keep lines crisp and rhythmic for `google/gemini-2.5-flash-tts` or `alibaba/qwen-audio-3.1-tts-flash/text-to-speech`; flag exact close-up beats suited for `veed/lipsync`.
4. **Cliffhanger Exit Beat**:
   - End the episode mid-revelation (door swinging open, masked face turning, phone message flashing) paired with a tight `cam-dolly-in-closeup` hold.

## 3. Deliverable Contract

Always provide:
1. **Diagnosis**: Why the current opening loses viewers in seconds 0–3.
2. **3 Hook Variants** (Suspense Reveal / Status Reversal / Emotional Confrontation) each with Opening Visual + Spoken Line + SFX Cue.
3. **Polished 4–6 Shot Beat Sheet** preserving all mandatory plot points and character names, ready to hand to `/short-drama` or `/storyboard-script`.
