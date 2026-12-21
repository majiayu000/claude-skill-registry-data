---
name: lvb
description: Local Video Blueprint (one-line Korean/text prompt -> consistent starting image -> short local image-to-video clip) powered by Lainholic/lvb, ComfyUI, WD Tagger, and local LLMs. Use when setting up or running a local image-to-video generation pipeline adapted to the user's GPU VRAM and models.
---

# lvb (Local Video Blueprint Skill)

A lightweight agent skill wrapper for [**Lainholic/lvb**](https://github.com/Lainholic/lvb) — a 4-stage local image-to-video pipeline that turns a single prompt into a consistent starting frame first and then animates that frame into a short video using ComfyUI and local models.

## Companion Repository
- **Repository**: https://github.com/Lainholic/lvb
- **Agent Setup Spec**: `AGENT_SETUP.md` inside the repository.

## 4-Stage Pipeline
1. **Image Prompting**: Local LLM converts the user's one-line idea into an English image prompt (`prompts/image_instruction.txt`).
2. **Start Frame Generation**: ComfyUI generates the starting image (`workflows/image_workflow_api.json`).
3. **Auto-Tagging & Motion Prompting**: WD ViT Tagger v3 (`tagger/tag.py`, CPU ONNX) reads the generated image and the local LLM drafts a matching motion prompt (`prompts/video_instruction.txt`).
4. **Image-to-Video Generation**: ComfyUI runs an I2V workflow (e.g., Wan 2.2 GGUF) using the stage-2 image as the first frame so visual style stays consistent.

## Workflow (Agent Procedure)
- Inspect the user's GPU VRAM, system RAM, existing ComfyUI installation, and locally installed checkpoints/LoRAs/video models before recommending a stack.
- Follow `AGENT_SETUP.md` to configure `config.json` and adapt workflow JSONs to the user's chosen models rather than forcing hardcoded filenames.
- Run via `python make_video.py "<prompt>"` (CLI) or `launcher.pyw` (Windows GUI).

## Honest Limitations & Verification Checklist
- **Known limits**: 8 GB VRAM GPUs require quantized GGUF video models and short clip lengths (typically 41–65 frames) to avoid OOM; generation takes several minutes per clip.
- **Required output summary**: Always report (1) detected GPU/VRAM and selected image/video models, (2) verified ComfyUI endpoints and config paths, and (3) output clip path or any skipped setup steps.
