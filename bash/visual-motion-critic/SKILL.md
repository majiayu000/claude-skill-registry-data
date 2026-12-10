---
name: visual-motion-critic
description: >-
  Perform mandatory multimodal storyboard, motion-flipbook, and FFmpeg technical QA
  audits on rendered animation frames before final video delivery. Use before
  exporting or handing over any explainer video to verify zero robotic freezes,
  readable typography, grounded acting, and broadcast loudness.
---

# Visual Motion Critic

Never claim a video works just because scripts exited `0`. Inspect real rendered visuals with `read_file` across two gates before finalizing, using [references/qa-checklist.md](references/qa-checklist.md).

## Gate 1: Storyboard Visual Audit (Before Full Render)
```bash
python "<PATH_TO_DIRECTOR>/scripts/render_video.py" "<project_dir>" --mode stills
```
1. Inspect `out/storyboard.jpg` AND individual shots in `out/board/` with `read_file`.
2. Verify phone-size readability, shot-size contrast between neighbors, style diversity, safe-zone clearance, and practical light contrast.
3. Fix weak shots in `scenes.js` and re-run `--mode stills` until every frame passes.

## Gate 2: Motion Flipbook & Technical Audit (Final Gate)
```bash
python "<PATH_TO_DIRECTOR>/scripts/render_video.py" "<project_dir>" --mode motion-grid
```
1. Inspect `out/motion_grid.jpg` with `read_file` like a flipbook: verify anticipation wind-ups, overshoot settles, grounded feet/shadows, hand-prop alignment, and smooth transitions.
2. Run full export:
   ```bash
   python "<PATH_TO_DIRECTOR>/scripts/render_video.py" "<project_dir>" --mode render
   ```
3. Verify `out/render_qa.json` reports:
   - `"passed": true`
   - `"freezes": []` (no dead spans `>= 0.45s`)
   - `"blacks": []` (no accidental black screens)
   - `"has_audio": true` and exact aspect dimensions (`1080x1920` or `1920x1080`).
