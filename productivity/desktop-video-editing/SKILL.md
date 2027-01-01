---
name: desktop-video-editing
description: Plan or guide edits in desktop timeline editors such as OpenCut, and perform lossless trims with LosslessCut when media permits. Use when a user prefers a visual editor or needs a project timeline rather than a scripted render.
---

# Desktop Video Editing

Choose the editor based on the task:

- **OpenCut or another timeline editor:** multi-track editing, transitions, titles, and a project the user can continue editing.
- **LosslessCut:** quick trims, segment extraction, or stream-level operations when avoiding a full re-encode matters.
- **FFmpeg:** repeatable command-line transforms, batch work, and precise filter graphs.

## Workflow

1. Check which editor is installed and what formats it supports. Do not assume a project-file format, CLI, or automation API unless the installed version documents one.
2. Preserve original media and create an editor project or copy in a dedicated output folder.
3. For timeline work, prepare an edit decision list (source, in/out time, track, title/audio notes) before editing. Save versions of the project and render a short preview.
4. For LosslessCut, confirm the codec/container and keyframe constraints. Stream-copy cuts may start or end at nearby keyframes; use re-encoding when frame-accurate boundaries are required.
5. Export to a new file, then inspect the beginning, cut points, ending, audio continuity, and metadata with `ffprobe`.
6. Run `video-qa` before delivery. Retain the native project when the user needs to continue editing.

OpenCut versions may expose an Editor API, MCP server, or headless mode. Check the installed version's official documentation and configured capabilities before using them. If the agent cannot interact with the editor UI and no documented automation interface is available, provide exact, concise editing steps rather than claiming to have changed the project.

Official projects: [OpenCut](https://github.com/OpenCut-app/OpenCut) and [LosslessCut](https://github.com/mifi/lossless-cut).
