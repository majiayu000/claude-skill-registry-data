---
name: ideasglow-subtitle
description: >
  Generate accurate subtitles (SRT/VTT) for a local video file, or burn subtitles into it.
  Runs entirely on the user's machine through their agent: the video is never uploaded to the
  model. Use when the user asks to add captions/subtitles to a video, generate SRT/VTT,
  proofread subtitle typos, or burn subtitles into a video. Suitable for large and long
  videos because transcription runs as a local background job and the agent only reads small
  review reports and paged transcript excerpts.
---

# IdeasGlow Subtitle

A local-first subtitle workflow for AI agents. The CLI does media processing, ASR, cue
building, and export. The agent is the semantic proofreader: it reviews a compact report (or
paged transcript excerpts) and applies validated decisions. **The video and audio are never
sent to the model as content.**

## Hard rules

1. **Never attach, upload, base64, or dump the video/audio into the conversation.** Pass the
   local file path to the CLI. If the user attaches a video to the chat, ignore the attachment
   and ask only for its local path.
2. **Never read the whole transcript into context by default.** Use `report` first, then
   `transcript --offset/--limit` only when needed. The report is a focus list, not proof of
   perfection.
3. **Long commands run in the background.** Use `--detach` for `run` and for `export --burn`,
   then poll `status`. Do not block a tool call for a long transcription or encode.
4. **Do not hand-edit** `transcript.json`, `review.json`, or subtitle files inside the work
   directory. Use `apply` with a decisions JSON, then `export`.
5. **Do not overwrite deliverables** (SRT/VTT/MP4) unless the user explicitly agrees. The CLI
   refuses by default; use `--overwrite` only after confirmation.
6. **Never print API keys** or put them in commands/files. API mode reads environment
   variables only.
7. **Do not invent fixes.** Only replace when the transcript context, the user's glossary, or
   a clearly visible frame supports the change. Leave uncertain items in the unresolved queue.

## Setup and preflight

Resolve the absolute skill directory (the folder containing this `SKILL.md`):

```bash
SKILL_DIR="/absolute/path/to/ideasglow-subtitle"
```

Preferred runner (cross-platform; installs the skill environment on first use):

```bash
uv run --project "$SKILL_DIR" ideasglow-subtitle doctor
```

- Requires `uv` and Python 3.9+. If `uv` is missing, install it (e.g. `curl -LsSf
  https://astral.sh/uv/install.sh | sh` on Unix, or `winget install astral-sh.uv` on Windows),
  or run the package with another Python environment that can install the package.
- If `doctor` reports missing dependencies, run `uv sync --project "$SKILL_DIR"`.
- `ok: true` means the core local pipeline is ready. `ffmpeg.libass: false` only disables
  `--burn`; SRT/VTT still work. A missing ASR API key is fine for the default local backend.
- The first local transcription downloads the Whisper model. Warn the user about the download
  and disk use before the first long run.
- Default ASR is **local faster-whisper** and needs no API key. The optional
  `--asr openai` backend requires `IDEASGLOW_SUBTITLE_ASR_API_KEY` or `OPENAI_API_KEY` and is
  the user's own account; never ask them to paste the key into chat.

Use this variable style for every command below:

```bash
IGS="uv run --project $SKILL_DIR ideasglow-subtitle"
```

## Default workflow

### 1. Start the job

```bash
$IGS run "/path/to/video.mp4" --lang auto --detach
```

`--lang` can be `en`, `zh`, `ja`, etc., or `auto`. Capture `job_dir` and `job_id` from the JSON
output. Typical defaults:

- local Whisper model `small` (fast enough for most laptops; `--model medium` or `large-v3` is
  more accurate but slower);
- chunked transcription with resume support at chunk boundaries;
- candidate report generated after the transcript, then the job stops at `review_ready`;
- work directory: `<video folder>/<video stem>.subtitle-work/`.

Useful `run` options: `--model`, `--asr openai`, `--asr-model`, `--asr-api-base`,
`--glossary file.json`, `--hotwords file.json`, `--work-dir`, `--output-dir`, `--chunk-seconds`,
`--max-line-chars`, `--max-lines`, `--format srt,vtt`.

A work directory is bound to the input video and its run options (model, language, glossary,
hotwords, chunk settings). To change any of those, use a new `--work-dir`; the CLI refuses to
mix results from different settings.

If the user wants an immediate, unreviewed result (no agent proofreading):

```bash
$IGS run "/path/to/video.mp4" --lang auto --auto --detach
```

