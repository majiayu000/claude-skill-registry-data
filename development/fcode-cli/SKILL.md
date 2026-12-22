---
name: fcode-cli
description: Use the Factorial Code CLI (fcode) for local development and cloud sync — the pull → add → run → push flow, the local webhook/forms server, workspace versions and aliases, and the workspace config files (metadata.json, settings.json, variables). Use when running fcode commands, testing a process locally, syncing to the cloud, cloning every App of a development team, inspecting or resolving differences between local and cloud, or configuring a process's webhook, Factorial Action (the `factorial` block — form, UI trigger, agent tool, backend), or version settings.
license: MIT
metadata:
  category: factorial-code
---

# Factorial Code — CLI

The `fcode` CLI develops and tests processes locally and syncs them with
Factorial Code Cloud. For the platform model see `fcode-core-concepts`.

## Command flow

First time on a machine: install with `pnpm install -g @factorialco/fcode-cli`,
then **`fcode clone <workspace-slug>`** to bring a cloud workspace down into a
`<workspace-slug>/` folder (it also installs these agent skills; skip that with
`--skipSkillsSetup`). The "How to build locally" guide on an App's Development
tab shows the exact clone command for its dev workspace — copy it from there,
the slug is an encoded token, not the App's UUID. To bring down **every** App
your development team owns in one layout, use `fcode team:clone` instead (below).
A `team-…` name in your token's `groups` or roles (`team-{slug}-{suffix}`, with
`-admin` etc. on the role) is a development team's **roster group**, never a
workspace slug: don't pass it to `fcode clone` (it is always denied, whatever
your access). Use `fcode team:clone` and the team's id instead.

When making and testing changes in an already-cloned workspace:

1. **`fcode pull`** *(optional, first)* — if the cloud may have changed, sync
   down so you work with the latest version.
2. Edit local files (processes, modules, variables, dependencies).
3. **`fcode add`** — **only when you created NEW resources** (new process,
   module, dependency, or variable). Skip for edits to existing code.
4. **`fcode dependencies:install`** — if you changed
   `dependencies/package.json` or `dependencies/requirements.txt`.
5. **`fcode run <process-slug>`** — execute the process locally to test.
6. **`fcode push`** — deploy to cloud when ready.

Pushing updates the **current** (unversioned) code only: consumers pinned to the
`stable` alias — which webhook URLs should always be — keep
running the released version until the alias moves. Releases (publishing a
workspace version and re-pointing `stable`) happen separately, normally from the
web UI (see below).

Development cycle for a new process, and deploying an existing, tested one:

```sh
fcode add
fcode dependencies:install            # if dependencies changed
fcode run shopify-order-sync --parameters '{"dateFrom":"2024-01-01","dateTo":"2024-01-31"}'
fcode push                            # no need to re-run `add` if nothing new was created

fcode push                            # existing process: `add` not needed — already registered
```

## Reference files

Read these with `skill_read` when the task needs them; `SKILL.md` keeps only
the everyday flow.

| File | Read it when |
|---|---|
| `references/metadata-json.md` | Editing a process's `metadata.json`: every field, `webhook` auth modes (`NONE` / `TEAM` / `CUSTOM`), the `factorial` block (form, UI trigger, agent tool, backend), legacy `form` / `uiTrigger`, examples, push/pull rules |
| `references/webhooks.md` | Testing a webhook locally with `fcode http`, the webhook URL and `version_tag=stable`, reading `fcode.context.request` to verify an HMAC signature, the workspace `webhookAuth` |
| `references/settings-json.md` | Editing `settings.json`: `parentTeams` and version pins, `zoneId`, the error handler process and its parameters, inherited settings, `webhookAuth`, the Factorial One `agentDescription` / `availableInOne`, `primaryLocale`, `requiredLocales`; publishing workspace versions and moving the `stable` alias (`settings:versions:*`, `settings:aliases:*`, `settings:push`) |
| `references/variables.md` | Blank variable values (and how they delete a variable on push), overriding an inherited variable, `variables.meta.json` and sensitive variables, getting secret values and `FACTORIAL_TOKEN` for local runs, company tokens on installations |
| `references/team-and-app.md` | `remote:add` / `remote:set`, cloning every App of a development team (`team:clone`, `team:pull`, `team:status`) and the App folder layout, `app:push` for the README and `MARKETPLACE.md`, `app:releases:*`, `app:i18n:*` |

