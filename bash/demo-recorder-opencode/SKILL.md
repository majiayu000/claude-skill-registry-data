---
name: demo-recorder-opencode
description: Records chitragupta's feature demo for this repository's developers -- a numbered CLI tour against a throwaway copy of docs/examples/sample-project, captured with asciinema, retimed, rendered to GIF and SVG, plus a headless-Chrome capture of the offline topic map, joined into MP4 and WebM with ffmpeg. Triggers when a developer asks to record, re-record or refresh the demo, screencast or feature tour, or to add a command to it. Writes no draft and cites nothing. Developer-only -- no wheel, release zip or `chitragupta init` project carries it.
tags: [developer, demo, recording]
metadata:
  audience: developer
---

# demo-recorder

A developer tool. You are changing or exercising this repository, so
`DEVELOPER-AGENTS.md` governs the session, not `AGENTS.md`. Paths in
this skill are from the project root. The `audience: developer` line
above keeps this skill and its `scripts/` out of every distribution
(see `chitragupta/core/developer_skills.py`). Keep that line, and put any
new recording code under `.claude/skills/demo-recorder/scripts/` so it
is left out with them.

## What you need

| Tool | For |
| --- | --- |
| a venv with the enrich extra | running the tour; pass its interpreter as `PY` (`.venv-full/bin/python`) |
| asciinema 2.x | recording the terminal. 3.x changed its flags and its default `.cast` format; the scripts read 2.x's |
| agg, svg-term-cli | `.cast` to GIF and to SVG |
| node, puppeteer-core, Chrome | the topic-map capture |
| ffmpeg | frames to video, joining, WebM |

`bash .claude/skills/demo-recorder/scripts/install_tools.sh --check`
lists each one and exits 1 if any is missing. Without `--check` it
installs what is missing, system-wide and with sudo: apt packages, agg
into `/usr/local/bin`, `npm install -g`, and, when no Chrome on the host
can start, `chrome-headless-shell` with its libraries. It needs apt, so
on another system install the table by hand. Either way, its last line
is the `CHROME_PATH` for step 6. None of these is a dependency of this
repository. Pick an output folder `OUT` outside the checkout. Recordings
are binaries and never go into git.

## Steps

1. **Read the tour.** `.claude/skills/demo-recorder/scripts/tour.sh`
   copies the sample project to a temporary folder and runs each step
   from there, because `corpus sync` and `enrich` rewrite the project
   they run in and the committed one is pipeline output. To change what
   the demo shows, edit the tour. Each step's command must be in
   `docs/CLI.md`, and each citekey must be one in
   `docs/examples/sample-project/papers/bibliography.bib`. Keep the
   `# N. ...` headings, which the retiming step matches.
   *Done when* the tour names only commands and citekeys that exist.
2. **Dry-run it.** `PAUSE=0 PY=<venv python> bash
   .claude/skills/demo-recorder/scripts/tour.sh`, about a minute. Read
   every step's output. A traceback, a usage error or a host path such
   as your home folder means fix the tour, then dry-run again. *Done
   when* every step prints what its heading promises, and
   `git status` shows the sample project unchanged.
3. **Record.** From the repository root:

   ```bash
   PY=<venv python> asciinema rec --cols 80 --rows 32 --idle-time-limit 2 \
     -c 'bash .claude/skills/demo-recorder/scripts/tour.sh' "$OUT/tour.cast"
   ```

   Without a terminal of your own, wrap it in `script -qec '...' /dev/null`
   with `TERM=xterm-256color` set. Keep 80 columns: the README shows
   `demo.svg` in a column about 830px wide, and a wider terminal is
   shrunk until its text is smaller than the page's.
4. **Retime.** Speed up the `pip install` scroll:

   ```bash
   python3 .claude/skills/demo-recorder/scripts/retime_cast.py \
     "$OUT/tour.cast" "$OUT/tour.final.cast" --start '# 1.' --end '# 2.' --speed-up 4
   ```

   `--tail` stretches everything after the span (a factor above 1
   slows it down). The script prints the old and new length.
5. **Render the terminal.**
   `agg --font-size 14 "$OUT/tour.final.cast" "$OUT/tour.gif"` and
   `svg-term --in "$OUT/tour.final.cast" --out "$OUT/tour.svg" --window`.
6. **Capture the topic map.**

   ```bash
   NODE_PATH="$(npm root -g)" CHROME_PATH=<chrome> CAPTURE_VIEWPORT=1040x957 \
     node .claude/skills/demo-recorder/scripts/capture_topic_map.js \
     docs/examples/sample-project/content/topic_map.html "$OUT/frames" \
     "$OUT/demo-webapp.png"
   ffmpeg -y -framerate 10 -i "$OUT/frames/f%04d.png" -vf scale=704:648 \
     -c:v libx264 -crf 28 -pix_fmt yuv420p "$OUT/topic-map.mp4"
   ```

   It clicks the first five topic dots and opens the hierarchy tree,
   150 frames in all. Fewer means a selector (`#dot-N`, `#treebox`)
   moved in the viewer: fix the script. The third argument also writes
   the README's still, topic-1 selected at 1040x600 and twice the pixel
   density, which becomes `docs/images/demo-webapp.png`.
7. **Join.** Pad the GIF (80 columns, about 691x647) to the same
   704x648 and rate, so the terminal text stays at full size, then
   concatenate and make the WebM:

   ```bash
   ffmpeg -y -i "$OUT/tour.gif" -vf "fps=10,pad=704:648:(ow-iw)/2:(oh-ih)/2" \
     -c:v libx264 -crf 28 -pix_fmt yuv420p "$OUT/tour.mp4"
   printf "file '%s'\n" "$OUT/tour.mp4" "$OUT/topic-map.mp4" > "$OUT/concat.txt"
   ffmpeg -y -f concat -safe 0 -i "$OUT/concat.txt" -c copy "$OUT/demo.mp4"
   ffmpeg -y -i "$OUT/demo.mp4" -c:v libvpx-vp9 -b:v 0 -crf 40 "$OUT/demo.webm"
   ```

8. **Check and hand over.** `grep -c "$HOME" "$OUT/tour.final.cast"`
   must print 0. Look at a few frames of `demo.mp4`
   (`ffmpeg -ss 30 -i "$OUT/demo.mp4" -frames:v 1 "$OUT/at30.png"`).
   Report each output's path, length and size. *Done when* `demo.mp4`,
   `demo.webm`, `tour.gif` and `tour.svg` exist, play, and show no host
   path.
