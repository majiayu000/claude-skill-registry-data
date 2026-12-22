---
name: fcode-factorial-actions
description: Expose a Factorial Code process to Factorial as a Factorial Action — the `factorial` block in a process's metadata.json (master switch, awaitResult, requiredPolicies, and the uiTrigger / form / agentTool / backend entry points), the Factorial One tool contract (description, effect, whenToUse, whenNotToUse, preconditions, doesNotDo, degradation, simulatesFor), the reserved lifecycle slugs, the parameters schema as the contract with Factorial, and how the legacy `form` / `uiTrigger` blocks are kept mirrored. Use when configuring how Factorial reaches a process, writing an agent tool contract, or filling the "Trigger from Factorial" section of a process.
license: MIT
metadata:
  category: factorial-code
---

# Factorial Code — Factorial Actions

A **Factorial Action** is a process that the customers who installed an App
reach from **inside Factorial**, without knowing Factorial Code exists. One
process is one action, and the same action can be exposed through several
**entry points** at once — a button in the Factorial UI, a form, a Factorial One
tool, a backend job. Whatever the entry point, Factorial sends the process its
parameters and, when asked to, waits for the result; the process does not know
which entry point started it, so one implementation serves all of them.

Everything an action needs lives in **one settings block, `factorial`**: the
**Trigger from Factorial** section of the process page in the console, or the
`factorial` key of `processes/<slug>/metadata.json` (round-tripped by
`fcode pull` / `fcode push`, field reference in `fcode-cli`).

## What is live today

- The `factorial` block in the console, in `metadata.json`, and as `settings.factorial` in the API
- **Factorial One tools**: the assistant reads the `agentTool` contract, picks the process when a request matches it, and calls it — asking for approval first unless `effect` is `READ`
- The **Actions API** Factorial invokes through: list a company's actions, read an action's form schema, invoke it, issue upload grants, and list an app's declared actions before it is installed
- **`requiredPolicies` enforced** on every request Factorial makes for a person: before it reads the schema (so before a pre-render), issues an upload grant or invokes the action; the `install`, `settings` and `uninstall` actions also require the permission to install integrations. Such a request carries `fcode.context.factorial`. A schema read from a public link, or by a service that names no person, has no checked viewer and no `fcode.context.factorial`. This is the one full statement of the gate; other skills point here
- **`uiTrigger`**: the button lists and runs over this contract, addressed by an opaque `action_id` — no process slug reaches the browser
- **`form`**: a form opened from Factorial submits through Factorial's backend, which carries the user's identity and injects the trusted context
- **A form requires Factorial authentication unless `form.public` releases it**, which is the switch for the auth mode the form endpoints check
- **File parameters** (`x-fcode-file`) uploaded straight to Factorial Code storage with a grant, the submission carrying the `fcode.storage://` path
- **Entity parameters** (`x-fcode-entity` + the `ui:widget` of the same name: `employee`, `team`, `workplace`, `legalEntity`) rendered as Factorial's own pickers, the submission carrying the records' IDs; any other record as a select a pre-render fills (field contract in `fcode-json-schema`)
- `uiTrigger.label` localized with `fcode.i18n("key")` tokens on the `?locale=` listing
- `lifecycleRole` derived from the reserved slug and tagged in the console

So today `uiTrigger`, `form`, `agentTool`, `requiredPolicies`, `awaitResult`
and `backend` all do something. The first backend caller is the on-premise
agent: Factorial runs an App's `onprem-agent-events` process through `backend`
for every agent event (see `fcode-onprem-agent`). Other Factorial backend jobs
will use the same entry point, so fill it in where a process is meant for one.

## Gotchas

- **Exposing a One tool needs no `one:read` / `one:write` scope.** One
  invokes it from the `factorial` block. Those scopes are for an App whose
  own code calls Factorial One through the API (`fcode-ama`
  references/journey.md §2).
