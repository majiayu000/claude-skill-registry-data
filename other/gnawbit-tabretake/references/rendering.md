# Recording input and rendering

For a site that cannot be automated, or a desktop/mobile demonstration, use an
existing screen recording. Obtain timestamps from the user or inspect the video;
do not silently guess the moments to highlight.

Rendering uses FFmpeg, ffprobe and Sharp; it does not launch Chromium. A missing
browser in `doctor --json` alone does not block this workflow. Other required
checks still apply, and missing fonts need visual inspection of captions.

```json
{
  "displayUrl": "your-app.com",
  "video": "recording.mp4",
  "marks": [
    { "t": 2.1, "x": 0.5, "y": 0.4, "duration": 0, "caption": "Start a project" },
    { "t": 4.8, "zoom": false, "caption": "Ready for the team" }
  ]
}
```

```bash
tabretake mark --video recording.mp4 --out story-video.json
tabretake validate --config story-video.json --json
tabretake render --config story-video.json --video recording.mp4 --vertical --json
```

Use `tabretake mark` to click directly on the video frame in a local browser UI instead of estimating normalized `x`, `y` and `t` manually.

`video` in the config is relative to the config file; `--video` is relative to
the current working directory. Marks use **seconds**. Prefer normalized `x`, `y`
coordinates from 0 to 1; larger values are source pixels. `duration` delays the
caption onset after the mark (default 0.6 seconds); `0` shows it immediately.
Set `captionDuration` on a step, mark or saved event to control the display time
in seconds (positive, default 2.8). The next caption or video end cuts it short.
Re-rendering keeps the recorded pointer and click ripples. In new browser takes,
the pointer fades after 860 ms of inactivity and stays visible during a drag.

Rendering a recorded browser flow takes its `record.json` timeline instead.
For style edits, update that file's nested `config`; changing only the original
story will not update a saved timeline. Re-record for changed browser actions.
`videoOffset` in `record.json` must be at least 0, less than the video duration,
and leave at least one source frame; otherwise `render` fails with
`INVALID_VIDEO_OFFSET` (lower `videoOffset` or re-record). After a `run` or
`capture --run` render failure without rollback or cleanup recovery, a
render-only `command: "render"` is emitted only when both `record.json` and the
video are complete; it writes recovered outputs to `error.recovery.outputDir`
(using a fresh recovery subdirectory when rendering into the take directory
would conflict, such as under `--readme`) unless `--out` is passed. A `RECORD_SAVE_FAILED` or save-stage `OUTPUT_BUSY` error can also include a
render-only `command: "render"` and isolated `outputDir` alongside
`actionsExecuted: true` only when the preserved timeline and video are complete
(the originally requested destination is reported in `targetOutputDir`;
`stageDir`, `screenshots`, and `backupDir`/`files` are returned only when
actually present). Under save-stage `OUTPUT_BUSY`, running that `render` command
writes directly into the isolated `outputDir` without replaying browser actions;
writing into `targetOutputDir` requires waiting for the lock to clear and
passing `--out`. If
publish returns `OUTPUT_CLEANUP_FAILED` (`published: true`), new outputs are
already in place—only remove `error.recovery.leftoverPaths` and do not rerun. If
it returns `PUBLISH_ROLLBACK_FAILED`, do not rerun or replay browser actions;
inspect `error.recovery.outputDir`, `stageDir`, `files` and any `backupDir`, and
restore preserved backups into `error.recovery.outputDir` manually. `OUTPUT_BUSY`
means another publish holds the lock; wait or remove it only when no TabRetake
process is running.
After a redesign, review `brand.accent` and `brand.background` in the story.
These colors stay fixed when the app changes. Re-record to update click ripple colors.

## Camera, posters and portrait branding

