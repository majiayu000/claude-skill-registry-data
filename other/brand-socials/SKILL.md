---
name: brand-socials
description: Claim and set up a project's social media and platform accounts in a visible headed browser with blind zero-context passwords. Load when (1) checking a username on instantusername.com and finding handle alternatives, (2) opening project-appropriate social or org accounts (X, Instagram, TikTok, GitHub Org, LinkedIn Page, YouTube, etc.), (3) populating brand avatars, banners, and bios from repository assets, or (4) resuming an incomplete social account setup session.
---

# Brand Socials

Claim handles, open accounts in the user's **real Google Chrome** via `agent-browser`, keep passwords **blind** via `scripts/vault.py`, and populate profiles from the project's own assets and copy.

## Guardrails

- **Real Chrome only.** Attach to the user's running Google Chrome (`--auto-connect` or `--cdp 9222`), or fall back to launching the system Google Chrome binary (`--executable-path` from `vault.py detect`) with a persistent `--profile` and `--headed`. Never launch `agent-browser`'s bundled Chromium (social platforms immediately flag it as a bot). When attached to the user's Chrome, never run `agent-browser close` on the whole browser.
- **Blind passwords.** Generate, store, and fill every password exclusively through `scripts/vault.py fill`. Keep password fields masked and unread; have the user run `set-pattern`, `reveal`, and `export-csv` in their own terminal (never ask for a password or pattern in chat, and never read `vault.json`).
- **Human-owned gates.** Stop at every CAPTCHA, anti-bot challenge, email OTP, SMS prompt, 2FA screen, or personal login and hand the headed browser tab to the user to complete directly (never attempt to solve or bypass any verification gate).
- **Repo-safe outputs.** Keep emails, vault paths, and credentials off-repo under `~/.local/state/fatodono-brand-socials/<project>/`; write repo-facing `social-accounts.md` exclusively through `scripts/vault.py export-md`.

---

## Phase 0 — Preflight, Vault & Profile Card

Load `references/vault-and-patterns.md` (vault backends and pattern setup) and `references/assets-and-profiles.md` (asset discovery and bio drafting).

1. **Check tools and prior state.** Run `scripts/vault.py detect` and `scripts/vault.py state-get --project <slug>`.
   - If `agent-browser` is missing, give the install command (`npm i -g agent-browser && agent-browser install`) and stop until installed.
   - If prior accounts exist in off-repo state, offer to resume pending/skipped platforms instead of restarting.
2. **Read the repo before asking.** Classify the project archetype, draft three bio lengths from repo docs, and scan for avatar/logo and banner/cover candidates (checking raster PNG/JPG vs SVG compatibility per `references/assets-and-profiles.md`).
3. **Confirm setup in one prompt:**
   - **Vault & password mode:** Present **all five** credential options from `references/vault-and-patterns.md` as a numbered choice list with each backend's `detect` status (`ready` / `not installed` / `sign-in needed`) — always show all five rather than collapsing to a single recommendation: (1) OS Keychain (random), (2) Local off-repo vault + CSV export for Apple Passwords / Chrome / 1Password / Bitwarden import (random), (3) 1Password CLI (random), (4) Bitwarden CLI (random), and (5) Pattern mode (TTY-only rule, optionally backed up to any vault/CSV).
   - **Browser (real Chrome):** Prefer attaching to the user's running Google Chrome (`--auto-connect` via `chrome://inspect/#remote-debugging`, or `--cdp 9222` if `chrome.cdp_9222_ready` is true / user starts Chrome with `--remote-debugging-port=9222`). Otherwise launch the detected system Chrome binary (`chrome.executable_path`) with a persistent profile (`--profile ~/.local/state/fatodono-brand-socials/<slug>/chrome-profile --headed`).
   - **Profile card:** Confirm Display Name, target handle, Email (shared email by default; optional `+alias` mode), 18+ birth date (for platforms that require it), Website URL, and the drafted bios.
   - **Brand assets:** Show discovered logo/banner files, ask whether additional logo/brand folders exist, and confirm which file is the avatar and which is the banner/cover.
4. **Initialize.** Run `scripts/vault.py init` (including `--browser-mode <auto-connect|cdp|chrome>` and `--cdp 9222` when applicable so `vault.py fill` targets the same Chrome session). In Pattern mode, give the user the `set-pattern` command to run in their own terminal, wait for them, then verify with `scripts/vault.py has-pattern`.

**Done when:** `agent-browser` is installed, `vault.py init` succeeded, `has-pattern` is `true` (if Pattern mode), and the user confirmed the profile card, avatar, and banner files.

---

## Phase 1 — Platform Selection & `instantusername.com` Check

Load `references/platforms.md` (archetypes, signup URLs, handle rules, and `instantusername.com` caveats).

