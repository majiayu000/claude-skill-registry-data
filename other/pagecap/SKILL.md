---
disable-model-invocation: true
name: pagecap
description: Render modern pages and SPAs into LLM-ready markdown or capture HTML, screenshots, MHTML, network activity, console output, links, media, CSS, JavaScript, and asset manifests.
---

# Pagecap

Use Pagecap for one-shot rendering and extraction. Use `playwright-cli` instead when the task requires iterative clicking, typing, or live browser inspection.

## Command

```bash
PAGECAP="$HOME/.agents/skills/pagecap/pagecap"
$PAGECAP https://example.com
```

The command prints its output directory. Every capture includes `manifest.json` with timings, readiness outcome, frame counts, scrolling decisions, output sizes, and a correlation ID.

## Presets

```bash
# Headless LLM-ready markdown. This is the default.
$PAGECAP URL --preset text

# Screenshot with visual resources enabled.
$PAGECAP URL --preset visual

# Markdown, rendered HTML, MHTML, links, and media metadata.
$PAGECAP URL --preset archive

# Rendered HTML, network, console, links, and media diagnostics.
$PAGECAP URL --preset inspect
```

Request exact artifacts with `--emit`. This overrides the preset's outputs:

```bash
$PAGECAP URL --emit markdown,html
$PAGECAP URL --emit screenshot --headed
$PAGECAP URL --emit network,console,css,js,assets
$PAGECAP URL --emit all
```

Supported artifacts are `markdown`, `html`, `cleaned-html`, `screenshot`, `pdf`, `mhtml`, `network`, `console`, `links`, `media`, `assets`, `css`, and `js`. CSS, JavaScript, and asset outputs are request and response manifests; HTML, markdown, screenshots, PDF, and MHTML contain captured content.

Capture behavior follows the resolved artifacts, not only the preset name. Markdown requests enable auto-scroll and text readiness with a tall text viewport (12000px). Screenshot, PDF, MHTML, media, or asset requests keep visual resources enabled with a normal viewport (900px). Requesting markdown together with a visual artifact still auto-scrolls, but scrolling changes visual state, so separate text and visual captures give the best output. `--viewport-height` must be a positive integer.

## Dynamic pages

Pagecap navigates to `domcontentloaded`, then waits for meaningful frame-aware rendering quiet. It does not use Playwright's `networkidle`, which can hang forever on polling, collaboration channels, WebSockets, and event streams. Once content is present and the DOM signature holds steady, it waits at most 3 more seconds for tracked requests to drain, then captures with `readiness.reason` `content-stable-network-busy` and the stuck URLs recorded instead of burning the full `--timeout`. For visual artifacts (screenshot, PDF, MHTML, media, assets), tracking also includes image, media, and font requests. `--timeout` is per-phase in seconds: navigation, then readiness, then scrolling. `--quiet-ms 0` means content presence only, with no extra hold or request-idle wait. Readiness timeout events include up to ten pending request URLs.

Markdown captures automatically find and scroll likely content containers in every frame. Override behavior when the page provides a stronger signal:

```bash
$PAGECAP URL --ready-selector '.article-loaded'
$PAGECAP URL --selector main
$PAGECAP URL --scroll none
$PAGECAP URL --max-scrolls 50 --scroll-delay 0.2
```

If readiness times out with an explicit `--ready-selector` still unmet, or with fewer than the effective `--min-chars` characters, the capture fails nonzero. Otherwise a timeout still writes artifacts and records `readiness.reason` as `timeout` in `manifest.json`.

## Assertions

Assertions run on the final live DOM after auto-scroll and before extraction. Failure exits nonzero. JavaScript assertions pass when any frame returns truthy.

```bash
$PAGECAP URL --assert-selector '.result'
$PAGECAP URL --assert-text 'Completed'
$PAGECAP URL --assert-js '() => document.title.length > 0'
```

## Profiles and extensions

The default persistent profile is `~/.local/share/pagecap/profiles/default`, a Chromium profile. It preserves cookies, local storage, service workers, and Chromium's HTTP cache between captures. Pagecap automatically loads its stable uBlock Origin Lite installation from `~/.local/share/pagecap/extensions/ubolite`, and warns on stderr when that directory is missing. A Chromium profile cannot be opened by two browser processes simultaneously.

```bash
$PAGECAP URL --ephemeral
$PAGECAP URL --profile ~/.local/share/pagecap/profiles/work
$PAGECAP URL --extension /absolute/path/to/unpacked-extension
$PAGECAP URL --no-default-extension
```

Use `--headed` only for login or visual debugging. Normal captures are headless.

Pagecap always renders live. Crawl4AI's extracted-result cache stays bypassed so readiness, scrolling, and assertions run on every capture. `--fresh` is accepted for compatibility and means the same live render. The persistent Chromium profile cache is still reused unless `--ephemeral` is passed.

## Output, exit codes, and diagnostics

```bash
$PAGECAP URL -o /tmp/capture
$PAGECAP URL -o /tmp/capture --overwrite
$PAGECAP URL --stdout
$PAGECAP URL --verbose
```

Normal stdout contains only the output directory or markdown when `--stdout` is used. Phase progress (`capture.started`, `browser.started`, `navigation.started/completed`, `readiness.*`, `scroll.*`, `run.heartbeat` every 5s inside long runs, `capture.completed`, and friends) always prints to stderr with elapsed time, stable event names, and a capture ID, so a stuck capture shows its last phase. `--verbose` adds the remaining fine-grained timeline events. `--overwrite` only removes prior Pagecap artifact files and preserves unknown files. A requested screenshot, PDF, or MHTML artifact that comes back empty still writes `manifest.json` with `missing_artifacts`, then exits nonzero. Exit codes are `0` success, `1` capture or artifact failure, `2` argument error, and `130` keyboard interrupt.