- `--zoom 1.28` sets focus magnification.
- `vertical.zoom` or `--vertical-zoom 1.8` sets portrait focus magnification
  independently (1–10). The flag overrides config, followed by an explicit
  `--zoom`. With no overrides, portrait `focus` on a landscape source uses
  up to 1.8×. Both layouts fit measured focus bounds by default and keep
  ordinary actions at overview zoom on portrait sources. Portrait output also
  keeps the overview for pages whose CSS width fits the content area.
  Check `FOCUS_TARGET_CROPPED` for the layout and time of a clipped target.
- `zoomDuration` or `--zoom-duration 0.5` sets transition seconds; `0` uses cuts.
- `posterAt` or `--poster-at 4.5` selects an output time strictly before the end.
  Without it, the poster is chosen near the end and may show the end card.
- `--vertical` adds portrait outputs; `--no-gif` skips GIFs; `--no-captions`
  suppresses captions, portrait branding text and the end card.

With automatic framing and no `vertical` settings, portrait browser recordings
fit inside 1080×1920. Use `vertical.layout: "card"` for a title and frame.
Without a focus shot, the renderer can highlight up to two stable changes.
Leave at least 1.35 seconds after the last action. Check `reviews[].visualFocus`
against the actual result. A final `zoom: false` disables detection.
For caption font warnings, inspect the first affected frame at `timeMs`.

For edge-to-edge portrait output use `vertical.layout: "fullscreen"`. Other
aspect ratios are cropped to 9:16. A 360×640 viewport with `--scale 3` records
at 1080×1920. Fullscreen captions prefer y=1480 and avoid measured targets.
Set `vertical.captionY` to an integer from 0 to 1660 to lock the position.
Inspect `CAPTION_TARGET_OVERLAP` at the reported time.
Both layouts accept `vertical.outro.lines` (1–4 lines) and `vertical.outro.seconds`
(0.5–10, default 2.5). The end card covers at most half the existing clip.
The renderer shortens the card (`OUTRO_SHORTENED`) to leave 0.5 seconds after
the final focus settles when possible. Extend the recording or remove the card
if `OUTRO_COVERS_FOCUS` appears.

Portrait cards fit the source video's aspect ratio between the title and captions.
Landscape recordings also fit their source aspect ratio, with captions below the
content. Zooming still intentionally crops the source.
For a responsive mobile UI, record with a narrow viewport such as `390x844`;
inspect the page with `plan --url http://localhost:3000 --viewport 390x844` before recording at that size.
Use `--vertical-zoom 1` to disable additional portrait zoom. Fullscreen still
crops non-9:16 sources. Larger zoom values intentionally crop
around each focus point. A wide desktop recording still has small text in a
portrait card; re-record a focused flow at a suitable viewport when needed.

Branding belongs at the top of a story/marks config, or inside a timeline's `config`:

```json
{
  "brand": { "preset": "daylight", "background": "#f4f6fb", "accent": "#2563eb" },
  "vertical": {
    "badge": "Your product",
    "titleLines": ["Ship faster", "with less busywork"],
    "subtitle": "Local and repeatable",
    "cta": "your-app.com",
    "watermark": false
  }
}
```

Built-in `brand.preset` (or `--preset`) themes: `midnight` (dark studio, default), `daylight` (light minimal), `paper` (warm cream), `slate` (dark slate-emerald), and `glass` (frosted white). Cursor click ripples automatically adopt `accent`; `brand.frame` supports `"auto"` (default), `"browser"`, `"phone"` (lightweight vertical device bezel), or `"none"`. Explicit `background` and `accent` override preset colors unless `--preset` is passed to `render`. Use `"scale": 2` (or `--scale 2` on `record`/`run`) for HiDPI 2x recording.

Use at most two title lines. Captions wrap and fit within the frame; excessively
long captions produce an error. Chinese text needs a CJK font such as Microsoft
YaHei, PingFang or Noto Sans CJK. Font warnings do not stop rendering, so inspect
the poster and video for missing glyphs. Videos have no audio track.
