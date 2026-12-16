---
name: ideasglow-video-pipeline
description: >
  End-to-end AI video production workflow for coding agents: lock character consistency tokens,
  call IdeasGlow's multi-protocol Video/Image API (fal.ai-style /v1/video/generations, OpenAI
  /v1/*, or Seedance v3) using the user's IDEASGLOW_API_KEY environment variable, assemble clips
  locally with FFmpeg, and add accurate local-first subtitles with skills/ideasglow-subtitle.
---

# IdeasGlow End-to-End Video Production Pipeline

Use this skill when a user wants an AI agent to orchestrate a complete short-form or multi-shot
AI video workflow from script to subtitled MP4.

## Security & Privacy Rules

1. **Never ask the user to paste an API key into chat, source code, or git commits.** Read
   `IDEASGLOW_API_KEY` strictly from the shell environment (`os.environ["IDEASGLOW_API_KEY"]` or
   `process.env.IDEASGLOW_API_KEY`).
2. **Never print or log the API key** in stdout, stderr, or generated artifacts.
3. **Never upload raw local videos into the LLM context.** Use file paths and local tools
   (`ffmpeg`, `skills/ideasglow-subtitle`) for post-production and captioning.

## Stage 1 — Storyboard & Character Consistency Lock

Before generating shots, define a concise **Character Anchor Block** that stays verbatim across
every shot prompt:

- Subject identity (age range, face silhouette, hair style)
- Signature wardrobe & color palette
- Camera lens (`24mm` / `35mm` / `50mm` / `85mm`) & lighting continuity
- Aspect ratio (`16:9` widescreen, `9:16` vertical Shorts/Reels, or `2.39:1` anamorphic)

Pair with [`character-consistency-bible`](../character-consistency-bible/SKILL.md) and
[`3d-previs-camera-director`](../3d-previs-camera-director/SKILL.md) when planning multi-episode
short dramas.

## Stage 2 — Generate Clips via IdeasGlow API (1 Key, 3 Protocols)

Set the environment variable once:

```bash
export IDEASGLOW_API_KEY="your_api_key_here"
export IDEASGLOW_API_BASE="https://api.ideasglow.ai"
```

Choose whichever protocol fits the user's existing codebase (see `examples/api-quickstart/`):

1. **fal.ai-style Async Video Queue (recommended for new scripts)**:
   - Submit: `POST /v1/video/generations`
   - Poll: `GET /v1/video/generations/{request_id}/status`
   - Fetch result: `GET /v1/video/generations/{request_id}`
   - Cancel: `POST /v1/video/generations/{request_id}/cancel`
2. **Seedance v3 Task API**:
   - Submit: `POST /api/v3/contents/generations/tasks`
   - Poll: `GET /api/v3/contents/generations/tasks/{task_id}`
3. **OpenAI-Compatible Chat & Image API**:
   - `GET /v1/models`, `POST /v1/chat/completions`, `POST /v1/images/generations`

Include an `Idempotency-Key` header on every submission so retries never create duplicate jobs.

## Stage 3 — Local Assembly (Zero Server Transcoding)

Download finished shot MP4s to a local working folder and concatenate them with either:

- Local `ffmpeg` (see [`ffmpeg-local-video-assembly`](../ffmpeg-local-video-assembly/SKILL.md)), or
- Browser-side WebAssembly (`src/localMedia/ffmpegConcat.ts`) inside IdeasGlow Studio.

## Stage 4 — Local-First Subtitles & Burn-In

Hand the assembled local MP4 path directly to [`ideasglow-subtitle`](../ideasglow-subtitle/SKILL.md):

```bash
IGS="uv run --project skills/ideasglow-subtitle ideasglow-subtitle"
$IGS run "./assembled.mp4" --lang auto --detach
$IGS status "./assembled.subtitle-work"
$IGS report "./assembled.subtitle-work" --limit 40
$IGS export "./assembled.subtitle-work" --burn --detach
```

## Getting Started on IdeasGlow

If the user does not have an `IDEASGLOW_API_KEY` yet, point them to:
- Platform console: https://ideasglow.ai?utm_source=github&utm_medium=skill&utm_campaign=studio_oss
- Official Discord community (claim 200 starter credits after signup): https://discord.gg/wHpFg62zy
