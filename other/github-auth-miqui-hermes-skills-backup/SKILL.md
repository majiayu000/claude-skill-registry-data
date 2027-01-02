---
name: github-auth
description: "GitHub auth setup: HTTPS tokens, SSH keys, gh CLI login."
version: 1.2.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [GitHub, Authentication, Git, gh-cli, SSH, Setup]
    related_skills: [github-pr-workflow, github-code-review, github-issues, github-repo-management]
---

# GitHub Authentication Setup

This skill sets up authentication so the agent can work with GitHub repositories, PRs, issues, and CI. It covers two paths:

- **`git` (always available)** — uses HTTPS personal access tokens or SSH keys
- **`gh` CLI (if installed)** — richer GitHub API access with a simpler auth flow

## Detection Flow

When a user asks you to work with GitHub, run this check first:

```bash
# Check what's available
git --version
gh --version 2>/dev/null || echo "gh not installed"

# Check if already authenticated
gh auth status 2>/dev/null || echo "gh not authenticated"
git config --global credential.helper 2>/dev/null || echo "no git credential helper"
```

**Decision tree:**
1. If `gh auth status` shows authenticated → you're good, use `gh` for everything
2. If `gh` is installed but not authenticated → use "gh auth" method below
3. If `gh` is not installed → use "git-only" method below (no sudo needed)

---

## Method 1: Git-Only Authentication (No gh, No sudo)

This works on any machine with `git` installed. No root access needed.

### Option A: HTTPS with Personal Access Token (Recommended)

This is the most portable method — works everywhere, no SSH config needed.

**Step 1: Create a personal access token**

GitHub recommends a fine-grained token. Tell the user to go to: **https://github.com/settings/personal-access-tokens/new**

- Give it a name like "hermes-agent" and an expiration (90 days is a good default)
- Repository access: only the repositories the agent needs
- Repository permissions, as needed: Contents (read/write, for push), Pull requests, Issues, Actions (runs, logs, re-runs), Workflows (only to change files in `.github/workflows/`)
- Copy the token — it won't be shown again

Fine-grained tokens cannot be given `checks:read`, so `gh run watch` and private-repo check-run calls don't work with them. If that or another limit gets in the way, use a classic token from **https://github.com/settings/tokens**. It reaches every repository the user can access, so pick only the scopes needed:

- `repo` (full repository access — read, write, push, PRs, re-running Actions)
- `workflow` (add or change workflow files; not needed just to trigger or re-run them)
- `read:org` (if working with organization repos)

**Step 2: Configure git to store the token**

Check what is there first (`git config --global --get-all credential.helper`) and ask before replacing a working helper. Pick one:

```bash
# macOS: Keychain (encrypted)
git config --global credential.helper osxkeychain

# Any OS with Git Credential Manager installed (OS credential store)
git config --global credential.helper manager

# Linux/macOS without a credential store: memory only, for 8 hours
git config --global credential.helper 'cache --timeout=28800'

# Last resort: persistent, but UNENCRYPTED in ~/.git-credentials
git config --global credential.helper store
```

Then have the user run one operation that needs auth, in their own terminal. Use a private repo: reading a public one never asks for credentials.

```bash
# Username: <their-github-username>
# Password: <paste the personal access token, NOT their GitHub password>
git ls-remote https://github.com/<their-username>/<private-repo>.git
```

After entering credentials once, the helper reuses them. The `curl` fallbacks in the GitHub skills read a token only from `GITHUB_TOKEN`, the Hermes `.env` file, or `~/.git-credentials` (the `store` helper); with the other helpers, put it in `.env`.

**Never put the token in the remote URL** (`https://user:token@github.com/...`). It is saved unencrypted in `.git/config` and shown by `git remote -v`. If you find one, reset it with `git remote set-url origin https://github.com/<owner>/<repo>.git` and tell the user to revoke that token.

**Step 3: Configure git identity**

