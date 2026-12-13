---
name: fast-download
version: "1.0.0"
user-invocable: true
description: "Fast large-file downloads via aria2c for agents. Default: execute a foreground download with HTTP Range probe, resume, checksum when digest known, and explicit output path; BT path for magnet or .torrent. Advice-only when the user wants commands only or the environment cannot run installs. Triggers: 「快速下载」「下载大文件」「加速下载」「aria2 下载」「磁力下载」「下种子」 / fast download, download large file, download acceleration, aria2 download, magnet download, torrent download. Do NOT use for: Jira attachments (jira-read), unpack or extract of local archives (unbox-anything), HTML page research (effective-web-research), temporary download cleanup (session-cleanup)."
---

# fast-download

Agent-driven accelerated downloads for large HTTP(S) / FTP artifacts and BitTorrent inputs. Runs **aria2c only** in the foreground: probe, execute (or advise), verify when a digest exists, and report the landed path.

**Operating mode:** Execute the download by default when the user supplies (or confirms) a target URL or torrent and an output path. When the user asks only for the recommended command or parameters, or when the host cannot run package installs or shell commands, output the selected template from [reference.md](reference.md) and stop without claiming the file landed.

## Iron Rules (read first, every time)

1. **aria2c only.** All download execution under this skill uses `aria2c`. If it is missing, print install commands from the Prerequisites table and **stop**. Do not substitute wget2, axel, curl, mwget, or another downloader.
2. **Explicit output path.** Before starting, know the full output file path (file for HTTP/FTP; directory or file name policy for BT as in reference). If the user did not give one, ask. If the path already exists, ask whether to resume into it, rename, or abort before writing.
3. **Secrets off argv.** Cookies, bearer tokens, and passwords must not appear as plaintext in the shell command string. Use a mode-restricted aria2 `--conf-path` (with `header=` lines) and/or `--load-cookies`. Do not expand secrets into `--header=...` on the command line.
4. **Foreground one-shot.** Run `aria2c` in the foreground until exit. Do not start the aria2 daemon or JSON-RPC for this skill.
5. **Range before multi-connection (HTTP).** Probe `Accept-Ranges` and a small Range request before raising `-x`/`-s`. Without usable byte ranges, use `-x1 -s1` and do not claim multi-connection speedup.
6. **Checksum when known.** When the user or source provides a supported digest (e.g. SHA-256), pass `--checksum=` or verify after download. Do not report success if verification fails.

## Prerequisites

**Engine: `aria2c` only.**

| Platform | Install command |
|----------|-----------------|
| macOS | `brew install aria2` |
| Linux (Debian/Ubuntu) | `sudo apt install aria2` |
| Linux (Fedora/RHEL) | `sudo dnf install aria2` |
| Windows | `winget install -e --id aria2.aria2` (or `scoop install aria2` / `choco install aria2`) |

macOS, Linux, and Windows are first-class. Check PATH with `command -v aria2c` (Unix) or `Get-Command aria2c` (Windows PowerShell). On failure, show the row for the detected platform (plus Windows fallbacks in [reference.md](reference.md#install)) and stop. After a Windows install, open a **new** terminal before re-checking PATH.

Install table and extra flags live in [reference.md](reference.md#install).

## The Workflow (HTTP primary, BT secondary)

Run these steps in order. Command templates and the decision tree are in [reference.md](reference.md).

### Step 1 — Prerequisite check

Confirm `aria2c` is on PATH (Unix: `command -v aria2c`; Windows PowerShell: `Get-Command aria2c`). If not, print install commands for the detected OS and stop (unless advice-only mode: still print install + the template, do not claim success).

### Step 2 — Clarify output path

Resolve the absolute output path for the artifact. For HTTP(S)/FTP this is the **file** path (including filename). For magnet or `.torrent`, confirm output **directory** and optional display name per reference.

If the path is missing, ask before Step 3. If the file already exists, confirm resume (`aria2c -c`), a new name, or abort.

### Step 3 — Classify input

| Input | Path |
|-------|------|
| `http://` / `https://` / `ftp://` URL | HTTP primary workflow (Steps 4–7) |
| `magnet:?…` URI | BT secondary (Step 5 BT); quote the full URI |
| Local `.torrent` file | BT secondary (Step 5 BT) |
| Jira attachment, HTML page research, unpack request | Stop: route per **Boundaries** below |

Optional FTP follows the HTTP probe and aria2 rules unless the server clearly rejects Range (then single-connection).

### Step 4 — Probe Range (HTTP only)

Before choosing `-x`/`-s`, probe with a **GET** tiny Range (discard body) and confirm **206** plus `Content-Range`. HEAD may pre-check `Accept-Ranges` but MUST NOT alone decide multi-connection — if HEAD fails or is inconclusive, fall back to GET Range before choosing `-x1 -s1`.

On Windows PowerShell use **`curl.exe`** (not the `curl` → Invoke-WebRequest alias). Templates: [reference.md](reference.md#http-range-probe).

If probe returns **429**, query-parameter signed URLs, or very short TTL signatures, plan for **`-x4 -s4`** instead of the default 8. If Range is missing or the server returns **200** for the Range request, use **single connection** (`-x1 -s1`).

### Step 5 — Run aria2c

**HTTP(S)/FTP (Range OK, default tune):**

```bash
aria2c -c -x 8 -s 8 -k 1M -d "<dir>" -o "<filename>" "<url>"
```

Use `-x1 -s1` when Step 4 found no Range. Lower to `-x4 -s4` on 429 or short-lived signed URLs. Multiple mirrors: one `-d`/`-o` target, multiple URL arguments (see reference).

**BT (magnet — quote the URI):** use the template in [reference.md](reference.md) (quote the full magnet). On **Windows PowerShell**, always double-quote the magnet and any `-d`/`-o` path with spaces. For a `.torrent` file, pass the torrent path instead. Metalink is documented briefly in reference; prefer HTTP when both exist.

Supply auth via `--conf-path` / `--load-cookies` per Iron Rule 3. Pass `--checksum=TYPE=DIGEST` when the user provides a digest.

Wait for foreground exit. On non-zero exit, report stderr summary and whether partial files remain for resume.

### Step 6 — Verify

If a digest was provided, confirm aria2 checksum validation succeeded or run an explicit verify step documented in reference. If no digest was provided, success is a clean `aria2c` exit and an on-disk file at the declared path; state that checksum was skipped.

### Step 7 — Report

Report: final path, byte size (`stat` or equivalent), probe outcome (multi vs single connection), checksum result, and whether the run was execute vs advice-only.

## Boundaries

Route these elsewhere; do not stretch this skill:

| User intent | Use instead |
|-------------|-------------|
| Download Jira issue attachment | `jira-read` |
| Unpack or inspect a landed archive/installer/image | `unbox-anything` |
| Fetch and research HTML pages or documentation | `effective-web-research` |
| Delete temporary download directories from a session | `session-cleanup` |

## Reference

Decision tree, full command templates (single-connection, checksum, multi-mirror, BT), install notes, and pitfalls: [reference.md](reference.md).