---
name: ffmpeg-skill
description: "Use the complete bundled ffmpeg-skill suite to edit video and audio with natural-language FFmpeg workflows, including cutting, joining, captions, vertical formats, and the bundled MCP server."
metadata:
  author: "devcui"
  version: "1.0.0"
---

# ffmpeg-skill complete upstream suite

This directory is a complete upstream ffmpeg-skill v5.6.8 repository at commit `feeee9ae766151b5581763a0d37be8625de762d4`, not a rewritten guide. All upstream files keep their original contents; the only local additions are this root entry file and [UPSTREAM.md](UPSTREAM.md).

Start with the upstream [ffmpeg-skill guide](skills/ffmpeg-skill/SKILL.md) and the upstream [README](README.md) for installation, command examples, and MCP setup. The project includes a Rust CLI and MCP server.

- Use it for cutting, joining, captioning, speech cleanup, vertical reformatting, compression, and verification of edited media.
- Treat downloaded or untrusted media as hostile input; follow the upstream skill's sandbox and credential-isolation requirements when processing it.
- License: MIT. See [LICENSE](LICENSE).

## Related skills

- `scrapling` for fetching pages and media references when a source needs web retrieval.
- `evidence-and-troubleshooting` for verifying outputs and diagnosing failures.