```bash
# Required for commits — set name and email
git config --global user.name "Their Name"
git config --global user.email "their-email@example.com"
```

**Step 4: Verify**

```bash
# Test push access from inside a clone (contacts GitHub's push endpoint, sends nothing)
git push --dry-run origin HEAD

# Verify identity
git config --global user.name
git config --global user.email
```

### Option B: SSH Key Authentication

Good for users who prefer SSH or already have keys set up.

**Step 1: Check for existing SSH keys**

```bash
ls -la ~/.ssh/id_*.pub 2>/dev/null || echo "No SSH keys found"
```

**Step 2: Generate a key if needed**

Have the user run this in their own terminal so they can type a passphrase. If the file exists, stop: do not overwrite a key. Add `-N ""` (no passphrase, so the file alone gives access) only for an unattended machine and with the user's agreement.

```bash
# Generate an ed25519 key (modern, secure, fast)
ssh-keygen -t ed25519 -C "their-email@example.com" -f ~/.ssh/id_ed25519

# Display the public key for them to add to GitHub
cat ~/.ssh/id_ed25519.pub
```

Tell the user to add the public key at: **https://github.com/settings/keys**
- Click "New SSH key"
- Paste the public key content
- Give it a title like "hermes-agent-<machine-name>"

**Step 3: Test the connection**

```bash
ssh -T git@github.com
# Expected: "Hi <username>! You've successfully authenticated..." (exit code 1 is normal)
```

On the first connection, compare the fingerprint shown with https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/githubs-ssh-key-fingerprints before accepting it.

**Step 4: Configure git to use SSH for GitHub**

```bash
# Rewrite HTTPS GitHub URLs to SSH automatically
git config --global url."git@github.com:".insteadOf "https://github.com/"
```

**Step 5: Configure git identity**

```bash
git config --global user.name "Their Name"
git config --global user.email "their-email@example.com"
```

---

## Method 2: gh CLI Authentication

If `gh` is installed, it handles both API access and git credentials in one step.

### Interactive Browser Login (Desktop)

> **PITFALL (agent-driven sessions on Windows):** when driving `gh auth login` through a pty background process, answer prompts with `process(submit)` — never `process(write)` with a bare `\n`. Enter on a Windows PTY (ConPTY/pywinpty) is a carriage return; a lone `\n` is not delivered as a line terminator, so gh's "Press Enter to open the browser" prompt (a blocking line read) silently never returns and the login hangs. Also note the browser may not open on the user's desktop from a background session — if they report that, fall back to the device flow below.

```bash
gh auth login
# Select: GitHub.com
# Select: HTTPS
# Authenticate via browser
```

### Manual OAuth Device Flow (no TTY needed — PROVEN)

Fallback when interactive login is impractical (agent-driven sessions, no browser launch, headless). Uses gh's public OAuth client id; the user just enters a code at github.com/login/device. Scopes are space-delimited (`%20` in the request): `repo read:org gist` is the documented minimum for `gh auth login --with-token`; append `%20workflow` only if you need to push workflow files. Run it with `GITHUB_TOKEN` and `GH_TOKEN` unset, otherwise `gh auth login` refuses to store the new token.