## Gotchas

- **Never run `fcode run` before `fcode add`** when the process (or other
  resource) was *just created* — you'll hit "Local process not found".
- **`fcode add` is only for NEW resources.** For edits to existing process/module
  code or variables, go straight to `fcode push`.
- **`--force` (on `push`/`pull`) overwrites the other side.** On `push` it also
  deletes, without asking, everything removed locally. Both commands fail
  when local and cloud diverge — `settings:pull` included, which refuses to wipe an
  unpushed `settings.json`. Run `fcode diff` first to show the user exactly what
  would be discarded, and only use `--force` with explicit user confirmation.
- **Editing `versions` / `aliases` in `settings.json` releases on push**: adding a tag
  publishes that workspace version, removing one deletes it from the cloud
  (cascading), re-pointing an alias is a release or rollback. Same rule as
  `settings:versions:*` / `settings:aliases:*` — **don't touch unless explicitly asked.**
- **Never edit inherited resources.** `variables.inherited.env`,
  `i18n/<locale>.inherited.yaml`, and inherited processes/modules are owned by
  parent workspaces, regenerated on pull, and never pushed (see below).
  Override a variable by adding the key to `variables.env` (a locale key to
  `i18n/<locale>.yaml`); edit processes and modules in the owning workspace.

## Commands

### `fcode add`

Registers **new** local resources with the CLI so they can be run or deployed.
Run after creating a new process/module/dependency/variable, before `run`/`push`.
Not needed after only editing existing resources.

### `fcode dependencies:install`

Installs dependencies into the local workspace. Run after changing
`dependencies/package.json` or `dependencies/requirements.txt`. Installs the
inherited packages too, so a local run resolves what the cloud does.

### `fcode run <process-slug> --parameters <filepath | json>`

Executes a process locally for development/testing. Uses `variables.env` /
`variables.local.env` and the given parameters (or the process's
`parameters.json` by default). Shows logs, results, and errors.

```sh
fcode run my-process --parameters '{"key": "value"}'
fcode run my-process --parameters ./params.json
fcode run my-process                                  # default parameters.json
fcode run my-process --locale pt-BR                   # resolve fcode.i18n in that locale
```

Prerequisite: run `fcode add` first if the resource was just created.

`--locale` resolves `fcode.i18n` against the local `i18n/` files exactly as the
cloud does — see `fcode-i18n` (including why a typo in the flag silently
resolves every key to itself).

### `fcode pull`

Downloads the latest processes, modules, variables, and dependencies from the
cloud, overwriting local files to match. It also writes the processes, modules
and locales the workspace deleted but a workspace version still keeps,
read-only, shown as `🪦 kept by <tags>` in `*:status`; `push` never uploads
them. Run before starting work if others may have changed cloud resources, or
to discard local changes. `--force` only with user confirmation.

### `fcode push`

Uploads local changes to the cloud. Run after local changes (run `fcode add`
first only if you created new resources); recommended to `fcode run` first.
`--force` only with user confirmation.

A process or module whose folder you deleted (or a locale whose file you
deleted) is `🗑️💻 (removed-local)`, and `push` asks before deleting it in the
cloud. When nobody can answer (stdin is not a terminal and has ended, as for an
agent or CI) the answer is no: it reports the slug as skipped
(``⏭️  '<slug>' skipped. To remove it from the cloud: fcode <kind>:push <slug> --force``)
and exits `1`. An open, non-terminal stdin makes the prompt wait instead.
`fcode <kind>:push <slug> --force` acts on that one resource only, and `--force`
confirms whatever it finds there: it deletes a removed-local resource, but it
also overwrites the cloud side of a `🔥 (conflict)`, so check
`fcode <kind>:status <slug>` first. A process or module that a workspace version
still contains is kept as deleted (`📌 … kept as deleted`) and comes back
read-only on the next pull. A dependency manifest can't be deleted. A resource
that fails to push or delete prints `🚨` without changing the exit code, so read
the output.

