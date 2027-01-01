---
name: video-editing-router
description: Entry point for any video creation or editing request. Use first when the user wants to make, edit, cut, caption, dub, resize, export, or automate a video, and pick the right route and companion skills for coding, 3D, generative video, desktop editing, audio, or delivery.
---

# Video Editing Router

Pick the lightest route that gets the result. Then load the companion skill for that route.

## Step 1: Classify the request

| The user wants... | Route | Skills to load |
|---|---|---|
| Trim, join, convert, resize, compress, extract audio, speed change | **Direct FFmpeg** | `ffmpeg-essentials` |
| A quick visual timeline edit or keyframe-aware lossless trim | **Desktop editor** | `desktop-video-editing` |
| Export for YouTube, X, LinkedIn, Instagram, TikTok, web | **Export** | `platform-export` |
| Captions or subtitles on existing footage | **Captions** | `captions-subtitles` |
| Text, labels, lower thirds over existing or AI-made footage | **Python overlay** | `moviepy-python-video` |
| HTML/CSS-authored scenes, no React requirement | **HTML video** | `hyperframes-html-video`, `motion-design-craft` |
| React-based data video, product demo, or branded motion graphics | **React video** | `remotion-programmatic-video`, `motion-design-craft` |
| TypeScript timeline and vector animation | **Motion Canvas** | `motion-canvas-video`, `motion-design-craft` |
| Equations, mathematical diagrams, scientific explainers | **Technical animation** | `manim-technical-animation`, `motion-design-craft` |
| Browser-based 3D scenes and camera moves | **Web 3D** | `threejs-video-scenes` |
| 3D modeling, lighting, animation, offline renders | **Blender** | `blender-video-production` |
| Locally generated footage or image-to-video | **AI video** | `comfyui-ai-video`, `video-qa` |
| Transparent cutout from a still image | **Background removal** | `rembg-background-cutouts`, `ffmpeg-essentials` |
| Authorized source footage acquisition | **Footage sourcing** | `video-footage-sourcing` |
| Walkthrough of a web app | **Screen recording** | `screen-recording-demos` |
| 9:16 clips for Shorts, Reels, TikTok | **Vertical** | `vertical-shorts` |
| Narration or dubbing | **Voiceover** | `voiceover-tts`, `audio-mixing` |
| Separate vocals or instruments from a mix | **Stems** | `demucs-stem-separation`, `audio-mixing` |
| Generate music or sound effects locally | **Generated audio** | `audiocraft-audio-generation`, `audio-mixing` |
| Programmatic browser-based synthesis | **Tone.js audio** | `tonejs-programmatic-audio`, `audio-mixing` |
| Thumbnail or cover image | **Thumbnails** | `thumbnails` |
| Anything new from scratch | **Plan first** | `video-planning`, then the route above |

Always finish with `video-qa` before handing a file to the user.

## Step 2: Check the environment

Run these before promising anything:

```bash
ffmpeg -version | head -1
ffprobe -version | head -1
node --version      # only for Remotion, HyperFrames, Motion Canvas, or Tone.js projects
python --version    # only for moviepy / scripts
```

If FFmpeg is missing, tell the user how to install it (`winget install Gyan.FFmpeg`, `brew install ffmpeg`, `apt install ffmpeg`) and stop. Do not guess at output.

For GPU/model workflows, inspect the installed runtime and available hardware before choosing a model, render size, or duration. Do not promise inference speed or output quality without a short test.

## Step 3: Rules that apply to every route

1. **Never overwrite the source.** Write to a new path (`out/`, `build/`). Keep raw footage read-only.
2. **Probe before processing.** Resolution, fps, codec, duration, audio streams. Many failures come from odd inputs (variable frame rate, odd dimensions, no audio track).
3. **Draft first, final second.** Render a low-quality or short preview, confirm with the user, then render the master.
4. **Text must be deterministic.** AI video models garble in-frame text. Add names, prices, and captions as an overlay step.
5. **One master, many exports.** Render one high-quality master, then derive platform versions from it.
6. **Report what you made.** Give the path, duration, resolution, and file size.

## Step 4: Ask only what is missing

Needed inputs: goal and audience, target platform and aspect ratio, length, source assets, voice and music preference, brand (colors, fonts, logo). Assume sensible defaults (1920x1080, 30 fps, H.264 + AAC) and say so, rather than asking about each.