1. **Propose platforms** for the project's archetype, separated into `standalone` accounts and `org-under-personal` pages (GitHub Org, LinkedIn Company Page, YouTube Brand Account, Threads).
2. **Check handles visibly in real Chrome:**
   ```bash
   # Preferred: attach to the user's running Google Chrome
   agent-browser --session <slug>-socials --auto-connect tab new --label check https://instantusername.com/
   # (or `--cdp 9222` when Chrome was started with `--remote-debugging-port=9222`)

   # Fallback: launch system Google Chrome (never bundled Chromium) with a persistent profile
   agent-browser --session <slug>-socials \
     --executable-path "<chrome.executable_path>" \
     --profile ~/.local/state/fatodono-brand-socials/<slug>/chrome-profile \
     open --headed https://instantusername.com/
   ```
   Search the target handle, check Priority 1 alternatives when taken, and verify or flag uncertain rows on noisy platforms per `references/platforms.md`.
3. **Get approval** on one table: Platform, Category, Proposed Handle, Availability (`available (verified)` / `available (instantusername)` / `taken` / `uncertain`), and Action (`create` / `use alternative` / `skip`). Confirm batch size if more than 5 platforms are approved (default: 4–5 tabs per batch to avoid session/OTP timeouts).

**Done when:** The user approved the exact platforms, handles, and batch size.

---

## Phase 2 — Multi-Tab Batch Creation

Process approved platforms in batches of 4–5 tabs (or all at once if the user asks). Keep every command scoped to `--session <slug>-socials`.

1. **Stage `standalone` tabs.** For each platform in the batch:
   - Open `tab new --label <service> <signup-url>` and run `snapshot -i`.
   - Fill non-secret fields (Display Name, Email, Handle, Birth Date). If a form rejects a `+alias` email, fall back to the base email and record it with `vault.py state-set`.
   - Fill password (and confirm-password) strictly via `scripts/vault.py fill`. If the site rejects the password, report the exact validation rule and apply the recovery path in `references/vault-and-patterns.md`.
   - Stop at the first **human-owned gate** and mark `awaiting-human` via `vault.py state-set`.
2. **Stage `org-under-personal` tabs.** Open `tab new --label <service> <creation-url>`. Leave personal login screens ready for the user (`awaiting-personal-login`); if already signed in, fill the brand/org fields now.
3. **Single-pass human handoff.** List every open tab in the batch with its label, handle, and exact human action needed. Wait until the user confirms they cleared the batch (or names any skipped tabs).
4. **Post-handoff audit.** Visit each labeled tab (`tab <service>`), snapshot, fill any newly unlocked `org-under-personal` forms, group any second-stage OTPs into one short follow-up handoff, and record every platform's status (`created`, `pending-verification`, `needs-phone`, `taken`, `skipped`) and verified profile URL via `vault.py state-set`.

**Done when:** Every platform across all approved batches has a recorded outcome in off-repo `state.json`.

---

## Phase 3 — Profile Setup (Logos, Banners & Descriptions)

For every `created` account (unless the user skipped profile setup), follow `references/assets-and-profiles.md`:

1. Open the account's profile edit / settings page in its labeled tab and run `snapshot -i`.
2. Upload the confirmed avatar and banner/cover via `agent-browser --session <slug>-socials upload`. Apply straightforward crop modals; hand ambiguous crops to the user in the headed window.
3. Fill Display Name, Bio/About trimmed to that platform's limit in `references/platforms.md`, Website URL, and Category.
4. Save, verify via `snapshot`, and record `--profile-completed true` via `vault.py state-set`.

**Done when:** Every `created` account has its confirmed images, bio/description, and link saved, or an explicit note explaining what was skipped.

---

## Phase 4 — Repo-Safe Inventory & Credential Handoff

1. Export the **repo-safe** public inventory (zero passwords, emails, or vault paths):
   ```bash
   python3 <skill-dir>/scripts/vault.py export-md --project <slug> --out social-accounts.md
   ```
2. Present the final status table (created, pending/skipped, taken + profile URLs), note the off-repo resume state path (`~/.local/state/fatodono-brand-socials/<slug>/state.json`), and give the user their vault retrieval instructions from `references/vault-and-patterns.md` (item names for `1password`/`bitwarden`, or the human-only `reveal` and `export-csv` commands for `keychain`/`local`).

**Done when:** `social-accounts.md` is written via `export-md`, off-repo state is current, and the user has clear credential-access instructions.

---

## Disclosed references

- `references/vault-and-patterns.md` — Load in Phase 0 and Phase 2 for vault backends, `vault.py` flags, pattern tokens, password-rejection recovery, and human-only retrieval commands.
- `references/platforms.md` — Load in Phase 1 and Phase 3 for archetype recommendations, signup/creation URLs, handle rules, `instantusername.com` caveats, bio limits, and image dimensions.
- `references/assets-and-profiles.md` — Load in Phase 0 and Phase 3 for repo asset folder discovery, raster checks, bio drafting, and `agent-browser upload` steps.
- `scripts/vault.py` — Run `--help` for exact CLI usage.
