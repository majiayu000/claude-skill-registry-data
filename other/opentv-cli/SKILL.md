---
name: opentv-cli
description: Drive OpenTV from any coding agent (Codex, Claude Code, DeepSeek Harness, WorkBuddy, Cursor) using the `opentv` CLI — including guiding users to install or update the latest OpenTV Desktop client, one-liner image/video/audio generation that auto-lands on an editable canvas, full multi-shot DAG orchestration, FFmpeg stitching, and launching/focusing OpenTV Studio (`opentv open`).
---

# OpenTV CLI Skill (`opentv`)

Use the `opentv` command-line interface to create images, videos, audio, short dramas, and multi-shot infinite-canvas workflows in OpenTV without manual UI clicks or MCP config setup.

## 0. Install & Update OpenTV Desktop Client (Run First!)

`opentv` is bundled directly inside the **OpenTV Desktop** app (with pre-signed Node runtime, FFmpeg/FFprobe, and `vela` login — zero extra runtime setup required).

### Step A: Check whether `opentv` is installed

```bash
command -v opentv || ls -l ~/.opentv/bin/opentv
```

- **If `opentv` is NOT installed yet**, stop and guide the user to install the latest OpenTV Desktop client for their OS:
  - **macOS (Apple Silicon / M1–M4)**: https://releases.open-design.ai/opentv/desktop/stable/latest/OpenTV-mac-arm64.dmg
  - **macOS (Intel)**: https://releases.open-design.ai/opentv/desktop/stable/latest/OpenTV-mac-x64.dmg
  - **Windows (x64)**: https://releases.open-design.ai/opentv/desktop/stable/latest/OpenTV-win-x64-setup.exe
  - **Linux / All versions & release notes**: https://github.com/nexu-io/opentv/releases/latest
- After downloading and installing:
  1. Open **OpenTV** once (on macOS, drag it into `/Applications` first so it does not run from App Translocation).
  2. Launching the app automatically writes `~/.opentv/bin/opentv` (Windows: `%USERPROFILE%\.opentv\bin\opentv.cmd`).
  3. Optional: add `~/.opentv/bin` to `PATH` or run `~/.opentv/bin/opentv install-shim` so plain `opentv` works everywhere.
- *(Source checkout fallback for contributors)*: `git clone https://github.com/nexu-io/opentv.git && cd opentv && npm ci && npm run cli -- install-shim`.

### Step B: Check for Client Updates Before Starting Work

Always run `opentv status` (or `opentv update check --refresh`) at the start of a session:
- `opentv status` automatically checks the official release feed (24-hour local cache, non-blocking when offline) and returns `data.client`:
  - `currentVersion`, `latestVersion`, `updateAvailable`, `desktopInstalled`, `downloadUrl`, `updateHint`.
- **If `data.client.updateAvailable === true`**:
  - Tell the user concisely that a newer OpenTV Desktop version is available (`currentVersion -> latestVersion`), share `downloadUrl` (or remind them to click **OpenTV → Check for Updates** in the desktop app), and ask whether they want to update first or continue on the current version.
  - Never silently overwrite the app or block the user if the update feed is unreachable (`offlineOrSkipped: true`).

## 1. Command Resolution & Output Contract

- Invoke `opentv` directly if installed in `PATH`, or fall back to `~/.opentv/bin/opentv`.
- Every command outputs a JSON envelope to `stdout`: `{ "ok": true, "data": ... }` or `{ "ok": false, "error": { "code", "message", "hint" } }`. Pass `--human` for short terminal text.
- Exit codes: `0` success, `1` execution error, `2` usage/argument error, `3` sign-in or provider credentials required, `4` canvas revision conflict (re-read canvas and retry).
- If the OpenTV desktop app or local server is running, `opentv` routes through its live HTTP `/mcp` so canvas edits stream live into the UI. When closed, `opentv` runs locally and `opentv open` launches Studio on the target canvas.

## 2. Check Readiness & Sign In

```bash
opentv status                    # Client version/update check, account, workspace, balance, Studio runtime & bound project
opentv update check --refresh    # Force-refresh latest Desktop client version check
opentv doctor                    # FFmpeg, providers, local MiniMax H3 & Sculta readiness
opentv login --wait              # Open browser login and wait until authorized (no manual polling)
opentv workspace list            # List personal/team OpenDesign workspaces
opentv workspace use <id>        # Switch active billing workspace
```

Always check available models before picking an explicit `--model` ID (or omit `--model` to auto-bind the signed-in channel):

