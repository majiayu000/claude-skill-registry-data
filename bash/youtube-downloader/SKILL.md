---
name: youtube-downloader
description: "Download YouTube videos and playlists with yt-dlp."
version: 1.2.1
author: Hermes Agent
license: MIT
platforms: [windows, linux, macos]
metadata:
  hermes:
    tags: [youtube, yt-dlp, downloader, playlist, queue]
---

# YouTube Downloader Workflow

## When to Use

Use when the user asks to download a YouTube video or playlist and the relevant downloader project is available. This skill bundle does not include `downloader.py` or the `youtube_downloader` package; verify the actual project and entry point before claiming it can run.

Use the project Python CLI for downloading individual YouTube videos with yt-dlp.

## Project conventions

- Entry points: `python downloader.py` (compatibility shim) and installed `download` command.
- Code lives in `youtube_downloader/` package; CLI is `youtube_downloader.cli.main`.
- Runtime dependency: `yt-dlp`. Python 3.10+.
- Verify the wrapper with `Get-Command download` or locate its actual script first. Having yt-dlp alone does not provide the queue commands. For editing jobs confirm the destination with the user, run from `<footage folder>/_work/<job>/` so queue state stays there, and set the output directory explicitly to the footage folder. Use an absolute wrapper path in the examples below.
- Batch limit: up to 22 unique HTTP(S) YouTube URLs per run; playlist URLs expand to individual videos before limit/dedup/queue.
- Queue state: `.download_queue.json` in working directory. `--resume` resumes pending/failed items in original output folder. See `references/queue-format.md` for schema.
- Cookies: do not read a browser cookie store or use account credentials unless the user explicitly authorizes cookie-based access for this download. Prefer public, unauthenticated access. A `cookies.txt` file may contain session secrets; never print, copy, stage, or expose it.
- Playlists: `playlist?list=...` expands to individual videos before validation, queue creation, and batch limit.
- Output dir flag: `--output-dir <path>` sets queue output_dir.
- Windows paths: pass native Windows paths (e.g. `G:/My Drive/...` or `G:\My Drive\...`) or use `--output-dir` / `-P`. Never pass Git Bash POSIX-style paths like `/g/...` to Windows yt-dlp; Windows executables do not translate `/g` to `G:\` and will write to relative paths such as `D:\g\...`.

## Procedure

1. Confirm the downloader project exists and read its local instructions. If `downloader.py` and `youtube_downloader/` are absent, stop and report the missing dependency. Check for an existing queue before starting a new batch.
   ```bash
   cat .download_queue.json
   ```
   If pending items exist, CLI prompts to resume. For non-interactive runs use `--resume`.

2. Expand playlists before validation.
   CLI does this internally via `_expand_urls` -> `is_playlist_url` -> `resolve_playlist`. Do not pre-filter URLs; let CLI expand.

3. Start download.
   ```bash
   python downloader.py [--no-update] [--resume] [--output-dir <path>] <URL...>
   ```
   For a playlist:
   ```bash
   python downloader.py https://www.youtube.com/playlist?list=PL...
   ```

4. Resume interrupted run.
   ```bash
   python downloader.py --resume
   ```
   Queue tracks per-item status `pending` / `completed` / `failed`. Completed items are skipped on resume.

5. Monitor progress.
   ```bash
   read_file .download_queue.json
   ```
   Or tail terminal output for `[OK]` / `[FAIL]` summary.

## Pitfalls

- Existing queue blocks new batch. CLI prompts "Found unfinished download session... Resume? [Y/n]". In headless mode, clear queue or use `--resume`. Clear by removing `.download_queue.json`.
- In Multica wait for the download in the current run. On interruption verify the queue destination before resuming.
- Playlist expansion happens before validation. Validation errors after expansion are per-video, not per-playlist URL.
- Video unavailable errors are permanent for that session. yt-dlp reports `ERROR: [youtube] <id>: Video unavailable`. Queue marks item `failed`. Re-trying will fail again unless video becomes available.
- Do not enable browser-cookie extraction as an automatic fallback. If public access fails and the user has not explicitly approved cookie access, stop and ask before using account credentials.
- Output directory is stored in queue. Changing `--output-dir` on resume is ignored; output_dir comes from queue_data. To change destination, clear queue and start fresh.
- CLI updates yt-dlp by default. Use `--no-update` to skip update check.
- Concurrent downloads and claim files: when downloading footage (especially under `@everyone` tasks), only ONE agent may execute the download. All agents must check running processes and claim files (e.g. `_DOWNLOADING_by_<agent>.txt` in destination) before starting. Multiple concurrent downloaders writing to the same destination cause duplicate files, partial `.part` files, and severe disk/cloud bloat (measured: 7 parallel downloads created ~110 GB of duplicate files).

## User preferences

- Reply in Thai for user-facing summaries, keep code/paths/literals in English.
- Report status as `path:line` style when referencing code, not full file dumps.
- Prefer continuous execution over repeated confirmation. If queue exists, assume resume unless user cancels.
- Announce queue progress in Thai and keep per-item URLs/status in English.
- When playlist is provided, expand via CLI automatically; do not manually list video IDs.