Use `--auto` only when the user has already stated the destination or explicitly wants no
review. If the delivery format is still unclear, use the default flow (stop at
`review_ready`) so you can ask the final destination question right before export instead of
exporting with a guessed format.

### 2. Poll until actionable

```bash
$IGS status "$JOB_DIR"
```

Check `stage`, `progress`, `error`, `worker_alive`, `active`, `paths`.

- Active stages: `extracting_audio`, `transcribing`, `preparing_review`, `exporting`.
- Wait for `review_ready` (or `complete` when `--auto` was used).
- On `failed`, report `error` and `log_tail`; do not blindly re-run a different job.
- If `stalled` is true (stage is active but no worker or lock is alive), the worker stopped
  unexpectedly. Running the same `run` command again resumes from the first missing artifact;
  completed transcription chunks are reused.

### 3. Review the transcript

Start with the compact candidate report:

```bash
$IGS report "$JOB_DIR" --limit 40 --offset 0
$IGS report "$JOB_DIR" --limit 40 --offset 40
```

Candidate fields:

- `id`: candidate id (`c0001`, ...);
- `segment_id`, `start`, `end`: where it came from;
- `original`: the exact suspect substring;
- `unique`: whether it occurs exactly once in that segment (if false, do not use an id
  decision; provide a longer manual substring or leave it);
- `reasons`: e.g. mixed case, digits, symbol, version-like, or low ASR confidence;
- `segment_text`: the full segment for context;
- `status`: `pending`, `applied`, `verified`, or `dismissed`.

For higher accuracy, or when the candidate list is empty, page through the transcript:

```bash
$IGS transcript "$JOB_DIR" --offset 0 --limit 80
$IGS transcript "$JOB_DIR" --offset 80 --limit 80
```

Review every subtitle segment in context. Focus on:

- product names, model names, version numbers, commands, file names, UI labels;
- capitalization and spaces (e.g. `Claude` vs `cloud`, `Grok 4.6` vs `Grok 46`);
- recurring errors that belong in the user's glossary.

`report` is only a heuristic focus list; it is not a guarantee that all errors are found.

### 4. Verify screen text with frames (optional but recommended)

For technical terms in screen recordings, extract three frames around the segment:

```bash
$IGS frames "$JOB_DIR" --candidate c0007
# or
$IGS frames "$JOB_DIR" --segment 12
```

The output lists JPEG paths and timestamps. If the agent supports images, inspect them. Only
use text that is clearly visible and refers to the same thing the speaker is discussing.
If the agent is text-only, or the text is absent/occluded/ambiguous, leave the item pending.
Frames are written under the job's `frames/` directory, never uploaded by the CLI.

### 5. Apply decisions

Write a decisions JSON file (for example `$JOB_DIR/decisions.json`):

```json
{
  "decisions": [
    {"id": "c0003", "action": "replace", "suggested": "Claude"},
    {"id": "c0004", "action": "keep"},
    {"segment_id": 17, "original": "Grok 46", "suggested": "Grok 4.6"}
  ]
}
```

Rules for a replacement:

- for an id-based decision, `suggested` is the replacement for the candidate's `original`;
- for a manual decision, provide `segment_id`, `original`, and `suggested`; `original` must
  occur exactly once in that segment and must not be a fragment inside a longer English token
  (include surrounding words when needed);
- `action: "keep"` marks a candidate verified without changing text;
- do not use empty replacements; do not rewrite whole sentences.

Apply:

```bash
$IGS apply "$JOB_DIR" "$JOB_DIR/decisions.json"
```

The command validates every change and returns `applied`, `verified`, and `rejected` lists.
Fix or leave rejected items pending; never bypass validation by editing files.

### 6. Export

Choose the delivery format based on the user's destination. If the user did not say, default
to **SRT + VTT sidecar files, no burn**:

| User's goal | What to deliver | Command |
|---|---|---|
| Edit in Premiere / Final Cut / DaVinci / 剪映 | SRT | `export "$JOB_DIR" --format srt` |
| Play in a web page / HTML5 player | VTT | `export "$JOB_DIR" --format vtt` |
| Upload to a platform that accepts captions | SRT or VTT | `export "$JOB_DIR" --format srt,vtt` |
| Publish directly with captions baked in | Burned MP4 (fixed white/outline style in v0.1; companion SRT/VTT are also written with current defaults) | `export "$JOB_DIR" --burn` |
| Both edit and publish | Sidecars plus a burned MP4 | `export "$JOB_DIR" --burn` (default SRT+VTT plus MP4; use `--overwrite` only if files already exist) |

