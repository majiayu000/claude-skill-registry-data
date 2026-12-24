---
name: youtube-download
description: "Use when a YouTube video must land on disk, verified."
version: 1.0.0
author: OpenAmer Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  openamer:
    tags: [YouTube, yt-dlp, download, ffmpeg, whisper, media]
    related_skills: [youtube-content]
prerequisites:
  commands: [yt-dlp, ffmpeg]
---

# YouTube Download (yt-dlp)

## overview

`youtube-download` moves videos or whole queues from YouTube to local disk and
**proves** what landed: full duration, right resolution, right audio language.
It is written from a real run on a slow Windows link where naive `yt-dlp` calls
failed four different ways (403 on the audio track, localized titles, an
`en-US` audio label on a German dub, a `--download-sections` hang).

## when to use

The user says "download this video / these 10 videos", gives a search URL, a
channel, or asks for a queue that must survive a reboot.

Not for: transcript or summary work (use `youtube-content`).

## Deliver first, verify in the background

The request is a TRANSFER, not a research report. In one real session the first
byte arrived 25 minutes in, after candidate screening, and the user cut in with
*"hmmm, was machst du, ich wolte nur 10 beste filme von youtube"*.

1. Pick ONE plausible source per item (a search hit plus a duration window is
   enough) and start `yt-dlp` **immediately**.
2. Run the language/quality verification while it downloads - it reads the same
   bytes you are fetching anyway.
3. Report a short status line with real numbers (MB loaded, ETA); never a long
   silent stretch of tool calls.

A pre-check is only worth it when a wrong pick costs hours (10 films x 4 GB):
then one flat search per item, at most 3 candidates, no `-F` dumps.

## Silent films have no dub

If the user demands German audio and the candidate is from the silent era
(Nosferatu 1922, Metropolis 1927, The General 1926), it has only intertitles and
music - Whisper returns `la` there. Swap in German-language SOUND originals
(M - Eine Stadt sucht einen Moerder 1931, Das Testament des Dr. Mabuse 1933,
Der blaue Engel 1930) instead of delivering intertitles as "deutsch".

## setup

Prereqs: `yt-dlp` and `ffmpeg` on PATH (Windows: `winget install Gyan.FFmpeg`).
Check with `yt-dlp --version && ffmpeg -version | head -1`. Public videos need
no login; age-restricted or members-only ones need `--cookies-from-browser chrome`
(never paste cookies into the chat). `faster-whisper` is optional and only used
by the audio-language proof.

## installation

```bash
python -m pip install -U yt-dlp
python -m pip install faster-whisper      # only for the audio-language proof
yt-dlp --version && ffmpeg -version | head -1
openamer skills list | grep youtube-download   # confirm the skill is loaded
```

## usage

### 1. Find the videos

Single video: take the 11-char id from any URL form (`watch?v=`, `youtu.be/`,
`/shorts/`).

Search (top N; flat mode carries no upload dates):

```bash
yt-dlp "ytsearch5:<query>" --flat-playlist \
  --print "%(id)s|%(duration)s|%(channel)s|%(title)s"
```

**Newest-first** - the search page sorts by upload date with `sp=CAI%3D`:

```bash
yt-dlp --flat-playlist --print "%(id)s" \
  "https://www.youtube.com/results?search_query=<query>&sp=CAI%3D"
```

Resolve dates per candidate (~3-8 s each, batch ~20):

```bash
yt-dlp --skip-download --print "%(upload_date)s|%(duration)s|%(channel)s|%(title)s" \
  "https://www.youtube.com/watch?v=<id>"
```

Sort by `upload_date` desc, take N. Skip channel/topic entries whose duration is `NA`.

### 2. Pick the format (quality ladder)

```bash
yt-dlp -F "https://www.youtube.com/watch?v=<id>"
```

```bash
yt-dlp -f "bv*[height<=720][protocol^=http]+ba[protocol^=http]/bv*[height<=720]+ba/b" \
  -S "res,tbr" --merge-output-format mp4 -o "<Dest>/<name>.%(ext)s" "<url>"
```

- `height<=720` (or 1080) caps resolution; `-S "res,tbr"` takes the highest
  bitrate inside that cap.
- `[protocol^=http]` keeps you on DASH/HTTPS. The `m3u8` rows YouTube labels
  **"Premium"/"Untested"** advertise 4-6 Mbps and ~1.4 GB, then deliver the same
  ~300 kbps as the HTTPS row at a third of the throughput and with more 403s.
- `~` in the size column is an estimate, never a fact. Trust `ffprobe` later.

### 3. Download with retries and resume

```bash
yt-dlp --no-warnings --continue --no-playlist --retries 8 --fragment-retries 8 \
  -f "<selector>" -S "res,tbr" --merge-output-format mp4 \
  -o "<Dest>/<name>.%(ext)s" "https://www.youtube.com/watch?v=<id>"
```