```bash
# 1. Request a device code (gh's official client_id)
RESP=$(curl -s -X POST -H "Accept: application/json" \
  -d "client_id=178c6fc778ccc68e1d6a&scope=repo%20read:org%20gist" \
  https://github.com/login/device/code)
DEVICE_CODE=$(echo "$RESP" | sed 's/.*"device_code":"\([^"]*\)".*/\1/')
USER_CODE=$(echo "$RESP" | sed 's/.*"user_code":"\([^"]*\)".*/\1/')
INTERVAL=$(echo "$RESP" | sed 's/.*"interval":\([0-9]*\).*/\1/'); INTERVAL=${INTERVAL:-5}
echo "Tell the user: go to https://github.com/login/device and enter code: $USER_CODE"

# 2. Poll for the token (respect interval; +5s on slow_down; ~15 min expiry).
#    Run this loop as a background process and show the user the code first.
#    macOS has no `timeout` command; run without it there.
store_token() {
  if command -v timeout >/dev/null; then timeout 20 gh auth login --with-token
  else gh auth login --with-token; fi
}
while true; do
  sleep "$INTERVAL"
  POLL=$(curl -s -X POST -H "Accept: application/json" \
    -d "client_id=178c6fc778ccc68e1d6a&device_code=${DEVICE_CODE}&grant_type=urn:ietf:params:oauth:grant-type:device_code" \
    https://github.com/login/oauth/access_token)
  case "$POLL" in
    *access_token*)
      # Never echo the token; pipe it straight into gh.
      # timeout guards the headless-keyring hang (see pitfall below) —
      # on exit 124, fall back to writing ~/.config/gh/hosts.yml directly.
      echo "$POLL" | sed 's/.*"access_token":"\([^"]*\)".*/\1/' | store_token \
        || { echo "WITH_TOKEN_HUNG_OR_FAILED — use the hosts.yml fallback below"; exit 1; }
      gh auth setup-git
      gh auth status
      echo "LOGIN_COMPLETE"; break ;;
    *authorization_pending*) ;;                      # keep polling
    *slow_down*) INTERVAL=$((INTERVAL + 5)) ;;       # back off per GitHub docs
    *expired_token*) echo "CODE_EXPIRED — restart the flow"; exit 1 ;;
    *access_denied*) echo "USER_DENIED"; exit 1 ;;
    *) echo "UNEXPECTED: $POLL"; exit 1 ;;
  esac
done
```

Note: on Windows winget installs, gh lands at `/c/Program Files/GitHub CLI` — add it to PATH in the same shell: `export PATH="$PATH:/c/Program Files/GitHub CLI"`.

> **PITFALL (headless Linux): `gh auth login --with-token` can hang forever.**
> On keyring-less/headless boxes (VPS, containers, no dbus session), gh's
> credential storage may block indefinitely waiting on a secret-service
> keyring — even with `--insecure-storage`, and with no output. If the
> command doesn't return within ~20s (wrap it in `timeout 20 …` to detect
> this), skip gh's login machinery and write the credential store directly.
> This is for a machine with no `hosts.yml` yet: the file holds the token
> unencrypted, and overwriting an existing one drops its other accounts.
>
> ```bash
> # $TOKEN = the access token from the device flow above (never echo it)
> [ -e ~/.config/gh/hosts.yml ] && { echo "hosts.yml exists - stop and ask the user"; exit 1; }
> umask 077
> mkdir -p ~/.config/gh
> LOGIN=$(printf 'Authorization: Bearer %s\n' "$TOKEN" | curl -sf -H @- https://api.github.com/user \
>   | sed -n 's/.*"login": *"\([^"]*\)".*/\1/p')
> [ -n "$LOGIN" ] || { echo "token rejected"; exit 1; }
> printf 'github.com:\n    users:\n        %s:\n            oauth_token: %s\n    git_protocol: https\n    oauth_token: %s\n    user: %s\n' \
>   "$LOGIN" "$TOKEN" "$TOKEN" "$LOGIN" > ~/.config/gh/hosts.yml
> chmod 600 ~/.config/gh/hosts.yml
> gh auth status          # reads hosts.yml directly — verifies without the keyring
> gh auth setup-git       # wires the git credential helper (does not hang)
> ```
>
> `gh auth status` and `setup-git` read the file store without touching the
> keyring, so they work immediately. Proven on a headless x86_64 VPS
> (gh 2.97.0, Aug 2026) after `--with-token` hung twice.

### Token-Based Login (Headless / SSH Servers)

`--with-token` expects a classic token. Never put the token itself in a command: it ends up in shell history and in the agent's transcript. Have the user save it to a file only they can read, then:

