---
name: opentv-drama-adaptation
description: Use when a user provides a reference short-drama video, URL (Douyin/Bilibili/YouTube/Xiaohongshu/MP4), or story outline and wants OpenTV to break down its dramatic causality chain, characters, conflict relationships, and pacing hooks, propose concrete adaptation directions, and build an editable OpenTV short-drama production workflow (shared SOP for both Agents and one-click adaptation).
---

# OpenTV Short-Drama Adaptation & Production Director (短剧拉片改编与导演规范)

This skill is the **single source of truth** shared by:
- **Canvas / MCP Agents** (via `opentv://skills/drama-adaptation`), and
- **OpenTV One-Click Adaptation Backend** (`server/remake/creative-sop.ts` -> `server/remake/adapt.ts`).

**Core architecture**: Reference adaptation is **not** a separate silo from original short-drama production. It adds one **Breakdown (拉片)** entry step on top of a **shared 4-stage Production SOP (编剧 → 导演 → 制片 → 剪辑审片)**:

```text
Reference Video / URL / Story
  -> [1. 拉片 Breakdown] 提炼戏剧因果链（人物动机、触发动作、反应与结果）
  -> [2. 编剧 Screenwriting] 保核换壳（或尊重用户自由改向），写闭环因果与节奏
  -> [3. 导演 Directing & Previz] 走位、视线、动作反应、正反打、口型防错位与节奏预演
  -> [4. 制片 Producing] 角色/场景统一资产、按模型真实能力动态规划时长与参考输入
  -> [5. 剪辑 & 审片 Editing & Review] 逐镜核查返修、音画同步、配乐与硬字幕成片
```

**Core principle**: We are **adapting dramatic craft, not face-swapping or cloning**. Preserve the *dramatic causality chain, emotional contrast, reaction rhythm, and camera grammar* unless the user explicitly pivots the story direction; replace *characters, setting, dialogue, and visuals* with 100% original assets.

Detailed phase manuals (also loaded automatically by the backend prompt composer):
- [references/breakdown-sop.md](references/breakdown-sop.md) — 拉片拆解 SOP
- [references/screenwriting-sop.md](references/screenwriting-sop.md) — 编剧 SOP（原创与改编共用）
- [references/director-sop.md](references/director-sop.md) — 导演与表演调度 SOP（原创与改编共用）

---

## 1. Phase-by-Phase Creative SOP

### Phase 1: 拉片（Reference Ingest & Dramatic Causality Breakdown）
1. Prefer the unified adaptation MCP tools that share the exact `.adaptations/` source library and 1-to-N runs with the `/remake` UI:
   - **`opentv_adapt_analyze`** (`videoUrl`, `filePath`, `sampleId`, or `storyText`) — automatically runs same-source reuse, long-video episode selection, and breakdown SOP, returning `{ analysis, reused }`.
   - **`opentv_adapt_list_sources`** / **`opentv_adapt_get_source`** — inspect persisted read-only sources and existing 1-to-N adaptation runs.
   - **`opentv_adapt_draft_script`** — create a new adaptation version (`runId`) or fork an existing one (`duplicateFromRunId`) using the shared screenwriting & director SOP.
   - **`opentv_adapt_build_workflow`** — compile a version into a full OpenTV project/canvas with `adaptationMeta` and switch the active MCP project/canvas to it.
   - *(Low-level fallback: `opentv_analyze_reference` remains available when extracting raw shots directly into an already-open canvas project.)*
2. Always inspect actual extracted frames visually (`opendesign:deepseek-v4.1-flash-1214` or host multimodal vision). Never guess plot beats from durations alone.
3. Identify the dramatic structure (see `references/breakdown-sop.md`):
   - Look for motivations, actions and their consequences. Allow single-character scenes and resolved endings.
4. **Strict anti-hallucination rule**: Ground every beat strictly in observed frames, actions, and dialogue. Never replace the observed dramatic core with unrelated cliché props or unmotivated plot tropes absent from the source.
5. Keep characters concise (**up to 5 core characters** driving the causality chain); fold unnamed background crowds into scene atmosphere.
6. Present **3 distinct adaptation directions** whose `keptStructure` explicitly names which causality chain and contrast mechanism is carried over.

### Phase 2: 编剧（Shared Screenwriting SOP — `references/screenwriting-sop.md`）
Follow the 3 short-drama pillars:
- **故事结构**：快速建立矛盾、冲突升级、前后因果严密成立；
- **人物塑造**：清晰目标、动机、阻力与可见的关系变化；
- **剧情节奏**：信息逐拍释放、反差/情绪回报与符合剧情的收束或悬念。