- **`HTTP Error 403: Forbidden`** is common and transient. Retry the identical
  command up to 3-4 times with a 20-25 s pause. Do **not** switch `player_client`:
  `tv`, `mweb`, `ios`, `web_safari` answer "Requested format is not available".
- **Video landed, audio 403'd**: keep the `.fNNN.mp4`, fetch the audio alone via
  a fallback chain (`140/251/250/249/ba`) and merge yourself:
  ```bash
  ffmpeg -v error -y -i video.f232.mp4 -i audio.m4a -c copy -movflags +faststart out.mp4
  ```
- **Queues that must survive a reboot**: ready-made `scripts/yt_queue.py`
  (`python yt_queue.py list.json [out_dir] [max_height]`, list entries
  `{"file": "<stem>", "id": "<11-char id>"}`) walks the list, writes
  `progress.json` after every item, skips finished files. Pair it with a
  `no_agent` cron watchdog (every 15-30 min) that (a) stays quiet when all items
  are `done`, (b) restarts the queue when no process has the queue script in its
  command line, (c) prints one status line. `--continue` makes the restart
  idempotent. Detect double starts by scanning process command lines, not by
  trusting a lock file. Two platform rules: the `cronjob` tool requires the
  watchdog script **relative to `~/.openamer/scripts/`** (an absolute path is
  rejected), and "stop the downloads" means kill the queue **and** remove the
  cron job - otherwise it restarts itself on the next tick. Clean the `.part`
  files too.
- **Never use `--download-sections`** for spot checks: against YouTube it hangs
  until ffmpeg is killed (exit 143 after 2 min). The full audio track is the
  cheapest verification unit.
- Measure throughput from the first 30 s of a real download before promising an
  ETA. 0.4-0.6 MB/s means ~9 h for 20 GB: prefer 720p over 1080p and say the
  ETA out loud.

## verification

```bash
ffprobe -v error -show_entries stream=codec_type,codec_name,width,height,channels \
  -show_entries format=duration,size -of default=nw=1 "<file>"
```

Check: duration matches YouTube (±1 s), exactly one video + one audio stream,
resolution equals the requested height.

**Audio language is the one thing you cannot read off metadata:**

- `automatic_captions` holds an entry for *every* language (auto-translated) -
  no evidence of the audio language.
- yt-dlp's `[en-US] original` label is unreliable too: a German-dubbed upload was
  tagged `en-US original` and the speech was German.
- Titles and descriptions are localized by YouTube - a German title proves nothing.

Prove it with speech recognition:

```bash
python SKILL_DIR/scripts/check_audio_language.py "<file-or-url>" 900 1500 2400
```

`faster-whisper` (`base`, `int8`, CPU) transcribes a 40 s slice per timestamp. A
real dialogue slice returns the language with probability >= 0.9. Slices at
0.4-0.5 with empty or repetitive text are music/no-dialogue stretches, not a
language switch.

## pitfalls

- **Never name a helper script `inspect.py`** in your working directory: it
  shadows the stdlib module and `import faster_whisper` dies inside `av`/`cv2`.
- Two `python` processes with the same command line can be one run: the venv
  launcher re-execs the base interpreter. Compare `ppid` before "fixing" a duplicate.
- Filenames: strip `\ / : * ? " < > |`, cap at ~70 chars, keep an ordinal prefix
  (`01 - ...`) so the queue order is visible in the folder.
- Windows/Git-Bash: pass absolute script paths as `C:/...`; `/c/...` reaches the
  interpreter as `C:\c\...` and dies with "No such file".
- Do not delete a `.part` on retry - that is the resume data.
- **When `--continue` answers `403` right after `Resuming download at byte ...`**:
  the partial is bound to an expired token. Delete the `.part`/`.ytdl` files and
  start that item from zero; the resume path is dead for this item.
- A foreground `terminal` timeout kills `yt-dlp` mid-item; the same partial then
  trips the 403 above. Run long items as a background process, never in the
  foreground with a short timeout.
- `write_file` payloads above ~2.5 KB can land truncated (literal `[truncated]`
  in the file) - keep helper scripts small or write them in two pieces.
- Field-tested recipes (whisper snippet, timing table, verified German-audio
  list): `references/yt-dlp-proof-recipes.md`,
  `references/verified-german-audio.md`.

## troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| `HTTP Error 403: Forbidden` at download start | rotated googlevideo token | retry 3-4x, 20-25 s pause |
| video done, audio 403 | token expired mid-merge | download audio alone + `ffmpeg -c copy` |
| "Requested format is not available" | non-default `player_client` | drop `--extractor-args`, use the default |
| `--download-sections` never returns | ffmpeg hangs on YouTube ranges | drop the flag, fetch the full audio track |
| transcript empty, lang prob ~0.4 | music/no-dialogue slice | sample another timestamp |
| `AttributeError` in `av`/`cv2` | local `inspect.py` shadows stdlib | rename the file |

## Exit criteria

File exists; `ffprobe` shows full duration, expected height and an audio stream;
audio language proven by transcription (or explicitly reported as unverified);
for queues, `progress.json` says every item `done`.