```bash
# First: unset GITHUB_TOKEN GH_TOKEN (gh refuses to store a login while either is set)
gh auth login --with-token < <path-to-token-file>

# Set up git credentials through gh
gh auth setup-git
```

Tell the user to delete the file afterwards. For a fine-grained token, gh recommends setting `GH_TOKEN` in the environment instead of logging in.

If `--with-token` hangs here, use the hosts.yml fallback from the pitfall above.

### Verify

```bash
gh auth status
```

---

## Using the GitHub API Without gh

When `gh` is not available, you can still access the full GitHub API using `curl` with a personal access token. This is how the other GitHub skills implement their fallbacks.

### Setting the Token for API Calls

Prefer `GITHUB_TOKEN` in `${HERMES_HOME:-$HOME/.hermes}/.env`, which the helper below reads. For one shell session the user can type it without leaving it in the history:

```bash
printf 'Token: '; read -rs GITHUB_TOKEN; export GITHUB_TOKEN

# Then use in curl calls:
curl -s -H "Authorization: token $GITHUB_TOKEN" \
  https://api.github.com/user

# On a machine shared with other users, keep the header out of the process list:
printf 'Authorization: Bearer %s\n' "$GITHUB_TOKEN" | curl -s -H @- https://api.github.com/user
```

### Extracting the Token from Git Credentials

If git credentials are already configured (via credential.helper store), the token can be extracted:

```bash
# Read from git credential store into a variable (the script prints the token, so don't run it bare)
# --no-project stops uv from creating .venv and uv.lock in the current repository
GITHUB_TOKEN=$(uv run --no-project python3 "${HERMES_HOME:-$HOME/.hermes}/skills/github/github-auth/scripts/git-credential-token.py")
```

### Helper: Detect Auth Method

Use this pattern at the start of any GitHub workflow:

```bash
# Try gh first, fall back to git + curl
if command -v gh &>/dev/null && gh auth status &>/dev/null; then
  echo "AUTH_METHOD=gh"
elif [ -n "$GITHUB_TOKEN" ]; then
  echo "AUTH_METHOD=curl"
elif _hermes_env="${HERMES_HOME:-$HOME/.hermes}/.env"; [ -f "$_hermes_env" ] && grep -q "^GITHUB_TOKEN=" "$_hermes_env"; then
  export GITHUB_TOKEN=$(grep "^GITHUB_TOKEN=" "$_hermes_env" | head -1 | cut -d= -f2 | tr -d '\n\r')
  echo "AUTH_METHOD=curl"
elif grep -q "github.com" ~/.git-credentials 2>/dev/null; then
  export GITHUB_TOKEN=$(uv run --no-project python3 "${HERMES_HOME:-$HOME/.hermes}/skills/github/github-auth/scripts/git-credential-token.py")
  echo "AUTH_METHOD=curl"
else
  echo "AUTH_METHOD=none"
  echo "Need to set up authentication first"
fi
```

---

## Troubleshooting

| Problem | Solution |
|---------|----------|
| `git push` asks for password | GitHub disabled password auth. Use a personal access token as the password, or switch to SSH |
| `remote: Permission to X denied` | Classic token without `repo` scope, or fine-grained token without Contents write access to this repo — regenerate with the right access |
| `fatal: Authentication failed` | Cached credentials may be stale — run `printf 'protocol=https\nhost=github.com\n\n' \| git credential reject`, then re-authenticate |
| `ssh: connect to host github.com port 22: Connection refused` | Try SSH over HTTPS port: add `Host github.com` with `Port 443` and `Hostname ssh.github.com` to `~/.ssh/config` |
| Credentials not persisting | Check `git config --global credential.helper` — must name a helper (`osxkeychain`, `manager`, `cache` or `store`) |
| Multiple GitHub accounts | Use SSH with different keys per host alias in `~/.ssh/config`, or set `credential.https://github.com.username` per repo |
| `gh: command not found` + no sudo | Use git-only Method 1 above — no installation needed |
