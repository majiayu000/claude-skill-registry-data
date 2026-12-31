---
name: secrets
description: "Wire 1Password-based secrets across three tiers (dev workstations, PR CI, prod) with one read-only, tier-scoped service account per tier, the op:// template, and the right delivery for each tier. Pass --scaffold-prod to generate a repo-specific bootstrap script for the prod tier."
---

# /sdlc:secrets

**Plugin paths.** A path written `${SDLC_PLUGIN_ROOT:-${CLAUDE_PLUGIN_ROOT}}/…` below means the `SDLC_PLUGIN_ROOT` variable when your shell has it set, otherwise the path after `:-` (Claude Code fills that one in when it loads this command). Resolve it before handing it to a file-reading tool, for example with `echo "${SDLC_PLUGIN_ROOT:-${CLAUDE_PLUGIN_ROOT}}"`.

This command is opinionated on purpose. Everywhere else, sdlc reads the repo and derives
the answer; here it picks one backend, 1Password, and one model, a vault and a read-only
service account per tier, because a secrets setup that is "whatever fits" is how a token
ends up in a chat log.

## The rules this command enforces

Every step below follows from these four. When a step and a rule seem to disagree, the
rule wins, and say so to the user.

1. **Only references leave 1Password.** The repo, the chat, CI logs and your own output
   hold `op://<vault>/<item>/<field>` references, never a value. Don't `op read` a secret
   to show it, don't echo a resolved `.env`, and don't paste a value into a file to "fix it
   later".
2. **One read-only credential per tier.** Each tier (dev, CI, prod) gets its own vault and
   its own service account that can read only that vault. A leaked CI token can't read
   prod, and a leaked dev token can't read either.
3. **A token is stored the moment it prints.** 1Password shows a service-account token
   once. It goes straight into the place that holds it (a 1Password item, a GitHub secret,
   a file on the box that uses it), in the same command that minted it. It never passes
   through the chat. When a user has to run a minting command, tell them where to put the
   token before they run it.
4. **Tokens expire.** Every service account is minted with an expiry (1Password caps it at
   90 days), and the user leaves with a reminder set before that date.

## The model

| Tier | Vault | Service account | Token lives |
|---|---|---|---|
| **Dev workstation** | one shared dev vault (default name `dev`) | one dev SA, read-only, on every dev machine | a file on each machine (default `~/.config/op/dev-token`), placed by whatever provisions those machines |
| PR CI | `<repo>-ci` | read-only on `<repo>-ci` | GitHub repo secret `OP_SERVICE_ACCOUNT_TOKEN` |
| Deploy/prod | `<repo>-prod` | read-only on `<repo>-prod` | on the deploy box, or a GitHub `production` Environment secret |

The dev vault name and the dev token path are defaults, not requirements. If the user's
machines already use other ones, use theirs, and use the same ones everywhere below and in
the generated script (`DEV_TOKEN_PATH`).

A service account's vault access is **chosen at creation and can't change**, so create one
SA per tier. The `.env.op` template uses `op://$APP_ENV/...` for CI and prod (where
`APP_ENV` swaps per context); the dev tier uses a literal `op://<dev-vault>/<repo>/<field>`
(one vault, no parameterization).

> The scoping unit is a **vault** with a vault-scoped service account: `op vault create`
> plus `op service-account create <sa> --vault <vault>:read_items`. 1Password's app also
> offers a feature it calls "Environments", but as of `op` 2.34.1 the CLI has no
> subcommand for it, so it can't be scripted and this command doesn't use it. A vault per tier gives the same
> isolation through the same `op://` references. Check `op --version` is recent.

## Naming convention (all tiers, kebab-case throughout)

| Layer | Encodes | Example |
|---|---|---|
| vault | the **env** | `dev`, `<repo>-ci`, `<repo>-prod` |
| item title | the **repo** (dev) or a **logical group** (CI/prod) | `<repo>` (in the dev vault), `payments` (in `<repo>-ci`) |
| field name | the **secret** (the env var, lowercased and hyphenated), never the env | `PAYMENTS_API_KEY` → `api-key` in item `payments` |
| reference | full `op://...` path | `op://dev/<repo>/payments-api-key` · `op://$APP_ENV/payments/api-key` |

**The env lives in the vault, never in the field name.** Suffixing fields with `-dev` or
`-prod` would mean one item exposes several envs to a single SA, which is the isolation
rule 2 exists for.

## 1. Preconditions

```bash
command -v op >/dev/null && op --version || echo "Install 1Password CLI first"
command -v gh >/dev/null && gh auth status || echo "gh not authenticated"
op account list
```

