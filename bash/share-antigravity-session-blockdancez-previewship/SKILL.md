---
name: share-antigravity-session
description: Export a Google Antigravity session (visible Markdown Artifacts such as plan.md / walkthrough.md plus visible conversation messages from transcript.jsonl) into a sanitized, self-contained HTML page and deploy it with PreviewShip. Use when users ask to share an Antigravity session, publish brain/<id>/ plans or walkthroughs, or turn an Antigravity conversation into a shareable live URL.
license: MIT
metadata:
  author: PreviewShip
  version: "1.0.0"
  repository: https://github.com/blockdancez/PreviewShip
  docs: https://previewship.com/guides/deploy-previews-from-antigravity
  install: npx skills add blockdancez/PreviewShip --skill share-antigravity-session -g --yes
  installLocal: npx skills add blockdancez/PreviewShip --skill share-antigravity-session --yes
---

# Share Antigravity Session

## Requirements

Requires Python 3, Node.js >=20 for offline Markdown rendering (`marked.esm.js`) and the PreviewShip CLI (`npx -y previewship`). All parsing and sanitization happen 100% locally and offline before upload.

## When to use this skill

Use this skill when the user asks to:
- Share the current Google Antigravity session, `plan.md`, or `walkthrough.md` as a live URL.
- Export an Antigravity `<appDataDir>/brain/<conversation-id>/` workspace into a readable web page.
- Mentions `share-antigravity-session`, "分享 Antigravity 会话", "发布 Antigravity plan/walkthrough", or "导出 Antigravity 对话".

## Privacy & Sanitization (Hard Rules)

The bundled renderer (`scripts/render_antigravity_html.py`) enforces 100% sanitization before creating `index.html`:
- **Strips system prompts & rules**: `<system>`, `<system-reminder>`, `<user_rules>`, `AGENTS.md`, `SOUL.md`, `GEMINI.md`, `<environment_context>`, `<skills>`.
- **Strips hidden internal reasoning**: ignores `thought` / `thinking` / `reasoning` fields, blocks, and tags.
- **Strips raw tool outputs & environment dumps**: excludes tool calls, tool stdout/stderr, and `*_API_KEY=...` / `*_SECRET=...` / `*_PASSWORD=...` lines.
- **Redacts secret patterns**: replaces `ps_live_...`, `sk-...`, `ghp_...`, `Bearer ...`, and inline credential assignments with `[REDACTED]`.
- **Zero external CDNs**: outputs 100% self-contained HTML with no third-party scripts or fonts and strips local home paths.

Never defeat or bypass the sanitizer.

## Deployment Identity & Anti-Swallow Rules (Hard Rules)

1. **Zero-Key Instant 24h Preview**: `npx -y previewship deploy` works immediately **without** an API Key, publishing a 24-hour guest preview URL plus a browser `Claim URL` (`https://previewship.com/try#claim=...`).
2. **Always return BOTH URLs verbatim**: When `isGuest: true`, you **MUST** include both `previewUrl` and the exact `claimUrl` verbatim in your reply so the user can claim the preview (or run `npx previewship login` to auto-claim it from the terminal).
3. **Never overwrite unrelated projects**: Use the renderer-generated stable `PROJECT_NAME` by default. If PreviewShip reports a plan/project-count limit (`MAX_PROJECTS_EXCEEDED`), stop and report it—never rename `-n` to an existing unrelated project.

## Workflow

### 1. Resolve the skill directory

```bash
SKILL_DIR="<directory containing this SKILL.md>"
```

### 2. Render the Antigravity session to sanitized HTML

Auto-detect the latest local Antigravity session directory:

```bash
mkdir -p /tmp/antigravity-session-share
python3 "$SKILL_DIR/scripts/render_antigravity_html.py" \
  --current \
  --output /tmp/antigravity-session-share/index.html
```

Or pass an explicit `<appDataDir>/brain/<conversation-id>` directory (or a `transcript.jsonl` / fallback `transcript.json` file):

```bash
python3 "$SKILL_DIR/scripts/render_antigravity_html.py" \
  --session-dir "/path/to/brain/<conversation-id>" \
  --output /tmp/antigravity-session-share/index.html
```

### 3. Get the stable project name

```bash
PROJECT_NAME="$(python3 "$SKILL_DIR/scripts/render_antigravity_html.py" --session-dir "/path/to/brain/<conversation-id>" --print-project-name)"
```

### 4. Deploy with PreviewShip CLI (Zero-Key 24h Guest or Logged-In Persistent)

No API Key is required to start. If the user wants a persistent link, they can run `npx previewship login` at any time (browser PKCE sign-in automatically claims active 24h guest previews from the current workspace):

```bash
npx -y previewship deploy /tmp/antigravity-session-share/index.html -n "$PROJECT_NAME" --json
```

### 5. Return the result

Return:
- The live `Preview URL` (`previewUrl`).
- If `isGuest: true`, the exact `Claim URL` (`claimUrl`) verbatim + a note that `npx previewship login` claims it in one click.
- The local HTML path (`/tmp/antigravity-session-share/index.html`) and which Artifacts were included.

## Fallback Transcript JSON Shape

When no local `brain/<id>` directory is available, `--input` also accepts a JSON file:

```json
{
  "title": "Antigravity Session",
  "artifacts": [
    { "name": "plan.md", "content": "# Plan\n- Step 1" }
  ],
  "messages": [
    { "role": "user", "content": "Review the layout and build a prototype." },
    { "role": "assistant", "content": "Here is the implementation walkthrough." }
  ]
}
```
