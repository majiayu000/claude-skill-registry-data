---
name: golden-render
description: Use before claiming any render, caption or cut change works.
---

# golden-render

Golden runs re-render real clips through the MCP server and compare them with the approved
renders in `tests/golden/expected/`. They run locally on a Mac (CI has no whisper models or
Vision helper). See `tests/golden/README.md`.

1. Run `pnpm test:golden` (pure checks, also in CI).
2. When render, encode or analyze changed, run `pnpm golden:run --set smoke` before merging
   (pinned by default: approved analyses, so only your change is measured; add `--fresh` when
   analyze changed). No expected set yet? Run `pnpm golden:sync` first.
3. Read `tests/golden/output/<run>/report.md`: SSIM (worst frame ≥ 0.97, mean ≥ 0.985), caption
   drift (±1 frame), caption timing (words within 80 ms when labels exist), cut padding
   (120–200 ms), loudness, duration and determinism. Exit code 1 means a check failed.
4. Put the before/after stills from `output/<run>/<case>/compare/` in your report to the engineer
   monitoring the work. An intended look change fails SSIM; say so, and the lead approves the new
   baseline with `pnpm golden:approve --yes`. Never approve your own change into `expected/`.
5. It merges into `main` only after they say it is ready.
