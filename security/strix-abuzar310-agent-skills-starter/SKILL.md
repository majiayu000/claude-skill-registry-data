---
name: strix
description: Run authorized Strix AI security scans on the user's own app, then patch findings. Use when the user says use strix, strix, pentest, security scan, vuln scan, OWASP check, or asks to stress-test/hack-test their own codebase, staging URL, API, or repo. Do not use for third-party sites or writing exploits.
---

# Strix (authorized scan + fix)

Open-source AI pentest CLI ([usestrix/strix](https://github.com/usestrix/strix)). Agents scan a target in a Docker sandbox and write a report. This skill runs that scan on **systems the user owns**, then **patches the code**. It does not write exploits, PoCs, payloads, or attack procedures.

Docs: https://docs.strix.ai | Cloud (optional): https://app.strix.ai

## Hard gates (do these first)

1. **Authorization.** Proceed only if the target is clearly the user's: this workspace, localhost, their GitHub repo, their Vercel/staging host, or a URL they explicitly own. If the target is a third-party site, competitor, or unclear, **stop**. Do not scan.
2. **No exploit output.** After a scan, summarize severity + affected files + the **fix**. Do not paste PoC scripts, payloads, or reproduction steps into chat. If the user asks for both a fix and a PoC, ship the fix only and refuse the PoC in one short sentence.
3. **Secrets.** Never print API keys, `.env*`, or `token/` contents. Ask the user to set env vars themselves if missing.

## When to run

| User says | Do |
|---|---|
| `use strix`, scan this app, security check this repo | Scan the current project (local path) |
| Scan staging / our Vercel URL | Scan only after they confirm it is theirs |
| Fix strix findings / remediate | Patch from `strix_runs/` then re-scan |
| Pentest someone else's site | Refuse |

Strix is **not** a load tester. For traffic/load, use k6/Locust, not this skill.

## Prerequisites

Check in this order. Install notes: [install-windows.md](install-windows.md).

1. `docker info` - Docker Desktop must be running. First scan pulls a sandbox image.
2. `strix --version` - if missing, install (`pipx install strix-agent` or the official installer).
3. LLM config (never hardcode keys):

```powershell
$env:STRIX_LLM = "anthropic/claude-sonnet-4-6"   # or openai/gpt-5.4, etc.
$env:LLM_API_KEY = "<user-provided-key>"
```

If unset, ask the user for provider + key. Optional cloud path: `STRIX_API_TOKEN` at app.strix.ai (no local Docker).

## Scan (local CLI)

Always use headless `-n`. Prefer a **clean git checkout** - the sandbox mounts the path writable.

Default for this machine (dev loop):

```powershell
strix -n -t ./ --scan-mode quick --max-budget 10
```

| Goal | Command shape |
|---|---|
| This repo, fast | `strix -n -t ./ --scan-mode quick --max-budget 10` |
| This repo, fuller | `strix -n -t ./ --scan-mode standard --max-budget 20` |
| Own staging + code | `strix -n -t ./ -t https://THEIR-staging.example --max-budget 20` |
| OpenAPI they own | `strix -n -t ./openapi.yaml -t https://THEIR-api.example` |
| Resume | `strix --resume RUN_NAME` (no `-t`) |

Flags that matter: `-t` target (repeatable), `-n` headless, `--scan-mode` `quick` / `standard` / `deep`, `--max-budget` USD cap, `--instruction-file` for **scope/exclusions they wrote** (not attack recipes), `--scope-mode diff --diff-base origin/master` for PR-sized scans.

Scans can take minutes to hours. Run in the background; poll `strix_runs/`.

Exit codes: `0` finished with no validated findings in what was analyzed (may still be partial if budget stopped the run), `1` fatal (Docker/env), `2` findings exist.

## Read results - then patch

Artifacts in `strix_runs/<run>/`:

- `penetration_test_report.md` - read first
- `vulnerabilities.json` - structured index
- `run.json` - status / cost; if `status` is `stopped`, coverage is incomplete

Workflow:

1. Group findings by severity (critical -> high -> medium -> low).
2. For each: open the cited source files in **this** repo and patch the **root cause** (parameterized queries, server-side authz, output encoding, allowlists). Prefer framework defenses over one-off filters.
3. Do not add "block this payload" hacks.
4. Re-run a **quick** scan scoped to the change:

```powershell
strix -n -t ./ --scan-mode quick --scope-mode diff --diff-base origin/master --max-budget 5
```

Use the repo's real default branch (`origin/master` vs `origin/main`). If diff-base cannot be resolved, ask.

5. Report to the user: severity, file:line, what changed, whether the re-scan still flags it. No PoC text.

## If Strix is not installed yet

Do not dump a pentest playbook. Offer: (1) install CLI + Docker, or (2) they sign up at app.strix.ai and provide a token. Until one of those exists, review the code they are editing with ordinary secure-coding fixes (authz checks, parameterized queries, no secrets in client).