```bash
opentv model list --modality image --available-only
opentv model list --modality video --available-only --ref-images
opentv model list --modality audio --available-only
```

## 3. One-Liner Quick Generation (Auto-Lands on Canvas)

For quick single-asset requests, run one command directly — no need to set up projects or nodes first. `opentv` reuses the directory's bound project (`.opentv.json`) or automatically uses a `Quick Studio` project, wires reference files onto the canvas, runs the node, and returns the local output path + `studioUrl`.

```bash
# Image (text-to-image or image-to-image with --ref)
opentv image "Neon-lit rainy alley in cyber Chang'an, 35mm cinematic" --aspect 9:16 --out ./frame.png

# Video (text-to-video, image-to-video, first-last-frame, or multi-ref)
opentv video "Slow push-in as the protagonist turns toward camera" --image ./frame.png --duration 5 --out ./shot1.mp4
opentv video "Seamless camera whip-pan transition" --image ./start.png --last-frame ./end.png --duration 5
opentv video "Character walks through market" --ref ./char.png,./scene.png --duration 5 --open

# Audio (voiceover, BGM, or SFX)
opentv audio "You thought this was the end?" --kind voiceover --out ./vo1.mp3
opentv audio "Tense cyberpunk synth pulse, 110 BPM" --kind bgm --duration 15

# Preview parameters with zero spend before running
opentv video "Hero shot" --image ./frame.png --dry-run
```

## 4. Full Infinite-Canvas Director Workflow

For multi-shot short dramas, motion comics, commercials, or repeatable pipelines, bind a project to the current directory and build an editable DAG:

```bash
# 1. Create & bind project (writes .opentv.json in cwd)
opentv project create "Cyber Short Drama Ep1" --kind short-drama --aspect 9:16 --use

# 2. Optional: start from a built-in workflow template
opentv template list --category short-drama
opentv template use <templateId> --use

# 3. Build a full DAG atomically from stdin or file (preferred over many add/connect calls)
opentv workflow build --input - <<'JSON'
{
  "nodes": [
    { "key": "premise", "type": "text", "label": "Story Premise", "prompt": "..." },
    { "key": "shot1-img", "type": "image", "label": "Shot 1 Keyframe", "prompt": "...", "aspectRatio": "9:16" },
    { "key": "shot1-vid", "type": "video", "label": "Shot 1 Video", "prompt": "...", "durationSec": 5 }
  ],
  "edges": [
    { "source": "premise", "target": "shot1-img" },
    { "source": "shot1-img", "target": "shot1-vid", "targetHandle": "first_frame" }
  ]
}
JSON

# 4. Inspect compact canvas state (saves context tokens)
opentv canvas get --summary

# 5. Preview cost & validate inputs before spending credits, then run
opentv run --all --dry-run
opentv run shot1-img shot1-vid

# 6. Edit failed/individual nodes, inspect media, stitch final video
opentv node update <nodeId> --prompt "Refined prompt"
opentv media inspect <nodeId>
opentv stitch --clip assets/videos/shot1.mp4 --clip assets/videos/shot2.mp4 --subtitles ./subs.srt --output final.mp4

# 7. Open or focus the live canvas in OpenTV Studio
opentv open
```

## 5. Universal Escape Hatch (All 41+ MCP Tools)

Every OpenTV MCP tool (including 1-to-N drama adaptation `opentv_adapt_*`, 3D Sculta/Stage `opentv_build_3d_sculta` / `opentv_stage_update`, and local MiniMax H3 `opentv_local_h3_status`) is directly callable through `opentv tool`:

```bash
opentv tool list
opentv tool schema opentv_adapt_analyze
opentv tool call opentv_local_h3_status --json '{"action":"status"}'
opentv <any-command> --schema    # Inspect underlying JSON Schema before passing --input
```

## 6. Agent Discipline

- Always verify `opentv` is installed (Step 0A) and run `opentv status` first (Step 0B) to check both client updates and sign-in readiness.
- If `data.client.updateAvailable` is `true`, surface the available update and download link cleanly before long jobs.
- If signed out (`exitCode: 3`), run `opentv login --wait` or tell the user to configure BYOK in Studio (`opentv open --view settings`). Never ask for API keys in chat.
- For multi-node workflows, build the canvas first, run `opentv run --all --dry-run` to show the cost estimate, and confirm before burning credits on long batches.
- Always end a canvas creation task with `opentv open` (or return `studioUrl`) so the user can visually inspect, tweak, and re-run nodes in OpenTV Studio.