**Causality Preservation vs. User-Directed Pivot**:
- When the user keeps the reference skeleton, **carry the entire causality chain (`人物动机、触发动作、反应与结果`) faithfully into the new world and equivalent trigger action/prop**. Never drop the core turning action mid-script to jump into unrelated stock plot devices.
- When the user explicitly requests a different plot, genre conflict, or twist in `customDirection` (or `useCustomOnly`), **honor the user's free story redirect first**, while keeping the newly invented plot's internal `choices and consequences` chain airtight.
- **Single-scene friendly**: Plan **1–3 scenes** as needed by the drama; never force scene changes when one continuous space carries the full tension better.
- **No rigid duration or character-count caps**: Do **not** hardcode fixed `4–6s` shots or an `18-character` dialogue cap in creative rules. Match dialogue and action density to each shot's planned performance pacing; actual duration bounds are injected dynamically by the production layer according to the selected video model and account capabilities.

### Phase 3: 导演与预演（Shared Directing SOP — `references/director-sop.md`）
Screenwriting decides *what happens*; directing decides *how actors perform and how the camera captures it so it feels like a real drama rather than a slideshow (PPT)*:
1. **Silent-readable continuous performance first**: Design a continuous physical event readable even with sound muted, then cut it into shots. No static standing-in-a-row talking heads or aimless slow-push empty frames.
2. **Six directing elements**: blocking & physical verbs, eyelines & micro-expressions, **visible consequences and well-timed reactions**, shot-size alternation & motivated camera movement, cross-shot continuity (positions, gaze, wardrobe, prop ownership, lighting), and performance-driven shot timing.
3. **`visualPrompt` vs `motionPrompt`**:
   - `visualPrompt`: freezes only the *opening beat right before the action unfolds* (leaves room for motion, no text/subtitles).
   - `motionPrompt`: concrete English action choreography (`initiating gesture -> contact/movement -> witness reaction -> ending state`).
4. **Multi-face lip-sync anti-drift rule**: Whenever 2+ faces are visible in a speaking shot, explicitly direct that **only the speaker's mouth moves while other visible characters keep their mouths closed and react with eyes/body** (or place non-speakers over-the-shoulder / facing away). In silent reaction shots, explicitly keep mouths closed.
5. **Previz before full spend**: Verify causality, pacing, and eyeline flow via storyboard preview / low-cost trial shots before committing full-episode video renders.

### Phase 4: 制片（Shared Asset & Model-Aware Workflow Construction）
Before generating realistic portraits, check the intended video model's portrait restrictions and review the actual inputs on the canvas. A new shot composed from cast and scene images counts as an edit even when its source was an eligible original. Preserve the references and choose a compatible route in automatic mode. Ask before changing explicit choices. Verify one representative planned shot before batching. Stop and recover an unconfirmed order without resubmitting.

1. **Assets first**: Lock character portraits (`role: 'character'`) and scene anchors (`role: 'scene'`) before shot generation; keep `consistencyLock` active so downstream keyframes and shots share identity and lighting.
2. **Model-aware dynamic production**: Always inspect live model capabilities (`opentv_list_models`) for actual `durations`, `max_input_images`, `supportsAudioOutput`, and concurrency limits rather than hardcoding static durations or unsupported inputs.
   - Use only input combinations and native audio modes confirmed by the selected provider. Treat missing limits as unknown.
   - Multi-shot container packing (merging same-scene beats into longer clips) must be validated against the target model's capabilities and never enabled blindly by default.
3. **Canvas workflow layout (`opentv_batch_build_workflow`)**:
   - Column 0: Brief & Relationship Outline + Adapted Script (`scriptShots`).
   - Column 1: Character portraits + Scene anchors.
   - Column 2: Shot keyframes (`shot-k-img`), 9:16 vertical safe-zone aware (bottom clear for subtitles).
   - Column 3: Shot videos (`shot-k-vid`), wired with model-matched duration and audio sync mode.
   - Column 4: Voiceover / BGM stems when needed (`audio` nodes).
   - Column 5: Final editor (`editor` node) with hard-subtitle burning and `.srt` export.

### Phase 5: 剪辑、审片与局部返修（Human-in-the-Loop Iteration）
- **Surgical shot repair**: Review generated shots for continuity (wardrobe, prop ownership, eyeline, lip-sync attribution, pacing). When Shot `#k` fails review, revise and re-run **only** Shot `#k` (`opentv_run_node`), keeping completed shots and locked assets intact (`takeHistory` preserves every take).
- **Series continuation (Episode 2+)**: Reuse the locked project entities (characters, scenes, voices) in a new canvas tab (`opentv_create_canvas`) picking up directly from the previous ending.