Ask this once at the final export step, after the transcript and review are ready and before
the first export — not at the start. If the user already stated a destination, do not ask
again; if they are unsure or do not answer, default to SRT + VTT. One short question is
enough: "这条字幕最终要用在哪里？剪映/剪辑软件、网页播放器、直接发视频，还是还不确定？"
Map their words ("发网站", "导入剪映", "直接发视频") to the choices above without making them
type technical flags. `--format` can be chosen at export time and overrides the job's stored
format; it does not require re-running transcription. Decide the delivery before the first
export if possible, because replacing existing outputs later requires `--overwrite`.

Write sidecar subtitle files (default SRT + VTT):

```bash
$IGS export "$JOB_DIR"
```

Use `--overwrite` only when replacing files this job already produced with the user's
agreement (for example, after applying more decisions to an already-exported job). Output naming (in the video folder unless `--output-dir` was used):

- `<video stem>.srt`
- `<video stem>.vtt`
- `<video stem>.subtitled.mp4` when `--burn` is used.

Before burning, make sure the source has no **burned-in** captions already: the CLI cannot
detect hardcoded captions. If the video already shows captions on screen, ask the user whether
to use a clean source or crop them out; otherwise two subtitle layers will overlap.

Burning subtitles:

```bash
$IGS export "$JOB_DIR" --burn --detach
# then poll until stage is complete or failed
$IGS status "$JOB_DIR"
```

Burning is a video re-encode and can take a long time on large files. Always use `--detach`
for it unless the video is very short. If the ffmpeg build lacks libass, tell the user that
SRT/VTT are available but burn-in requires a libass-enabled ffmpeg and
`IDEASGLOW_SUBTITLE_FFMPEG` or a system installation.

### 7. Report the result

When `stage` is `complete`, give the user the final file paths from `paths` / `last_export`,
state the language, and mention any pending/unresolved items. Do not claim absolute subtitle
accuracy; say what was reviewed and what was left for the user.

## Commands reference

| Command | Purpose |
|---|---|
| `doctor` | Check Python, dependencies, ffmpeg/libass, API-key presence, config paths |
| `run VIDEO [options] [--detach]` | Extract audio, transcribe, build review report. With `--auto`, also export (and `--burn` if requested) |
| `status JOB` | Job state (`stage`, `progress`, `error`, `paths`, worker alive) |
| `report JOB [--offset N --limit N --unresolved-only]` | Paged candidate list |
| `transcript JOB [--offset N --limit N --with-words]` | Paged transcript for proofreading |
| `frames JOB (--candidate ID | --segment N)` | Extract 3 JPEGs around a subtitle segment |
| `apply JOB DECISIONS.json` | Validate and apply replacement/keep decisions |
| `export JOB [--burn --overwrite --detach --format srt,vtt]` | Write final subtitles; burn optional |

All commands print JSON on stdout. Errors print a JSON `{"error": ...}` to stderr and exit
non-zero. `JOB` can be the job work directory or the original video path (which resolves to
its default work directory).

## Local vs API ASR

- **Local (default):** `faster-whisper` runs on the user's CPU/GPU. No API key, no audio
  upload. First run downloads the model. Quality is good for clear speech; add a glossary for
  product names.
- **OpenAI-compatible:** `--asr openai --asr-model whisper-1` (or another compatible model
  that returns timestamped segments). Set `IDEASGLOW_SUBTITLE_ASR_API_KEY` (or
  `OPENAI_API_KEY`). Audio is sent to the provider the user configured; the video still stays
  local.
- Local transcription uses overlapping chunks (default 20 minutes; API default 10 minutes),
  de-duplicates word timings at chunk boundaries, and caches each chunk so an interrupted job
  can resume.
- Hotwords and glossary files are JSON; see `examples/`. Glossary matching is
  case-insensitive and whitespace-tolerant.

## What v1 does not do

- No translation, dubbing, styled caption templates, or batch mode yet.
- No automatic VLM/OCR calls. Visual verification is opt-in through `frames` and the agent's
  own image capability.
- Burn-in uses one basic white-with-outline style; it is not a caption design tool.
- Candidate detection is heuristic. For important videos, read the transcript pages and use
  frames; do not rely only on the candidate list.

## Privacy boundary

Video, audio, frames, transcripts, and job state live in the local work directory. The only
data that leaves the machine in local mode is the agent's own model context (small reports and
paged transcript excerpts when you read them). With `--asr openai`, the extracted audio
chunks are sent to the configured ASR provider. No IdeasGlow server or account is involved.
