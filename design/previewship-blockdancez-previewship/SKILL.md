---
name: previewship
description: Publish static build directories (dist/build/out/.output/public), single React .tsx/.jsx components, HTML, Markdown, or PDF files to instant live PreviewShip URLs—plus compare 2–6 parallel agent worktrees side-by-side with Worktree Arena and post links to GitHub PRs. Works out of the box across Orca, T3Code, Google Antigravity, Conductor, Superset, Claude Code, OpenAI Codex, Cursor, and OpenCode with zero API key required for 24-hour guest previews.
license: MIT
metadata:
  author: PreviewShip
  version: "1.2.0"
  repository: https://github.com/blockdancez/PreviewShip
  docs: https://previewship.com/docs
  install: npx skills add blockdancez/PreviewShip --skill previewship -g --yes
  installLocal: npx skills add blockdancez/PreviewShip --skill previewship --yes
---

# PreviewShip — Universal ADE & Multi-Worktree Preview Deployment

Deploy browser-ready frontend builds and single files to shareable HTTPS preview URLs directly from any Agentic Development Environment (ADE) or coding agent: **Orca, T3Code, Google Antigravity, Conductor, Superset, Claude Code, OpenAI Codex, Cursor, and OpenCode**.

## Quick Install

```bash
npx skills add blockdancez/PreviewShip --skill previewship -g --yes
```

Optional Remote HTTP MCP (renders interactive `ui://previewship/deploy-card` QR & Claim cards in MCP Apps hosts):
- Endpoint: `https://api.previewship.com/mcp`
- stdio MCP: `npx -y previewship-mcp`

## Supported Inputs

- **Static build folders**: `dist`, `build`, `out`, `.output/public`, or any static directory containing `index.html`.
- **Single files**: `.tsx`, `.jsx` (offline bundled with React, Lucide React, Recharts, Tailwind utilities), `.html`, `.md` / `.markdown`, `.pdf`.
- **Important**: PreviewShip hosts static artifacts—it does **not** run `npm install` or build raw source repositories remotely. For React, Vue, Vite, Next.js, Astro, Svelte, or Nuxt projects, run the framework build command locally first, then deploy the generated output directory.

## Core Workflows

### 1. Instant Zero-Key 24h Preview (Default)

No signup or API Key is required to start. Running `deploy` from the same directory updates the same preview URL in place:

```bash
# Auto-detect dist / build / out / .output/public
npx -y previewship deploy --json

# Explicit build folder or single file (.tsx / .html / .md / .pdf)
npx -y previewship deploy ./dist --json
npx -y previewship deploy ./Chart.tsx --json
npx -y previewship deploy ./report.html --json
npx -y previewship deploy ./README.md --json
npx -y previewship deploy ./spec.pdf --json
```

### 2. Multi-Worktree Isolated Previews (`--worktree`) & GitHub PR Comments (`--gh-pr`)

In multi-worktree ADEs (Orca, T3Code, Conductor, Superset, Antigravity), pass `--worktree` so each branch gets its own deterministic `<repo>-<branch>` project identity without colliding with other branches:

```bash
# Deterministic <repo>-<branch> preview URL (ignored if -n/--name is explicitly passed)
npx -y previewship deploy ./dist --worktree --json

# Deploy current worktree and post the live link to the branch's GitHub PR (non-blocking if gh is unavailable)
npx -y previewship deploy ./dist --worktree --gh-pr --json
npx -y previewship deploy ./dist --worktree --gh-pr 42 --json
```

### 3. Worktree Arena — Side-by-Side Parallel Agent Comparison (`previewship arena`)

Compare 2 to 6 parallel agent worktrees or existing PreviewShip URLs in one responsive Split View / Focus Tab link (with Desktop 100% / Tablet 768px / Mobile 390px viewport toggles):

```bash
# Deploy local build folders automatically and assemble one Arena URL
npx -y previewship arena \
  --entry "Claude=../wt-claude/dist" \
  --entry "Codex=../wt-codex/dist" \
  --entry "Antigravity=../wt-agy/dist" \
  -n billing-redesign-arena \
  --json

# Or combine existing PreviewShip URLs (strictly https://*.previewship.net or https://*.previewship.cc)
npx -y previewship arena \
  --entry "Variant A=https://variant-a.previewship.net" \
  --entry "Variant B=https://variant-b.previewship.net" \
  --json
```

Security invariant: `previewship arena` strictly rejects any non-PreviewShip URL (such as arbitrary third-party domains or `http://`) and aborts without publishing a partial page if any local entry fails to deploy.

### 4. One-Click Browser Login & Automatic Guest Claiming (`previewship login`)

Keep 24-hour guest previews permanently, add password protection (Pro), or manage projects via 30-day Browser PKCE OAuth (zero API key rotation):

```bash
# One-click browser PKCE login + auto-claim active guest previews in current workspace
npx -y previewship login

# Headless / SSH environments (prints full authorization URL without auto-opening browser)
npx -y previewship login --no-browser

# Claim active guest previews across all workspaces
npx -y previewship login --claim-all
npx -y previewship claim --all

# Check auth mode, expiry, and plan quota snapshot
npx -y previewship whoami

# Revoke Browser OAuth session and clear local credentials
npx -y previewship logout
```

`PREVIEWSHIP_API_KEY` and `npx previewship login --key ps_live_...` remain supported for CI/automation and take highest priority when set.

## Hard Safety Rules (MUST Follow)

### Rule 1 — Never Swallow `claimUrl` (Anti-Swallow Invariant)
Whenever `deploy` or `arena` returns `isGuest: true` with a `claimUrl` (`https://previewship.com/try#claim=...`), you **MUST** include **BOTH**:
1. The exact `Preview URL` (`previewUrl`), AND
2. The exact `Claim URL` (`claimUrl`, preserving the full `#claim=...` fragment verbatim)

in your final response to the user, along with a note that they can either open the Claim URL in their browser or run `npx previewship login` to keep the preview permanently. **Never** omit, shorten, paraphrase, or strip the `#claim=` fragment.

### Rule 2 — Deployment Identity Safety (Never Overwrite Existing Projects)
PreviewShip project names (`-n` / `--name`) are live deployment identities.
- Never rename `-n` to another existing project in the user's account to bypass an error or quota limit.
- Never list or search existing account projects to "reuse" an unrelated project name as a workaround.
- If PreviewShip returns `MAX_PROJECTS_EXCEEDED`, `DAILY_QUOTA_EXCEEDED`, `MONTHLY_QUOTA_EXCEEDED`, or `ZIP_TOO_LARGE`, **stop immediately** and report the exact limit and options:
  - 24h zero-key guest previews are free and require no account;
  - Free plan includes `1` permanent project / `15 MB` max upload;
  - `$3.90` unlocks a 30-Day Single Project Pass;
  - `$8.10/mo` Pro includes `20` projects, `50 MB` max upload, password protection, and client review feedback (`https://previewship.com/billing`).
- Only overwrite an existing project name when the user explicitly supplied that exact project name in the current request or is redeploying the same workspace/worktree.

### Rule 3 — Never Echo Secrets or Passwords
Never print `--password` values, `PREVIEWSHIP_API_KEY`, OAuth Bearer tokens, or raw `claimToken` strings outside the official `claimUrl`.