### `fcode status`

Reports what differs between local and cloud without changing either —
processes, modules, variables, dependencies, locales, and `settings.json`.
Per-resource variants exist too: `processes:status`, `modules:status`,
`variables:status`, `i18n:status`, `settings:status`.

**Inherited resources the cloud agrees on are hidden**, since there is nothing
to pull or push for them; a line reports how many were left out. An inherited
resource reappears as soon as it differs — out-of-date, new, removed, conflict,
modified, sensitivity-changed — so a parent moving one is never silently
swallowed. `--showInherited` lists them all:

```sh
fcode status --showInherited        # or any per-resource variant above
```

An inherited **sensitive** variable counts as unchanged and is hidden too: its
value is never compared, so it could never report as up to date.

### `fcode diff [<slug>]`

Shows **what** differs, where `status` only says **that** something does: a
git-style unified diff of every file the workspace is stored as, with the cloud
as the old side and the local files as the new one. Per-resource variants take
an optional slug: `processes:diff`, `modules:diff`, `variables:diff`,
`i18n:diff`, `dependencies:diff`, `settings:diff`.

```sh
fcode diff                          # the whole workspace
fcode processes:diff my-process     # one process
```

Use it before resolving a `🔥 (conflict)` from `pull` / `push`, so the user sees
what each side would lose before choosing. Notes:

- **Exits `1` when local and cloud differ**, `0` when in sync — usable as a check.
  A non-zero exit here is the answer, not a failure to report as an error.
- Sensitive variable values are never printed; both sides render as
  `<sensitive value hidden>`, so a changed secret shows in `status` but not here.
- Inherited resources follow the same rule as `status`: the ones the cloud agrees
  on are hidden behind a count, and any a parent has moved **are** diffed, marked
  with the owning workspace. Fix those with `fcode pull`, never a push — they
  stay read-only. Inherited variables diff as `variables.inherited.env`, the
  generated file they live in.

### `fcode i18n:*`

`i18n:pull` / `i18n:push` / `i18n:status` / `i18n:add <locale>` /
`i18n:remove <locale>` / `i18n:reset` sync the workspace's translation files —
`i18n/<locale>.yaml`, plus the read-only, gitignored
`i18n/<locale>.inherited.yaml` that `pull` writes. Aggregate `fcode pull` /
`push` / `status` include locales already. File format, inheritance model, and
the internationalization workflow in `fcode-i18n`.

### Other commands

- **`fcode http`** — a local server replicating the cloud webhook environment
  and serving the form schemas, with per-process webhook auth enforced as in the
  cloud: `references/webhooks.md`.
- **`fcode remote:add` / `remote:set`** — point the folder at another cloud
  workspace (the first pull from a new remote rewrites your files):
  `references/team-and-app.md`.
- **`fcode team:clone` / `team:pull` / `team:status`, `fcode app:push`,
  `fcode app:releases:*`** — every App of a development team at once, the App's
  README and marketplace listing, releases: `references/team-and-app.md` (the
  release procedure is `fcode-release`).
- **`fcode policies:list [--json]`**, run in a workspace — the Factorial policy
  keys a process may name in `factorial.requiredPolicies`, and who holds each:
  `fcode-factorial-actions`.
- **`fcode settings:pull` / `settings:push` / `settings:status`,
  `settings:versions:*`, `settings:aliases:*`** — sync `settings.json`, publish a
  workspace version, move `stable`: `references/settings-json.md`. **Don't create
  versions or move `stable` unless explicitly asked.**

## Process metadata — `metadata.json`

Each process folder holds `processes/<slug>/metadata.json` — the source of
truth for the process's name, description, tags, triggers, and settings. It
round-trips with `push`/`pull`: edit the file and `fcode push` to change these
settings in the cloud, no dashboard needed. Changes show as 🔺 modified in
`fcode status`. Fields: `name`, `description`, `tags`, `webhook` (`enabled`,
`authMode` `NONE` \| `TEAM` \| `CUSTOM`, `auth`), `factorial` (the Factorial
Action block, see `fcode-factorial-actions`), and the legacy `form` /
`uiTrigger` mirrors. Full field table, examples and push rules:
`references/metadata-json.md`.