- `<repo>`: from `--repo`, else `basename "$(git rev-parse --show-toplevel)"`.
- Tiers: from `--tiers` (default `dev,ci,prod`).
- **Account:** from `--account`, else the signed-in `op` session. If `op account list`
  shows exactly one account, use its sign-in address (the `URL` column). If it shows
  several, ask which one this repo's vaults belong in. If it shows none, ask the user to
  sign in to the desktop app or run `op account add`, then continue. Never assume a sign-in
  address: an individual account, a family account and a business account all have
  different ones. Pass it as `--account <address>` to every `op` call that acts as the
  user below.

## 2. Dev workstation tier (one shared dev vault)

The dev tier serves the repo's setup entrypoint on developer machines: one vault, one
read-only SA, placed once per machine, never typed in by hand.

**Once per team (an admin):**

```bash
op --account <address> vault create dev               # skip if it exists
# The token is shown once, so check where it goes before minting it.
op --account <address> vault get <provisioning-vault> >/dev/null \
  && tok=$(op --account <address> service-account create dev \
             --vault dev:read_items --expires-in 90d --raw) \
  && if op --account <address> item get dev-service-account-token \
          --vault <provisioning-vault> >/dev/null 2>&1; then
       op --account <address> item edit dev-service-account-token \
         --vault <provisioning-vault> "credential[password]=$tok" </dev/null >/dev/null
     else
       op --account <address> item create --vault <provisioning-vault> \
         --category "API Credential" --title dev-service-account-token \
         "credential[password]=$tok" </dev/null >/dev/null
     fi
unset tok
```

The token goes straight from the mint into an item in a vault the workstation provisioning
can already read (rule 3), and never reaches the terminal. On a rotation the item is
updated in place, never created twice: two items with the same title make every
`op://<provisioning-vault>/dev-service-account-token/...` reference ambiguous, and
provisioning fails on every workstation. If the vault check fails,
nothing was minted: fix the vault name and run it again. If the item write fails after the
mint, the token is gone: delete the `dev` service account in the 1Password app and run the
block again.

The dev SA is read-only. Items in the dev vault are created by a person signed in to
1Password (or by `op item create` under their account), not by the SA. If the team wants
the SA to create items as new repos onboard, it can be minted with `write_items` too. That
is a deliberate exception to rule 2: say so, and record it in the repo's `docs/SECRETS.md`.

**Per dev machine:** the token file lands on each workstation through whatever already
configures those machines (a configuration-management role, a dotfiles bootstrap, an MDM),
read from the vault it was stored in. The property that matters: the token arrives from a
vault, not from a message, and it can't reach the CI or prod vaults. Write it with mode
0600.

**Per repo:** put a `.env.op` in the repo root with `op://<dev-vault>/<repo>/<field>`
references (commit it; gitignore the resolved `.env`, allow `!.env.op`). Wire resolution
into whatever the repo already uses to bootstrap a dev environment: a `mise` task, a
`package.json` `"postinstall"` script, a `Makefile` `setup` target, or whatever
`/sdlc:init` already detected for this repo. The shape to port: prefer the SA token, fall
back to an existing `.env`, else warn. A `mise.toml` example of that shape:

```toml
# mise.toml: a setup task that prefers the scoped dev SA, falls back gracefully
[tasks.setup]
run = """
tok="${DEV_TOKEN_PATH:-$HOME/.config/op/dev-token}"
if [ -f "$tok" ] && [ -f .env.op ]; then
  OP_SERVICE_ACCOUNT_TOKEN="$(cat "$tok")" op inject -f -i .env.op -o .env \\
    && echo "✓ secrets → .env (op service account: $(basename "$tok"))"
elif [ -f .env ]; then
  echo '✓ using existing .env (no SA token found)'
else
  echo '⚠ no SA token and no .env; fill .env manually'
fi
# … then your stack-specific install (npm ci / bun install / uv sync / etc.)
"""
```

Verify: the setup entrypoint logs `op service account: <token file name>` when the dev SA
is in place.

## 3. CI and prod tiers: scoped vaults and service accounts

These are account-level operations. Show the commands and let the user run the ones that
mint credentials, after telling them where each token goes (rule 3). The CI mint pipes its
token straight into the GitHub repo secret `OP_SERVICE_ACCOUNT_TOKEN`, so it never prints:

```bash
op --account <address> vault create <repo>-ci
gh secret list --repo <owner>/<repo> >/dev/null \
  && tok=$(op --account <address> service-account create <repo>-ci-sa \
             --vault <repo>-ci:read_items --expires-in 90d --raw) \
  && printf '%s' "$tok" | gh secret set OP_SERVICE_ACCOUNT_TOKEN --repo <owner>/<repo>
unset tok
```

`gh secret list` fails first, before anything is minted, when the repo name is wrong or
your `gh` login can't manage that repo's secrets. The `&&` keeps a failed mint from writing
an empty secret over a working one. If `gh secret set` still fails after the mint, the
token is gone: delete `<repo>-ci-sa` in the 1Password app and run the block again.