- **`enabled` is a master switch.** While it is `false` nothing below is
  exposed, whatever each entry point's own `enabled` says. Turning it back on
  restores the entry points exactly as they were.
- **`awaitResult` defaults to `true` (synchronous).** The legacy `uiTrigger`
  defaulted to fire-and-forget. The mirror copies `factorial.awaitResult` into
  `uiTrigger.awaitResult`, so a button moved to the `factorial` block **becomes
  synchronous** unless you write `"awaitResult": false`. Keep synchronous
  actions under the ~50 s budget (`fcode-ui-triggers`).
- **`requiredPolicies` only accepts supported keys — look them up, never guess.**
  Run `fcode policies:list` (or `--json`) in the workspace: it prints every
  supported key and who holds it, and the platform keeps that list, so it is
  always current. A push naming any other key fails and the error lists the
  supported ones. A key that reads right is not enough (`company.admin` does
  not exist). Prefer several small alternatives over one long group.
- **A key stored before the check existed locks the action.** Processes saved
  earlier may still hold an unsupported key such as `company.admin`. Factorial
  never grants a key it does not know, so the AND-group holding it always fails
  — with no other alternative, nobody can run the action — and the next push of
  that process is refused until the key is replaced from `fcode policies:list`.
- **No policies means open — only for actions meant for everyone.** An empty
  list, or no list at all, lets anyone who can reach the entry point run the
  action — the entry point's own gate (a button's location permissions, an
  installed app) is all that remains; only `install`, `settings` and
  `uninstall` keep a gate of their own (below). Leave it empty only when that
  is the intent. When an action should be restricted but no supported key
  fits, never fall back to empty: use a stricter key (`company.manage_admins` when in doubt)
  and ask the Factorial Code team to add the right one. An empty *group* inside
  a non-empty list is dropped rather than treated as "allow all", so
  `[["a"], []]` still requires `a`.
- **Only `uiTrigger.label` is translatable.** It is the one text users see, so
  it takes `fcode.i18n("key")` tokens (`fcode-i18n`). The `agentTool` texts are
  for the model — plain text, one language, never shown to users. The process's
  own `name` / `description` serve humans and the marketplace card; the block
  has no title of its own.
- **An unset `effect` is treated as `DESTRUCTIVE`.** Every tool fails closed
  (approval + "cannot be undone" warning) until you say `READ` or `WRITE`.
- **The four lifecycle slugs are reserved.** `install`, `settings`,
  `uninstall`, `sync` mean something to Factorial regardless of the block. Do
  not give an ordinary action one of them, and never make a lifecycle form an
  App tool. See "Reserved lifecycle slugs".
- **Omit the defaults.** `fcode pull` leaves out `awaitResult` when `true`,
  `requiredPolicies` when empty, `form.public` and `form.appTool` when `false`,
  unset `agentTool` texts and empty lists, and any sub-block whose `enabled` is `false`. A process
  not exposed to Factorial has no `factorial` key at all. A partial update
  leaves the unnamed fields unchanged.
- **Legacy `form` / `uiTrigger` keys still round-trip.** When a file carries
  both, `fcode push` sends `factorial` and lets the mirror update the rest.
  Prefer writing `factorial` (below).

## The `factorial` block, field by field

```json
{
  "factorial": {
    "enabled": true,
    "awaitResult": false,
    "requiredPolicies": [["company.manage_timeoff"], ["company.manage_admins"]],
    "uiTrigger": { "enabled": true, "locationId": "calendar.header.admin", "label": "fcode.i18n(\"acme.approve.button\")", "icon": "Bell" },
    "form": { "enabled": true, "public": false, "appTool": true },
    "agentTool": { "enabled": true, "description": "…", "effect": "WRITE" },
    "backend": { "enabled": true }
  }
}
```