```json
{
  "name": "Order sync",
  "description": "Syncs Shopify orders into Factorial",
  "tags": ["integration", "shopify"],
  "webhook": {
    "enabled": true,
    "authMode": "CUSTOM",
    "auth": { "variableKey": "SHOPIFY_WEBHOOK_TOKEN" }
  },
  "form": { "enabled": false }
}
```

- **`webhook.auth.variableKey` stores only the variable *name*, never a token.**
- **Call a webhook pinned to `stable`**:
  `https://code.factorialhr.com/platform/api/<team-slug>/webhooks/<process-slug>?version_tag=stable`.
  An unknown or malformed version does not fail the call — it silently runs the
  current version (`references/webhooks.md`).

## Workspace settings — `settings.json`

A singleton file at the workspace root holding workspace-level settings
(`parentTeams`, `zoneId`, `errorHandlerConfig`, `webhookAuth`, `factorial`,
`primaryLocale`, `requiredLocales`, `versions`, `aliases`). Synced by `fcode settings:pull` /
`settings:push` / `settings:status`, and included in plain `fcode push` /
`pull` (pushed last, so a referenced error-handler process exists first).
Settings the workspace inherits are written to the read-only
`settings.inherited.json`. Fields, the error handler, inherited settings and
versioning: `references/settings-json.md`.

## Inherited resources on disk

`fcode pull` writes everything inherited from `parentTeams` alongside the
workspace's own resources: `variables.inherited.env`,
`i18n/<locale>.inherited.yaml`, `dependencies/package.inherited.json` /
`requirements.inherited.txt`, and the inherited process/module folders inside
`processes/` and `modules/`. The CLI keeps them parent-owned:

- **Read-only** — process/module files are written mode `444`; needing a
  `chmod` to edit is the signal to stop and change them in the owning workspace.
- **Gitignored** via a CLI-managed block in `.gitignore`, regenerated on every
  pull — don't hand-edit the block.
- **`fcode push` never uploads them.** One that was modified locally logs a
  warning naming the owning team — restore it with `fcode processes:pull` /
  `modules:pull` (or the aggregate `fcode pull`).
- The `*:status` commands list only the inherited resources that differ from
  the cloud (`--showInherited` for the rest), marking each with an **inherited**
  column naming the owning workspace (`🔗 <slug>`).
- **From a pinned parent you get that version's content, not the parent's
  current code**, and only the resources the pinned version published — a
  process the parent added afterwards is not pulled at all. Changing the pin in
  `settings.json` and pulling again is what moves those files.

Inheritance model (resolution order, overrides, pinning) in
`fcode-core-concepts`.

## The three variables files

Team variables live in three `.env` files at the workspace root:

| File | Holds | Synced |
|---|---|---|
| `variables.env` | The variables this workspace **owns** | Committed; pushed and pulled |
| `variables.inherited.env` | The variables inherited from **parent workspaces** (`parentTeams`) | Pull-only; **gitignored** (the CLI adds the entry) |
| `variables.local.env` | Local-only overrides | Never pushed, never pulled; **gitignored** (`fcode clone` adds the entry) |

**Resolution order for a local run** (highest wins), matching what the cloud
does: `variables.local.env` → `variables.env` → `variables.inherited.env`.

- **A blank value (`KEY=`) is unset, not empty**: it falls through to the layer
  below, and blanking a key the cloud already has can delete it on the next
  push (`references/variables.md`).
- **Adding a key to `variables.env` overrides the inherited one.** Don't copy a
  parent's variables into a child workspace — they already resolve.
- **Sensitive values never leave the cloud**: `pull` writes the placeholder
  `********`. Don't replace it — put the real value in `variables.local.env`
  for local runs. `isSensitive` (in `variables.meta.json`) is immutable once
  pushed. Create one with `fcode variables:add --sensitive`.
- **`FACTORIAL_TOKEN` is needed locally only** — the cloud populates it. How the
  user gets one, and why an installation's token is a company token, not a
  person's: `references/variables.md`.
- Never echo secret values back in output or logs.