For the prod tier, `--scaffold-prod` (§6b) creates the vault, mints the SA (named
`<repo>-prod-ro`), archives the token and places it, in one script. Don't also run a prod
mint by hand: you'd end up with two prod service accounts. A repo that doesn't use the
script mirrors the CI lines with `<repo>-prod` and pipes the token to where §6 says the
prod token lives.

**Rotating** (rule 4). Service-account names are unique, so a mint block can't run again
while the old SA exists. To rotate the dev or CI tier, delete the old service account in
the 1Password app, then run the same block again: the dev block updates its item in place,
and `gh secret set` replaces the CI secret. Workstations pick up the new dev token on their
next provisioning run. Whatever used the old token fails closed in between, so do it in one
sitting, then move the reminder. The prod tier rotates the same way with the scaffolded
script, which tells you when its SA already exists.

Link the docs:
- https://developer.1password.com/docs/service-accounts/get-started/
- https://developer.1password.com/docs/ci-cd/github-actions/

## 4. Emit the template

If `.env.op` doesn't exist, copy `${SDLC_PLUGIN_ROOT:-${CLAUDE_PLUGIN_ROOT}}/templates/env.op.example`
to `.env.op` and fill it from the **names** in the repo's current `.env` / `.env.example`,
rewriting each value to `op://$APP_ENV/<item>/<field>` (CI and prod) or
`op://<dev-vault>/<repo>/<field>` (dev). Read names only: never copy a value from `.env`
into the template, the chat, or anywhere else (rule 1). Make sure `.env` is gitignored and
`.env.op` is not: it holds only references.

## 5. Wire CI injection

In `ci.yml` (or wherever CI needs secrets), inject before the step that needs them:

```yaml
      - uses: 1password/load-secrets-action@v2
        with:
          export-env: true
        env:
          OP_SERVICE_ACCOUNT_TOKEN: ${{ secrets.OP_SERVICE_ACCOUNT_TOKEN }}
          # Each secret your job needs, by op:// reference. APP_ENV is the
          # vault this token is scoped to.
          EXAMPLE_TOKEN: op://${{ env.APP_ENV }}/example-item/token
```
Set `env.APP_ENV: <repo>-ci` at the job or workflow level for CI.

## 6. Where the tokens live in GitHub

§3 already set the CI-tier token as the repo secret `OP_SERVICE_ACCOUNT_TOKEN`, straight
from the mint; `gh secret list --repo <owner>/<repo>` shows it. There is nothing to set by
hand, and a token is never pasted into a prompt or a chat.

For a hosted deploy that needs prod secrets, store the prod-tier token in a GitHub
**Environment** named `production` (with branch protection and, optionally, a required
reviewer) instead of a plain repo secret. Feed it on stdin from the mint, the same way §3
does for CI:
```bash
... | gh secret set OP_SERVICE_ACCOUNT_TOKEN --repo <owner>/<repo> --env production
```
For a **self-hosted deploy box**, keep the prod token on the box (default
`~/.config/op/<repo>-prod-token`) and `op inject` at deploy time: nothing prod-scoped enters
GitHub at all.

## 6b. Scaffold the prod-tier bootstrap script (`--scaffold-prod`)

The prod tier's boilerplate (vault create, item existence check, a 90-day SA minted with
`--raw`, the token archived in a vault you nominate, pushed to the deploy box, and a
three-way isolation check) is the same across repos. Only the item structure and the seed
source differ. So with `--scaffold-prod`, generate a repo-specific bootstrap script from the
shared template and stop; the user fills in the ITEM SEED block.

**Template**: `${SDLC_PLUGIN_ROOT:-${CLAUDE_PLUGIN_ROOT}}/templates/bootstrap-prod-tier.sh`,
parameterized on four placeholders. Copy it to `scripts/bootstrap-<repo>-prod-tier.sh` in
the target repo, substitute all four, and `chmod +x` the result:

| Placeholder | Value |
|---|---|
| `{{repo}}` | from `--repo`, else `basename $(git rev-parse --show-toplevel)` |
| `{{account}}` | the 1Password sign-in address from §1 (`--account`, or the signed-in session) |
| `{{rotation_host}}` | the deploy box that holds the prod token. **Ask**: there is no sensible default, and a wrong one SSHes somewhere real |
| `{{archive_vault}}` | the 1Password vault where the SA token is archived. **Ask** |

All but `{{repo}}` can also be overridden at run time: `{{account}}` with
`BOOTSTRAP_OP_ACCOUNT`, the other two with `ROTATION_HOST` and `ARCHIVE_VAULT`, and the dev
token path with `DEV_TOKEN_PATH`. The account override is
not `op`'s own `OP_ACCOUNT`, so a default account exported for daily use can't replace the
one chosen here. The script refuses to run while any
placeholder is unsubstituted or empty, so a half-filled copy fails loudly instead of acting
on the wrong account or host.

