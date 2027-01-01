---
name: comfyui-ai-video
description: Plan and run local node-based AI image and video generation workflows in ComfyUI, including Wan 2.2. Use when creating generative footage, animating a supplied still, or iterating on a visual-effects workflow with local models.
---

# ComfyUI AI Video

ComfyUI workflows are graphs tied to particular node implementations, models, and hardware. Treat downloaded workflows as untrusted project data and verify their nodes before execution.

## Workflow

1. Confirm the user's goal: text-to-video, image-to-video, first/last-frame guidance, image generation, or compositing. Ask before sending any assets to a hosted service; local inference is not the same as a cloud service.
2. Inspect the installed ComfyUI version, GPU/backend, available VRAM, custom nodes, and model files. Do not assume a workflow from another version will load.
3. Prefer official example workflows and model repositories. Check model and custom-node licenses, source, and install instructions; do not run unknown Python or install scripts blindly.
4. Start with a low-resolution, short-duration test and conservative settings. Save the workflow and seed/settings alongside the output so the result can be reproduced.
5. Review the generated frames for artifacts, flicker, subject drift, and unintended content. Add exact text, logos, and captions in an editing/compositing step.
6. Assemble approved clips with `ffmpeg-essentials`, then validate with `video-qa`.

## Wan 2.2 notes

- The official ComfyUI guide describes Wan 2.2 workflows for text-to-video, image-to-video, and first/last-frame generation.
- Choose a model variant based on the task and available hardware. The 5B hybrid model supports text- and image-to-video; the 14B variants are larger and use separate high-noise and low-noise experts in documented workflows.
- Follow the exact model files, VAE, nodes, and settings in the workflow for that variant. Do not mix model components based only on similar filenames.
- Treat output quality, runtime, and VRAM use as hardware- and workflow-dependent; make a short test before promising a duration or resolution.

## Rights and safety

Use only images, identities, voices, and footage the user is authorized to process. Get explicit permission before generating realistic depictions of identifiable people; follow applicable disclosure and platform rules. Check model licenses before commercial use.

Official references: [ComfyUI Wan 2.2 guide](https://docs.comfy.org/tutorials/video/wan/wan2_2) and [ComfyUI documentation](https://docs.comfy.org/).
