---
name: hh-troubleshoot
description: Troubleshoot hi harness usage, configuration, and runtime issues using the official repository as the source of truth, and prepare privacy-audited GitHub Issue or email feedback with explicit user approval.
---

# hi harness Troubleshooting & Feedback

Use this skill when the user asks how `hi harness` works, runs into setup or runtime errors, or wants to report a bug, feature request, or suspected security issue. Do not hijack troubleshooting for the user's own unrelated codebases.

## Core Rules (Non-Negotiable)

1. **Privacy and security first**: Never include personal information, credentials, API keys, tokens, cookies, private chat/message text, internal hosts, or sensitive local paths (including usernames) in any outbound draft, URL, or submission. **Do not include attachments, images, or screenshots unless strictly necessary** (prefer minimal redacted text).
2. **Manual confirmation required**: Never create or comment on a GitHub Issue, send an email, or upload diagnostic data silently or automatically. Every outbound action requires explicit human approval after the user reviews the full redacted draft and the privacy audit result.
3. **Never fabricate**: Only state version numbers, config options, and product behaviors verified from the host environment or the official repository (`https://github.com/hi-harness/hi-harness`). If something cannot be verified, say so clearly.

## Supporting Files (Load On Demand)

- Repo navigation & version-pinning guide: [knowledge-map.md](references/knowledge-map.md)
- Official issue templates, Discussions, email & security formats: [templates.md](references/templates.md)
- Redaction rules, screenshot checks & privacy audit format: [privacy-audit.md](references/privacy-audit.md)
- Deterministic local helper (`audit` / `build-links` / `collect-env`): `scripts/troubleshoot_helper.py`

## Workflow

### 1. Gather Version & Environment Info (Read-Only)

1. Call `runtime_environment_info` first when available. It returns app/runtime versions, OS/arch, deployment mode, active Harness Adapter, non-sensitive model config, and proxy presence flags without exposing secrets.
2. If unavailable and shell access exists, run `python3 <skillRoot>/scripts/troubleshoot_helper.py collect-env` (read-only; never reads `.env` or credential stores).
3. If any required detail (version, OS, network setup, model config, or harness) is still unknown, ask the user directly instead of guessing.

### 2. Answer Directly from Official Source

Before suggesting a report, read [knowledge-map.md](references/knowledge-map.md) and inspect `https://github.com/hi-harness/hi-harness` pinned to the user's running version (local source, release tag, or commit; fall back to `main` with a disclaimer only if unknown). Answer usage and configuration questions directly with concrete steps and clickable GitHub `blob/` links instead of pushing the user to open an issue.

### 3. Search Existing Issues First

If the issue still needs reporting, search existing issues in `hi-harness/hi-harness` first (if offline, tell the user you could not search):

- **Solution or workaround exists**: Share it directly and link the issue.
- **Same unresolved issue exists**: Offer to append sanitized symptoms and environment context as a comment on that issue instead of creating a duplicate.
- **No matching issue**: Proceed to triage.

### 4. Triage & Channel Selection

Load [templates.md](references/templates.md) for exact field names, `Area` options, and formats:

1. **Suspected security vulnerability (highest priority, non-overridable)**:
   - **NEVER** prepare or submit a public GitHub Issue or Discussion, even if the user requests one.
   - Follow `SECURITY.md`: route privately to `hi.harness.official@gmail.com` with subject prefix `[Security]`.
2. **General usage question / open discussion**:
   - Follow `.github/ISSUE_TEMPLATE/config.yml`: direct to GitHub Discussions (`https://github.com/hi-harness/hi-harness/discussions/categories/q-a`).
3. **Bug report** (`bug_report.yml`) or **Feature request** (`feature_request.yml`):
   - **Both GitHub Issue and Email (`hi.harness.official@gmail.com`) are available.** Recommend the best fit and always follow the user's explicit channel preference.
   - For a new report where the user has not specified a channel in the current turn, do not silently lock onto an older turn's channel choice—briefly confirm which channel they prefer.
   - To decide which channel to recommend (never ask for GitHub passwords, cookies, or tokens):
     1. Check local `gh auth status` (read-only boolean).
     2. If not logged in, check whether this Agent has browser capability; if so, do a read-only check for an active GitHub sign-in in the browser (never inspect cookies/tokens, enter credentials, or click Submit).
     3. If still unknown, ask whether the user has a GitHub account and prefers **GitHub Issue** (recommended for public tracking) or **Email** (`hi.harness.official@gmail.com`, convenient without a GitHub account, when GitHub is hard to reach, or for private feedback).

### 5. Standalone Privacy Audit & Explicit Consent (Hard Gate)

Load [privacy-audit.md](references/privacy-audit.md) before showing or delivering any report:

1. **Minimize & redact everything**: Apply the full redaction rules in [privacy-audit.md](references/privacy-audit.md) and keep logs minimal. **Do not attach files, images, or screenshots unless strictly necessary.** When an attachment or image is genuinely needed, it must be explicitly reviewed for private/sensitive information before submission; if you cannot inspect an attachment directly, do **not** mark it as cleared and explicitly prompt the user to review or omit it.
2. **Run a standalone privacy audit (script pre-check + mandatory manual review)**:
   - When shell access is available, run `python3 <skillRoot>/scripts/troubleshoot_helper.py audit` as a **best-effort pre-check**. Treat `clean: true` as necessary but **never sufficient**—regex/script scanning cannot detect all secrets, PII, or private context.
   - Always manually review the **actual final outbound content** (title, body, environment info, log excerpts, and any attachments) before presenting or delivering.
3. **Show everything and disclose visibility/trade-offs**: Present the full redacted title and body, the privacy audit result (clearly separating automated pre-check, manual review, and any uninspected attachments), the benefit of reporting, and who can see what (GitHub Issues/comments are public to everyone; emails go privately to the maintainers).
4. **Wait for explicit human approval**: Proceed **if and only if** the user confirms the target channel and final draft.

### 6. Deliver via Pre-Filled Links (Human Submits)

After explicit approval, deliver through the chosen channel without auto-submitting via CLI or browser automation:

- **GitHub Issue (Option A — Pre-Filled Form Link)**:
  - Run `scripts/troubleshoot_helper.py build-links` (or build per [templates.md](references/templates.md)) to produce a pre-filled `template=bug_report.yml` / `template=feature_request.yml` URL. If the full URL exceeds ~2000 chars, short fields (`template`, `title`, `area`, `version`, `environment`) are kept as pre-filled parameters and remaining long fields are provided as copy-ready Markdown.
  - The user opens the link in their browser, reviews the form, and clicks **Submit new issue** themselves.
  - For an existing unresolved issue, provide the direct issue URL plus copy-ready redacted comment text.
- **Email (`hi.harness.official@gmail.com`)**:
  - Use subject `[feedback][Effect][<Brief description>]` (bug/behavior), `[feedback][Feature][<Brief description>]` (feature), or `[Security] <Brief description>` (security), with version/environment details and structured redacted body.
  - Provide a `mailto:` link (with length fallback) plus copy-ready plain text. If an email-sending tool is connected, send **only** after explicit user approval to send directly.