Tell the user what they still need to do:

1. **Fill `EXPECTED_ITEMS`** with the logical-group titles they want (see the naming
   convention). Kebab-case groups like `oauth`, `database`, `payments`, or the name of an
   external system. Group by "these fields rotate together" or "these belong to one
   external system".
2. **Fill the source reads** in the seed block: where does the first copy of each value
   come from? The template has commented examples (another 1Password vault, the env file
   on the deploy box, a hidden prompt). Reading values *out* of wherever they live today is
   usually the awkward part, and it must not route through the chat (rule 1). Filled in,
   the three sites look like this. They are **three separate places in the template**, not
   one pasteable block (`EXPECTED_ITEMS` near the top, the reads and `upsert` calls inside
   §3, after `upsert()` is defined):

   ```bash
   # (a) EXPECTED_ITEMS: the logical groups this repo will create
   EXPECTED_ITEMS=(oauth database)

   # (b) source reads, inside the seed block
   #     from another vault the values live in today:
   OAUTH_ID=$($OP read "op://<old-vault>/<old-item>/client-id")
   OAUTH_SECRET=$($OP read "op://<old-vault>/<old-item>/client-secret")
   #     from the deploy box, for values never stored anywhere else:
   DATABASE_URL=$(ssh "$ROTATION_HOST" 'cat /etc/myapp/env' | sed -n 's/^DATABASE_URL=//p')

   # (c) upserts: one per group, all of that group's fields on one call
   upsert oauth    "client-id[text]=$OAUTH_ID" "client-secret[password]=$OAUTH_SECRET"
   upsert database "url[password]=$DATABASE_URL"
   ```

   **Type every field, and mark every secret `[password]`.** An untyped field is created as
   plain text, visible and unmasked in the 1Password app. Use `[text]` only for values that
   aren't secret (a client ID, a hostname), so that an untyped field always reads as an
   oversight rather than a decision.

   Every variable an `upsert` references must be assigned above it: the script runs under
   `set -u`, so a group you listed but never sourced stops the run partway through the
   seed.
3. **Fill the `upsert` calls**: one per item, all fields on a single call.
4. **Flip `SEED_CONFIGURED=1`** at the top of the file when 1 to 3 are done. The template
   stops with a clear error until it's set, so there is no silent half-seeded state.
5. **Write `docs/SECRETS.md` and `docs/DEPLOY.md`** covering, at minimum: which vault each
   tier reads, where each token lives, how to rotate one, and what to do when a rotation is
   missed.
6. **Run the script.** It signs in with one prompt (biometric or password) and then runs
   unattended. Guards: an unsubstituted or blank placeholder stops it; the archive vault is
   checked *before* the SA is minted, since 1Password shows that token only once; an empty
   `EXPECTED_ITEMS` stops it before §7, so it never reports "Done" without proving
   isolation.
7. **Set the rotation reminder** (rule 4). 1Password caps an SA's lifetime at 2160h (90
   days). Set a reminder for about 48h before expiry, somewhere that will reach a person.
   An expired prod SA fails deploys closed, which is the safe direction but an opaque one
   to debug.

**Gotchas built into the template (don't second-guess these):**

- `op service-account create --expires-in` maxes at 90 days (2160h). Longer is rejected.
- 1Password has no `op service-account list`. The template detects an existing SA by
  trying to create it and reading the error.
- `op item create` and `op item edit` read stdin for a JSON template when it isn't fed. In
  `ssh bash -s` heredoc pipelines that leaks and errors with `invalid JSON in piped input`,
  so the template appends `</dev/null` to every op call that writes.

## 7. Verify and report

- **Dev:** the setup entrypoint prints `op service account: <token file name>` and `.env`
  resolves. Prove isolation: with `OP_SERVICE_ACCOUNT_TOKEN` set from the dev token file,
  `op read` of any reference in `<repo>-ci` or `<repo>-prod` fails with *"isn't a vault in
  this account"*.
- **CI:** `gh secret list --repo <owner>/<repo>` shows `OP_SERVICE_ACCOUNT_TOKEN`; and
  `APP_ENV=<repo>-ci op --account <address> inject -i .env.op >/dev/null` exits 0
  (requires a session with access). Without `-o`, `op inject` writes to stdout, which goes
  straight to `/dev/null`: don't print the resolved output (rule 1).
- **Summarize:** which vaults and SAs were created, where each token lives (by location,
  never by value), when each expires and where the reminder is, and the isolation it gives
  (the dev token can't read the CI or prod vaults; the CI token can't read `<repo>-prod`).
