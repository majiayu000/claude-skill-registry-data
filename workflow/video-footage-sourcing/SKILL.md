---
name: video-footage-sourcing
description: Find and download video or audio assets with yt-dlp when the user has permission to use them. Use for authorized source footage, public-domain or openly licensed references, and local media acquisition before editing.
---

# Video Footage Sourcing

Only download media the user owns or is authorized to access and reuse. Respect the source site's terms and the media license. Do not bypass DRM, paywalls, login requirements, geographic restrictions, or other access controls.

## Workflow

1. Ask for the source URL and confirm the intended rights/use if it is unclear. Prefer a direct download or the creator's official asset link.
2. Check `yt-dlp --version` and `yt-dlp --help`; options and supported sites change. Use the current official documentation for site-specific behavior.
3. Inspect available formats before downloading:

   ```bash
   yt-dlp -F "URL"
   ```

4. Download only an authorized asset to a dedicated source-assets folder. Example for a permitted source:

   ```bash
   yt-dlp -f "bv*+ba/b" --merge-output-format mp4 -o "assets/%(title)s.%(ext)s" "URL"
   ```

   If the selected streams or container are incompatible, let yt-dlp choose a supported format or use FFmpeg to convert a copy.
5. Record the source URL, creator, license/permission, and any attribution requirements with the project.
6. Probe the downloaded file with `ffprobe`; do not assume the extension indicates the actual codec or frame rate.

Do not use downloaded content as training data, publish it, or reuse it commercially unless the rights permit that use. Follow `ffmpeg-essentials` for processing and `video-qa` for final delivery.

Official project documentation: [yt-dlp](https://github.com/yt-dlp/yt-dlp).