| Field | Type / default | Meaning |
|---|---|---|
| `enabled` | boolean, `false` | Master switch for every entry point below |
| `awaitResult` | boolean, `true` | `true`: Factorial waits and receives the process's return value **unchanged** (`fcode-ui-triggers`). `false`: Factorial only learns the execution **started**; the process reports back itself (FactorialClient, notification). Use `false` for imports and bulk work |
| `requiredPolicies` | `string[][]`, `[]` | **OR of AND-groups** of Factorial policy keys the user must hold: `[["a","b"],["c"]]` reads *(a and b) or c*. Empty = anyone who reaches the entry point. Only the keys `fcode policies:list` prints. Console: one alternative per line, commas between the keys of a group |
| `uiTrigger.enabled` | boolean | Render the action as a button inside Factorial |
| `uiTrigger.locationId` | string | Factorial UI location the button renders at (e.g. `calendar.header.admin`). **Required while enabled**, ≤ 200 chars, given by the Factorial team owning the page — see `fcode-ui-triggers` for the location contract |
| `uiTrigger.label` | string | Button text. **The only i18n field**: plain text or `fcode.i18n("key")` tokens |
| `uiTrigger.icon` | string | Allowlisted icon name (`fcode-ui-triggers`); omit for a text-only button |
| `form.enabled` | boolean | Expose the parameters as a form (`fcode-forms`). Same switch and same quota as the Forms flag |
| `form.appTool` | boolean, `false` | Offer the form to the company's users **on the App's own page** in Factorial, among the things the App lets them run — a "Report a sync issue" or "Sync now" form. Leave it `false` for a form the App opens itself. A `settings` form may also set it; an `install` or `uninstall` form never does, and the platform refuses it there |
| `form.public` | boolean, `false` | Releases the form to anyone holding its link, with no Factorial account. It is the switch for the legacy `form.authMode`, which the form endpoints enforce, and the two are kept mirrored: on writes `NONE`, off writes `FACTORIAL`. Leave it off unless the form is meant for people outside Factorial; nothing authenticates a caller once it is on |
| `agentTool.enabled` | boolean | Let the Factorial One assistant call the process as a tool. The rest of the sub-block is the tool contract (next section); on a lifecycle form it guides One through the form (see "Reserved lifecycle slugs") |
| `backend.enabled` | boolean | Let Factorial backend jobs run the process with no user in front of it |

## The Factorial One tool contract (`agentTool`)

The parameters schema tells the assistant **what the tool takes**; this block
tells it **what the tool is for**. Plain text, no i18n. It describes one
process; the App as a whole is described to One by the workspace setting
`factorial.agentDescription` (`fcode-cli`; what to write: `fcode-ama`).

| Field | Type | What it buys the model |
|---|---|---|
| `description` | string | What the tool does, one or two sentences: name the object it acts on and the outcome. This is what user requests are matched against |
| `effect` | `READ` \| `WRITE` \| `DESTRUCTIVE` | `READ` runs without asking; `WRITE` asks for approval; `DESTRUCTIVE` asks and warns it cannot be undone. **Unset ⇒ `DESTRUCTIVE`** |
| `whenToUse` | string | The situation the tool is meant for, phrased as a user would ask |
| `whenNotToUse` | string[] | Look-alike situations that are *not* a match, one per entry — name the neighbour tool to use instead |
| `preconditions` | string[] | What must already be true before calling, one per entry; the assistant checks or asks instead of calling and failing |
| `doesNotDo` | string[] | Side effects a user might assume and the tool does not have, one per entry |
| `degradation` | string | What happens on partial success: what is done, what is skipped, how the result says so |
| `simulatesFor` | string | Slug of the process this one **previews** (a dry run of it). Free text, not validated yet |

### Writing good contract texts

- **Plain language, no i18n, one language.** Write for a model reading English,
  not for a screen. Never put `fcode.i18n(...)` tokens here.
- **`description`: object + outcome.** "Approves every pending time-off request
  of a team" beats "Time-off tool".
