---
name: creative-workshop
description: Local offline creative and graphics toolbox for photo editing, AI background removal, WebP compression, video editing and 9:16 Reels, subtitle burn-in, podcast audio mastering, 3D mesh conversion and repair, photo-to-SVG vector tracing, PDF OCR and digital signing, WOFF2 fonts, WCAG color science, and EXIF/C2PA metadata. Use whenever the user asks to edit, convert, optimize, analyze, repair, or transform image, video, audio, 3D, vector, PDF, font, or color files locally. Skip for pure software engineering tasks that do not process creative or media assets.
---

# CreativeWorkshop

Edit local files with CreativeWorkshop. Keep the user's project as the working directory
so input and output paths refer to their files. Save results under new names.

## Find the tools

If the `creative-workshop` MCP server is connected, use its tools directly. Otherwise
use the launcher in the user's CreativeWorkshop installation. The skill contains the
instructions. The installation contains the tools and example files.

On macOS or Linux, set `CW_ROOT` to the absolute installation path in each new shell.
Use `CW_ROOT="$PWD"` if the current project is the CreativeWorkshop checkout. For a
first installation, use the default location below. Skip the clone for an existing checkout.

```bash
CW_ROOT="$HOME/.creative-workshop"
if [ ! -d "$CW_ROOT" ]; then
  git clone --depth 1 https://github.com/imagine-art/CreativeWorkshop-for-Agents "$CW_ROOT"
fi
"$CW_ROOT/bin/cw" search "resize"
```

On Windows, use PowerShell and the `.cmd` launcher.

```powershell
$cwRoot = Join-Path $HOME '.creative-workshop'
if (-not (Test-Path -LiteralPath $cwRoot)) {
  git clone --depth 1 https://github.com/imagine-art/CreativeWorkshop-for-Agents $cwRoot
}
& "$cwRoot\bin\cw.cmd" search "resize"
```

The first search prepares Python inside the installation. Each tool downloads its
dependencies on first use. Keep these downloads local to that folder.
If an MCP call times out during setup, finish the download from the terminal.
Use `"$CW_ROOT/bin/cw" add pillow` for the avatar or `"$CW_ROOT/bin/cw" add piexif`
for audio, video and PDF inspection. Check for an existing output before retrying.

## Use the tools

Search by intent, then check the accepted inputs and settings with `describe`.
Use recipe IDs for built-in workflows. For the user's own recipe, pass its YAML path.
Plan multi-step jobs before running them.

```bash
"$CW_ROOT/bin/cw" search "remove background"
"$CW_ROOT/bin/cw" search --in Image --out Vector
"$CW_ROOT/bin/cw" describe image.compress.web-budget
"$CW_ROOT/bin/cw" plan image.logo.from-photo photo.png
"$CW_ROOT/bin/cw" run image.compress.web-budget banner.jpg --max-size-kb 150 -o banner.webp
"$CW_ROOT/bin/cw" run video.social.vertical-reel clip.mp4 -o reel.mp4
"$CW_ROOT/bin/cw" inspect reel.mp4
```

For the sample avatar, use the image in the installation and save the result in the project.

```bash
"$CW_ROOT/bin/cw" run image.social.retro-avatar "$CW_ROOT/examples/landscape.png" -o retro-avatar.webp
```

With MCP, search by intent and pass the returned IDs to `describe`, `plan` and `run`. Use `inspect`
for images, SVGs, audio, video and PDFs. If a command fails, read its `fix` field and
check the inputs before retrying. Explain the result in plain creative terms.

## Optional MCP connection

If the user wants a persistent connection, finish the first search before registering
the server. Run the command for their client from the project folder.

```bash
claude mcp add creative-workshop -- "$CW_ROOT/bin/cw-mcp"
codex mcp add creative-workshop -- "$CW_ROOT/bin/cw-mcp"
```

See [MCP setup](https://github.com/imagine-art/CreativeWorkshop-for-Agents/blob/main/interfaces/interface-mcp/README.md)
for Windows and other clients.

## Built-in workflows

| Task | Utility or Recipe |
| :--- | :--- |
| Offline AI background removal + tight crop | `image.product.clean-cutout` |
| Size-capped WebP compression (default 150 KB, sRGB-safe) | `image.compress.web-budget` |
| Photo to clean SVG vector logo | `image.logo.from-photo` |
| One clip to a full post kit: captioned vertical reel, square cut, SRT, cover, platform check | `video.social.post-kit` (give `-o` a folder) |
| One recording to a full post kit: clean episode, captioned waveform videos, SRT, platform check | `audio.social.post-kit` (give `-o` a folder) |
| Speech to timed captions, 99 languages | `audio.transcribe.subtitles` |
| Plain text transcript of a recording | `audio.transcribe.text` |
| Speech to JSON with word times and confidence | `audio.transcribe.speech` |
| Which language is spoken in a recording | `audio.transcribe.detect-language` |
| Captions where each word lights up | `video.subtitle.burn-in --subtitle words.vtt --style highlight --font-size 0` |
| Will Reels, Shorts and TikTok accept this video? | `video.analyze.social-ready` |
| Vertical 9:16 crop that follows people's faces | `video.transform.reframe-smart` |
| 9:16 vertical Reel / TikTok / Shorts, whole picture over blur | `video.social.vertical-reel` |
| Video compression with web fast-start | `video.encode.compress` |
| Broadcast podcast cleanup & LUFS loudness | `audio.podcast.clean-and-loud` |
| Scanned PDF OCR to Markdown | `document.scan.to-markdown` |
| PDF digital signing & verification | `document.sign.apply` / `document.sign.verify` |
| Watertight 3D mesh repair (GLB/OBJ/STL/3MF) | `3d.print.ready-mesh` |
| WOFF2 web font subsetting | `font.web.optimize-latin` |
| Rig a layered character (PSD or Illustrator) for After Effects: AI-placed joints, IK/FK, bendy limbs, tail and hair, walk cycle | `animation.character.rig-after-effects` |
| Privacy-safe EXIF metadata stripping | `image.privacy.clean-share` |
