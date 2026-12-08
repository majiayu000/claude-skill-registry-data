---
name: video-tools
description: "Use before an edit to get raw footage onto my computer and to check or install Whisper, Remotion, and SyncNet, with fallbacks."
---

# Video tools

## When to use
Before the first edit and each new one, to get footage in and check the tools. Everything lives in a `video-editor/` folder in the Project selected for this work (project_list): projects/<video> for working copies, assets for the video assets folder when it is kept on the cloud computer, and tools for installs. With no Project selected, keep it in this task's folder and tell the user it won't carry into another chat until they select a Project for it.

## Footage in
- Their Mac: CopyToCloudComputer (with the Mac's machineId) each raw file, one file per call (up to 100 MB). If the Mac can't be reached or a file is too big to copy, say what it was for and ask for a Google Drive link instead.
- Google Drive: DownloadFile with the Drive file (up to 100 MB).
- Chat upload: fine for short clips.

Atlas can't do this step yet: video ingest.
Work on copies, never the originals.

## Tools
ffmpeg and ffprobe come with the cloud computer. The rest install on first use and can vanish after a computer update, so check each one quietly before an edit and reinstall what is missing.
- Whisper, for transcripts with word timestamps: a Python venv at tools/venv with faster-whisper (the lightest install) or openai-whisper. Fallback: ask for a caption file (SRT) or transcript from their phone, CapCut, or Descript, and say the captions will follow it.
- Remotion, for graphics and rendering: needs Node 18 or newer. If node is missing, install Node from nodejs.org into tools/node, then install remotion and @remotion/cli in the project folder. Fallback: simpler text pop-ins and overlays in ffmpeg, said in the plan.
- SyncNet, for the lip-sync offset: optional and a large install. Fallback: at 3 points, line up a hard consonant or clap in the waveform with the frame where the lips close, and apply the offset.

## Never
Install anything outside the `video-editor/` folder or with sudo.
