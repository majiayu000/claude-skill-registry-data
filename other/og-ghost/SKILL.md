---
name: og-ghost
description: >
  Dual-tool skill integrating Agent Reach (web browsing/scraping) + Ghost
  Downloader 3 (multi-protocol downloading). Route user requests to the
  right tool automatically — browse with Agent Reach, download with Ghost.
metadata:
  version: 1.0.0
  tools:
    - agent-reach v1.5.0 at ~/.local/bin/agent-reach
    - Ghost Downloader 3 at _tools/Ghost-Downloader-3/
---

# OG Ghost — Agent Reach + Ghost Downloader

## Tool locations

| Tool | Path | Type |
|------|------|------|
| Agent Reach | `~/.local/bin/agent-reach` | CLI — browsing, scraping, search |
| Ghost Downloader 3 | `_tools/Ghost-Downloader-3/` | Python/Qt GUI — downloads |
| Jina Reader | `https://r.jina.ai/` | Web page reader (via Agent Reach) |

---

## Agent Reach — web browsing & search

Used when the user says: **browse, read, check, search, scrape, look up, fetch URL, get page**.

### Read a web page
```bash
curl -s "https://r.jina.ai/URL" -H "User-Agent: agent-reach/1.0"
```

### GitHub repos / issues / PRs
```bash
gh repo view owner/repo --json name,description,url
gh issue list -R owner/repo --limit 10
gh pr view <number> -R owner/repo
```

### Search (Bilibili, RSS, V2EX)
- Bilibili search: `curl -s "https://api.bilibili.com/x/web-interface/search/all/v2?keyword=..." -H "User-Agent: Mozilla/5.0"`
- RSS: `curl -s "https://r.jina.ai/RSS_URL" -H "User-Agent: agent-reach/1.0"`
- V2EX: `curl -s "https://www.v2ex.com/api/v2/topics/hot.json" -H "User-Agent: agent-reach/1.0"`

### Transcribe audio/video
```bash
agent-reach transcribe <url-or-file>
```

### Check Agent Reach status
```bash
agent-reach doctor
```

---

## Ghost Downloader 3 — downloads

Used when the user says: **download, save, grab, fetch file, get video, download media**.

### Launch GUI
```bash
cd _tools/Ghost-Downloader-3
python Ghost-Downloader-3.py
```

This opens the full Ghost Downloader GUI with support for:
- **HTTP/HTTPS** — IDM-style intelligent chunking
- **Magnet / BitTorrent** — via libtorrent
- **FTP**
- **M3U8 / MPEG-DASH** — with live stream recording + real-time decryption
- **YouTube** — up to 4K/HDR, subtitles, playlists
- **Bilibili** — videos, playlists
- **GitHub releases** — with mirror acceleration
- **HuggingFace models** — with mirror acceleration
- **eD2k**

### Browser extension
The companion browser extension is at `_tools/Ghost-Downloader-3/browser_extension/app/`. It sniffs page media, takes over browser downloads, and controls Ghost Downloader tasks without leaving the browser.

### aria2 RPC interface
Ghost Downloader 3 exposes an aria2-compatible RPC interface on localhost (configurable port). Third-party tools can push tasks via:

```bash
# Example: push a download via aria2 RPC
curl -X POST http://localhost:PORT/jsonrpc \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","id":"1","method":"aria2.addUri","params":[["URL"]]}'
```

### Direct downloads (when Ghost GUI isn't needed)
For quick/small downloads without launching the GUI, use system tools:
```bash
# Single file
curl -L -o <filename> <URL>

# YouTube video (if yt-dlp is installed)
yt-dlp -o "%(title)s.%(ext)s" <URL>

# aria2 (multi-connection)
aria2c -x 4 -s 4 <URL>
```

---

## Routing logic

| User says | Tool |
|-----------|------|
| "browse/read/check/look up [URL]" | Agent Reach via Jina Reader |
| "search the web for [query]" | WebSearch tool (built-in) or Agent Reach |
| "download/save/grab [URL]" | Ghost Downloader (launch GUI or suggest user paste URL) |
| "download this video/YouTube/Bilibili" | Ghost Downloader (handles YouTube/Bilibili natively) |
| "download [file] via torrent/magnet" | Ghost Downloader (libtorrent engine) |
| "transcribe [audio/video]" | Agent Reach transcribe |
| "check repo/issue/PR on GitHub" | Agent Reach + `gh` CLI |
| "sniff media on this page" | Ghost Downloader browser extension |
| "fast download / multi-thread" | Ghost Downloader (intelligent chunking) |

---

## Quick reference — common workflows

### Browse a page and extract content
```bash
curl -s "https://r.jina.ai/TARGET_URL" -H "User-Agent: agent-reach/1.0" | head -200
```

### Download a file via Ghost
```bash
cd _tools/Ghost-Downloader-3 && python Ghost-Downloader-3.py
```
Then paste the URL into Ghost's "New Task" dialog.

### Download a YouTube video
Suggest the user: open Ghost Downloader → New Task → paste YouTube link → select quality.
Or if yt-dlp is available:
```bash
yt-dlp -f "bestvideo+bestaudio" <URL>
```