- **One situation in `whenToUse`.** If you need "or", you probably have two
  tools. Phrase it the way the user would ask.
- **Name neighbour tools in `whenNotToUse`.** "The user wants a single request
  approved: use `approve-timeoff-request`." Each entry is one situation.
- **`preconditions` are checkable facts** ("the team has at least one pending
  request"), not advice.
- **`doesNotDo` lists what a user would assume.** Notifications, side writes,
  undo — say what is *not* happening so the assistant can offer the missing
  step.
- **`degradation` describes the partial outcome**, so the assistant can explain
  it instead of reporting a failure.
- **A dry-run process points at its real one with `simulatesFor`** and is
  itself `READ`; the real one is `WRITE` or `DESTRUCTIVE`.

## Reserved lifecycle slugs

| Slug | Role | What the platform does |
|---|---|---|
| `install` | The form Factorial shows when a company installs the App | Derives `lifecycleRole: INSTALL` |
| `settings` | The form an installed company uses to configure the App | `SETTINGS` |
| `uninstall` | Runs when the company removes the App | `UNINSTALL` |
| `sync` | The sync process of an integrations-framework App | `SYNC` |

`lifecycleRole` is **read-only**: the platform derives it from the reserved
slug (or from a legacy role where one is still stored, below), the console shows a tinted **Install / Settings / Uninstall / Sync** tag
in the processes list and the process header, the CLI and API report it, and
nothing ever writes it (it is not in `metadata.json` and not in the content
hash). `install`, `settings` and `uninstall` are the marketplace lifecycle
forms; they still take `factorial.form.enabled` like any form. The pre-render
pattern for re-opened install/settings forms is in `fcode-forms`. A form's
pre-render also gets `fcode.context.factorial` when Factorial opens the form;
how to use it, and its limits, are in `fcode-forms`
(`references/advanced.md` "Who is opening the form").

The rules for lifecycle forms:

- **The slug is the whole rule.** A process slugged `install`, `settings` or
  `uninstall` is that form; nothing else needs setting. When the `install`
  form runs successfully, the platform moves the installation from
  `configuration_pending` to `active`.
- **Factorial decides who may open and submit them**, with the permission to
  install integrations on top of any `requiredPolicies` ("What is live today").
  When `fcode.context.factorial` is present, the process and its pre-render do
  not check the installer again. A lifecycle form made `form.public` loses that
  gate: then `fcode.context.factorial` is absent and nothing has checked the
  caller.
- **Never write `form.appRole`.** It is retired: `fcode push` refuses a process
  whose `metadata.json` carries it, with a message per process, and `fcode pull`
  no longer writes it.
- **A form offered to the company's users on the App's page is
  `factorial.form.appTool: true`.** The `settings` form may set it too, to be
  offered again from the App's page. The `install` and `uninstall` forms never
  set it, and the platform refuses it: one re-runs the setup, the other removes
  the installation.
- **`agentTool` is optional on `install`, `settings` and `uninstall`** (not
  `appTool`, which stays refused on install and uninstall). Leave it off and
  Factorial One still opens the form for the user. Turn it on and
  its contract texts become the guidance One follows to fill the form in:
  `description` says what the form sets up and how to fill it in, `whenToUse`
  when to open it, `preconditions` what to check first, `doesNotDo` what the
  user should not expect. In Factorial's web app One still opens the form in a
  card for the user to submit; outside it, One may run the process from the
  conversation — so set `effect` to `WRITE` for `install` and `settings` and
  `DESTRUCTIVE` for `uninstall`. The texts are worth most on a form that needs
  judgment, such as a mapping.
  On a multi-process flow One fills in each step as it opens; how to make the
  steps fillable is in `fcode-forms` (`references/multi-step.md`).

`processes/install/metadata.json` needs nothing lifecycle-specific:

```json
{
  "name": "Connect Linear",
  "factorial": { "enabled": true, "form": { "enabled": true } }
}
```

A `settings` form that maps SILTRA contingencies to absence types, with the
guidance on:

```json
{
  "name": "Map absence types",
  "factorial": {
    "enabled": true,
    "form": { "enabled": true },
    "agentTool": {
      "enabled": true,
      "description": "Maps each SILTRA contingency type to one of the company's absence types, so imported leaves land on the right one. To fill it in, read the company's absence types and pair each contingency with the closest one; ask the user only about the pairs you are unsure of.",
      "effect": "WRITE",
      "whenToUse": "The user wants to set up or change how SILTRA contingencies map to absence types.",
      "preconditions": ["The company has at least one absence type."],
      "doesNotDo": ["It does not create absence types.", "It does not re-import leaves already imported."]
    }
  }
}
```

`sync` is different: it is **not a Factorial Action**, so the `sync` the
`base-integration-app` workspaces ship (and its sibling `validate`) keeps
`factorial.enabled: false` on purpose. The monolith reaches it through the
dashboard's `apps/sync` (and `apps/validate`) route, which relays the request to
the process's **webhook** in the company's `deploy-` workspace (for the team's
own demo company with no dev installation, the App's shared `dev-` workspace).
The process is inherited, so an integration doesn't override it. In the base,
keep `webhook.enabled: true` and `factorial.enabled: false`. Enabling the
`factorial` block or its `backend` entry point adds nothing to that path.

**Legacy roles.** Older processes may still hold a role in the cloud, such as a
lifecycle role on a slug that is not reserved (`acme-install`). The role stays
in the cloud and keeps working; deleting the line from `metadata.json` does not
remove it. Do not rename such a process by renaming its folder: `fcode push`
pairs processes by slug, so a renamed folder creates a second process instead of
renaming the first. A declared legacy role still wins over the slug, and when
two processes claim one lifecycle slot the alphabetically-first slug wins.

## Parameters: the contract with Factorial

Whatever the entry point, what Factorial sends is described by the process's
`parametersSchema.json` (`fcode-json-schema`). The form renders it, the
assistant reads it to know what the tool takes, Factorial validates against it.
Give every parameter a `title` and a `description`, list the mandatory ones in
`required`, and treat any schema change as a change to **what Factorial may
call you with**. Who calls is not a parameter: it arrives in
`fcode.context.factorial` (`fcode-forms`, "What a form may trust").

## The transition from `form` and `uiTrigger`

The `factorial` block supersedes the **Forms** flag (`form`) and the **UI
trigger** button (`uiTrigger`). Both stay for now and the platform keeps them
**mirrored**: whichever side you write, the other is updated, last write wins.

| Writing `factorial`… | …updates the legacy setting |
|---|---|
| `enabled && uiTrigger.enabled` | `uiTrigger.enabled` |
| `uiTrigger.locationId`, `uiTrigger.icon`, `uiTrigger.label` | the same keys of `uiTrigger` |
| `awaitResult` | `uiTrigger.awaitResult` |
| `enabled && form.enabled` | `form.enabled` |

Writing the legacy blocks mirrors the same fields back, and `factorial.enabled`
turns on as soon as any entry point is enabled.

**Prefer `factorial`**: write it in new processes, and when touching an old
`metadata.json`, move the settings into it rather than editing `uiTrigger`.

**Identity is no longer read from the parameters.** Earlier versions of these
skills said that `company_id`, `access_id` and `triggered_from_location` in
`fcode.context.parameters` were safe to authorize on. They are not: they are
whatever the browser sent. When you touch a process written from that
guidance, read the company and the person from `fcode.context.factorial`
instead (`fcode-forms`, "What a form may trust"). A process that still
authorizes on the parameters is a Blocker at validation (FORM-03).

## Worked example — SILTRA FIE import (dry run + apply)

Adapted from the `siltra-integration-app`: `fie-import` reads the `.msj` file
a company downloads from SILTRA and **reports** which sick leaves it would
create, link or close in Factorial, writing nothing; `fie-import-apply` does the
writing, in the background.

`processes/fie-import/metadata.json`:

```json
{
  "name": "FIE Import",
  "description": "Reads the .msj file the company downloads from SILTRA and shows what importing it would change in Factorial. Writes nothing — the import only happens after confirmation.",
  "tags": ["inbound", "siltra", "fie"],
  "factorial": {
    "enabled": true,
    "requiredPolicies": [["company.manage_timeoff"], ["company.manage_admins"]],
    "uiTrigger": {
      "enabled": true,
      "locationId": "calendar.header.admin",
      "label": "fcode.i18n(\"calendar.import.fie.button\")",
      "icon": "Upload"
    },
    "form": { "enabled": true },
    "agentTool": {
      "enabled": true,
      "description": "Reads a SILTRA FIE transmission (.msj) and reports which sick leaves it would create, link or close in Factorial, and which events it would leave out and why. It writes nothing.",
      "effect": "READ",
      "whenToUse": "The user has downloaded a FIE file from SILTRA and wants to know what importing it would change before anything is written.",
      "whenNotToUse": [
        "The user has already reviewed the report and wants the leaves written: use fie-import-apply.",
        "The file is not a SILTRA .msj transmission."
      ],
      "preconditions": ["The .msj file has been uploaded and its storage reference is passed as msj_file."],
      "doesNotDo": ["It does not create, change or close any leave.", "It does not notify employees or managers."],
      "degradation": "If Factorial cannot be consulted, the report still lists every event in the file, marked as not compared against Factorial.",
      "simulatesFor": "fie-import-apply"
    }
  }
}
```

`processes/fie-import-apply/metadata.json` — no button, no form, asynchronous,
and the write side of the pair:

```json
{
  "name": "FIE Import — apply",
  "tags": ["inbound", "siltra", "fie"],
  "factorial": {
    "enabled": true,
    "awaitResult": false,
    "requiredPolicies": [["company.manage_timeoff"], ["company.manage_admins"]],
    "agentTool": {
      "enabled": true,
      "description": "Writes the sick leaves a SILTRA FIE transmission describes into Factorial: creates, links or closes them.",
      "effect": "WRITE",
      "whenToUse": "The user has seen the fie-import report for a file and asks to apply it.",
      "whenNotToUse": ["The user only wants to know what the file would change: use fie-import."],
      "preconditions": ["fie-import has reported on this same file and the user confirmed the result."],
      "doesNotDo": ["It does not send SILTRA anything back.", "It does not notify employees."],
      "degradation": "Leaves that fail to write are skipped and listed in the result; the rest are applied."
    },
    "backend": { "enabled": true }
  }
}
```

The policy keys are illustrative — take the real ones from Factorial's policy
catalogue. Read the parameters as usual (`fcode.context.parameters.msj_file`,
an `fcode.storage://…` reference — `fcode-forms`).

## Checklist before shipping

1. `factorial.enabled` on, and only the entry points you mean to expose enabled.
2. `awaitResult` decided explicitly: `false` for anything slow; a synchronous
   action returns a shape the entry point it runs under can read.
3. `requiredPolicies` keys taken from `fcode policies:list`, not guessed. Empty
   only for an action meant for anyone who reaches it; a restricted action with
   no fitting key uses a stricter one, never an empty list.
4. `agentTool`: `effect` set, `whenNotToUse` names the neighbour tools, dry runs
   point at their real process with `simulatesFor`.
5. No ordinary action uses `install`, `settings`, `uninstall` or `sync` as slug;
   lifecycle forms use the reserved slugs, with no `form.appRole`, and the
   install and uninstall forms have no `appTool: true`; the schema has titles,
   descriptions and `required`. A lifecycle form with `agentTool` on has texts
   that guide One through the form and `effect` `WRITE` (install, settings) or
   `DESTRUCTIVE` (uninstall).
