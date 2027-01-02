---
name: douyin-transcript
description: Download a Douyin (抖音) video without the watermark and transcribe its speech with Whisper. Use when the user pastes a v.douyin.com link or 复制打开抖音 share text and wants the transcript, 文案, 字幕, a summary (总结) or the video file.
---

# Douyin transcript

`scripts/douyin-transcript.py` (a uv script, needs `uv` and `ffmpeg`) does the deterministic part:
short link → video id → public iesdouyin.com share page → video with no watermark → 16 kHz audio
→ whisper-ctranslate2 (turbo, CPU int8, 32 threads, temperature 0). No login or cookies.
`--help` lists the options. Keep the default `--threads`: another count can change a few words.

## Steps

### 1. Run the script on supermicro

The script runs on supermicro (CPU only, no GPU), and the output lands in
`/mnt/hdd02/douyin-transcript/douyin-<video id>/` there, unless the user names another folder.
Pass only the `https://v.douyin.com/…/` URL from the share text, so the remote shell has no
Chinese text or quotes to parse. Run it in the background: a 12-minute video takes about 3 minutes.

```bash
ssh supermicro '~/.agents/skills/douyin-transcript/scripts/douyin-transcript.py \
  --out-dir /mnt/hdd02/douyin-transcript https://v.douyin.com/XXXX/'
```

On supermicro itself, drop the `ssh` wrapper. Read and write the output files over `ssh
supermicro` in the later steps (`cat` to read, `cat > file` with a heredoc to write).

If supermicro is unreachable (a company host, or supermicro is down), run the same command locally
with `--out-dir /tmp/douyin`, and tell the user where the output is.

Output: `video.mp4`, `info.json` (caption `desc`), `audio.txt`, and `.srt` / `.vtt` with
timestamps. A re-run skips the files already there.

For a language other than Mandarin, pass `--language` and a matching `--prompt`. When the caption
names products, people or English terms, add them to `--prompt` (`"以下是普通话的句子，使用简体中文和标点符号。Codex、领英、H1B。"`):
Whisper spells them right more often.

Done when `audio.txt` exists. If the script exits with "no play_addr" or "download too small",
the video is private or deleted, or Douyin changed the endpoint: tell the user, and try `yt-dlp`
only if they ask.

The script finds stretches with speech but no text, transcribes them again and prints each one as
`gap A-B s`. It cannot see a few words lost where two 30-second windows meet: step 3 catches those.

### 2. Read the burned-in subtitles

Most Douyin videos have subtitles in the picture. Run this on the same host, after step 1:

```bash
~/.agents/skills/douyin-transcript/scripts/subtitle-ocr.py <folder>/video.mp4
```

It writes `subtitles.txt` (`seconds<TAB>text`) in the same folder; a 20-minute video takes about 2
minutes. Exit code 3 means the video has no burned-in subtitles: go on with `audio.txt` alone.

### 3. Clean the transcript

Rewrite `audio.txt` into `transcript.md` in the same folder: paragraphs, full-width punctuation, and
every clear error fixed. Compare it with `subtitles.txt` from start to end:

- The subtitles have a sentence that Whisper lacks: add it.
- They disagree on a word: the subtitles are usually right on names, terms and numbers. OCR has its
  own errors (儿百 for 几百), and creators mask some words (报S for 报税, BX for 保险): write the word
  the speech has.
- `subtitles.txt` skips a stretch, or has a line of garbled Latin text from the picture: use Whisper.

Use the caption in `info.json` as context for names and topics. Whisper errors seen before:

| Whisper wrote | Meant |
|---|---|
| 零上, 零音, 零 | 领英 (LinkedIn) |
| Kodax, Codex XGBT | Codex, Codex 和 ChatGPT |
| HMB, HRB | H1B |
| cover layer | cover letter |
| Cainbus, Server Molar | CAN bus, servo motor |
| 事业 (in 失业 context) | 失业 |

Fix only what the subtitles or the context make certain. Mark each guess with `[?]` so the user sees
it. Done when every line of `subtitles.txt` that is speech is in the transcript, and every sentence reads as natural Chinese or carries a `[?]`.

### 4. Summarize

Write `summary.md` in the same folder for every video, in the language the user writes to you:

- **Thesis**: the video's main claim, in one sentence.
- **Points**: each method, step or lesson the speaker gives, in the video's order, with the concrete
  details (tools, numbers, dates, examples) that make it usable. Mark a point with its `.srt`
  start time when the user may want to jump to it.
- **Offers**: what the speaker promises elsewhere (templates, files, a fan group, a next episode),
  and where they say it is.

Summarize what the speaker says, with your own view kept out of it. Done when every section of
the transcript maps to a point, a thesis line or an offer.

### 5. Report

Give the user the summary, the cleaned transcript, the folder path, and the
caption's title line. When only a summary was asked for, give the summary and point to
`transcript.md`. When the
output stayed under `/tmp`, say the OS may clean it up.
