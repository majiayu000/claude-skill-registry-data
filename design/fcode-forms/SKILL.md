---
name: fcode-forms
description: Build a Factorial Code process's input-parameter form shown inside Factorial — enabling it, where it appears (install/settings/uninstall, App page, action dialogs, Factorial One), who may open it and what a public form means for the process behind it, driving behavior from the process return value, multi-step flows, OAuth connect, pairing tables, tables, Set up with One, pre-render and variables, and file uploads. Use when configuring, building, or wiring up a Factorial Code (fcode) form.
license: MIT
metadata:
  category: factorial-code
---

# Factorial Code — Forms

A Factorial Code Form is a process's input-parameter form shown **inside
Factorial**. Each submission starts a process execution with the form data, and
the process's return value decides what the user sees next (a message, inline
errors, the next step). For the schema itself, see `fcode-json-schema`.

Forms are not embedded on external pages: there is no supported script,
React component or modal for third-party sites. A form a user meets lives in
Factorial (table below), or — only with `factorial.form.public` — behind its
own link.

## Gotchas

- **The form *is* the process's `parametersSchema.json`** — there is no separate
  form definition. To change fields/validation/labels, edit the schema.
- **Never ask for a Factorial ID as text** — use a native picker (employees,
  teams, workplaces, legal entities) or a select a pre-render fills
  (`references/advanced.md` §A select of Factorial records). Pickers only
  render inside Factorial; see `fcode-json-schema` for public forms.
- **The `Forms` flag must be enabled** — in the **Trigger from Factorial**
  section of the process Dashboard, or via `factorial.form.enabled` (legacy:
  `"form": { "enabled": true }`) in the process's `metadata.json` + `fcode push`
  — or the form isn't offered anywhere.
- **A form requires a Factorial identity unless you release it.** A form is
  reached through Factorial, which authenticates the person and injects the
  trusted `fcode.context.factorial`; an anonymous request with the team and
  process slugs gets a `404`. `factorial.form.public` opts out of that for the
  forms that genuinely need it. Either way the process behind the form is the
  guard for *what* the caller may do (below).
- **A form is configured in `factorial.form`**, the Factorial Action block
  (`fcode-factorial-actions`). `form.enabled` still works and is kept mirrored.
  A form offered to users on the App's own page is `factorial.form.appTool`;
  the install / settings / uninstall forms are the processes with those
  reserved slugs (`fcode-factorial-actions`).
- **A schema can't carry executable JavaScript or CSS**, and messages are
  markdown — raw HTML is never rendered. React to input with conditional
  fields, action buttons or steps (`references/advanced.md` "Reacting to user
  input").
- **Never put secrets in the schema or its variables** — they reach the
  browser (see "What a form may trust").
- **Fallback `variables` go in `embedFormOptions.variables`** at the schema
  root — a root-level `variables` key is never read. And a `$ref` to a
  variable that is missing, `null`, `false`, `0` or `""` **removes the node**
  (`references/advanced.md` "Variables").
- **Connecting a third-party account (Slack, GitHub, …) is a schema feature** —
  `"ui:widget": "oauth"` plus an `fcode.oauth` flow whose completion redirects to the
  SDK's callback page. Never ask users to paste an API token into a form when
  the vendor offers OAuth. See `references/oauth.md`.
- **Mapping many Factorial records to another system is a pairing table**
  (`"ui:field": "pairing"`), not a dropdown per record. A row's proposal goes in
  `x-fcode-suggestion`, never in `default`. See `references/pairing-tables.md`.
- **Any other grid of values is a table** (`"ui:field": "table"`): fixed rows
  from an `object`, a list the user edits from an `array` of objects. See
  `references/tables.md`.
- **A second way to submit is an action button, not a checkbox the user ticks
  before submitting**: a `boolean` with `"ui:field": "button"`, which the
  process receives as `true`. An irreversible action is confirmed with a
  checkbox named in the button's `enabledWhen`, never a second dialog (the
  form is already in one). See `references/buttons.md`.
- **A settings form split with `ui:steps` uses `"navigation": "free"`** (tabs,
  save from any of them); the default is a wizard. See `references/multi-step.md`.
- **A wizard step whose answer the next one needs holds its "Next"** with the
  step's own `enabledWhen` (tick at least one option, an authorisation box),
  rather than `required` and an error after the click. See `references/multi-step.md`.
- **A "Set up with One" button is a `"type": "object"` property drawn by
  `"ui:field": "launch-one"`** that hands the form to One to fill in, never to
  save. Its
  `prompt` and `context` are sent to One: never put secrets in them. See
  `references/set-up-with-one.md`.
- **Form text is translated with `fcode.i18n("key")` tokens in the schema**,
  substituted server-side before the schema is served. See `fcode-i18n`.
- **Form submissions run under a request timeout** (about a minute) — keep the
  synchronous process fast, or run long work asynchronously (see below).
- **A fixed wizard across processes is a flow, not a `nextProcessId` chain**:
  declare every step in the entry form's `ui:steps` (`process` steps take
  slugs) and return no `nextProcessId` on the default path. The user can go
  back and re-submit, so every process in a flow must be safe to re-run. See
  "Multi-step forms" and `references/multi-step.md`.
- Drive the UX from the **process return value** (below): there is no
  client-side callback to hook into.

## Enable a form

1. Create the process and define its input parameters (these become the fields).
2. Enable the `Forms` flag — either in the **Trigger from Factorial** section of
   the process Dashboard, or from the CLI workspace in
   `processes/<slug>/metadata.json`, then `fcode push`:

```json
{
  "name": "Contact request",
  "tags": [],
  "factorial": { "enabled": true, "form": { "enabled": true } }
}
```

The form is one entry point of a **Factorial Action** — the same `factorial`
block also holds the button, the Factorial One tool and the backend job
(`fcode-factorial-actions`, field reference in `fcode-cli`), and its
`requiredPolicies` decide who may run it. The legacy top-level
`"form": { "enabled": true }` still works and is kept mirrored with
`factorial.form.enabled`; prefer `factorial` in new work.

Read submitted values in process code like any parameters:
`const { context: { parameters } } = fcode;`

## Where forms appear in Factorial

| Form | Where the user meets it | How it is declared |
|---|---|---|
| **Install** | When a company installs the App, under Integrations | The process slugged `install` |
| **Settings** | When an installed company configures the App | The process slugged `settings` |
| **Uninstall** | When a company removes the App | The process slugged `uninstall` |
| **App tool** | A tab on the App's page in Factorial | `factorial.form.appTool: true` |
| **Action form** | A dialog opened from a button the action places in Factorial (`fcode-ui-triggers`) | `factorial.uiTrigger` next to `factorial.form` |
| **Factorial One** | A card in the One chat, when One opens a lifecycle form | The lifecycle forms above; see `references/set-up-with-one.md` |

The lifecycle slugs are reserved — the slug alone makes a process that form;
the rules, including what never to write, are in `fcode-factorial-actions`. An
`install` or `settings` form is re-opened after the app is configured, so it
should show the **current** values rather than an empty form — the
`preRenderProcess` pattern for that is in `references/advanced.md`.

Factorial draws every form with its own design system (f0); install, uninstall
and action forms open in a dialog, App tools as a tab. Design for that: confirm
an irreversible action with a checkbox in the form, not a second dialog.

## What a form may trust

A form is reached through Factorial, which authenticates the person opening it:
the install / settings / uninstall screens, the forms an App offers on its own
page and the action dialogs all go through Factorial's backend. It checks the
action's `requiredPolicies` before the process or its pre-render runs
(`fcode-factorial-actions`, "What is live today"); a person who fails gets not
found. It injects the trusted `fcode.context.factorial`. An
anonymous request holding the team and process slugs gets the same `404` as a
form that doesn't exist.

Unless the form sets `factorial.form.public`
(`"factorial": { "enabled": true, "form": { "enabled": true, "public": true } }`).
That flag releases it to anyone holding its link, with no Factorial account,
and then nothing has authenticated the caller at all: the `company_id` and
`access_id` such a submission carries are whatever the request sent, and
`fcode.context.factorial` is absent. Turn it on only for a form meant for
people outside Factorial, and treat everything below as the only protection it
has. It is the **Authentication** field next to the Form switch on the
Dashboard and the legacy `form.authMode` (`NONE` when public), kept mirrored;
a push from a file without `"public": true` makes the form private again
(`fcode-cli`).

That settles *who* is calling. It settles nothing about *what* they submitted,
so the process behind the form is still the guard:

- **Treat every submitted parameter as caller-controlled** — including values
  the form pre-filled or hid (`company_id`, `triggered_from_location`,
  `access_id`). Never authorize on them: read the company and the person from
  `fcode.context.factorial`, and check every value before acting on it.
- **Don't repeat Factorial's checks.** Opened from Factorial, the process runs
  only for a person who passed the ones above, so it needs no policy check of
  its own, and `fcode.context.factorial` carries no policies to check. Check
  only what is narrower than the action's policies, such as the teams the
  App's settings name. A public form has had no such check.
- **Return nothing the caller shouldn't already have** — the result of a
  submission, and a `preRenderProcess`'s `variables`, reach whoever opened the
  form. A pre-render has no trusted viewer on a public form
  (`references/advanced.md` "Who is opening the form").
- **Keep credentials one-way**: a settings form reports only *whether* a secret
  is set, never its value (`references/advanced.md`). The platform strips the
  `default`/`examples`/`const` of `isSensitive` fields from the schema it
  serves, but a secret put in a label, a markdown block or a `variables` node
  still reaches the caller.
- **Hiding a field is not a permission.** Factorial One reads the schema
  without its `ui` keys, and anyone can submit any values: a rule the form's
  look enforces must be enforced again by the process.

## Handle submission results

A loading overlay shows during execution (its text is
`embedFormOptions.loadingOverlayContent` at the schema root); on success the
form is replaced with a success message, on error an error message. **Drive
what happens from the process return value:**

```js
return { message: "Thanks, **we received your request**." };                // success message (markdown)
return { message: "| Item | Status |\n|---|---|\n| Sync | Done |" };        // GFM tables work too
return { status: 400, body: { formErrors: {                                 // inline validation errors
  fields: { email: "Invalid email." }, global: ["A global error."] } } };
return { status: 400, body: { errorMessage: "**Sync failed** — retry." } }; // error message (markdown)
return { redirect: { url: "https://example.com", timeout: 2000 } };         // redirect after submit
```

Without a `message`, a default confirmation is shown; a thrown error or a
timeout shows a generic error. A `redirect` URL must be `http(s)` (any other
scheme is ignored with a console warning). Install and uninstall forms record
the installation first and then navigate, so a redirecting form that also wants
its `message` read sets a `timeout`.

**Close the dialog when there is nothing left to show.** A last screen the user
only acknowledges ("Got it" on a report with nothing to apply) returns
`close: true`, and the dialog an action's form opened in inside Factorial closes
as soon as the submission succeeds, with no result screen:

```js
return { close: true, message: "Nothing to apply: the file changes nothing in Factorial." };
```

Keep a `message` that reads on its own: wherever the form is not in a dialog
(install, settings and uninstall pages, App tools, an embedding page) it is shown
as usual. `close` counts only when it is exactly `true`, on a result that goes
nowhere else: with a `nextProcessId` or a flow step the next form opens instead.
It is a result field, not a schema option, so the process decides after it ran —
close on the quiet path, and return an `errorMessage` when something went wrong.

When a submit fails, with the process's `formErrors` or the form's own
validation, the form brings the first error into view, opening its step first
in a `ui:steps` form: a field's error with its field focused, or, when only the
form as a whole has one (a `global` error), its message. A field error is seen
even on a long form submitted from its foot, so there is no need to repeat it
in a global message. An error inside a table's or a pairing table's cells is
marked there but does not move the view.

**Messages are markdown, not HTML.** `message`, `errorMessage` and a schema's
`markdown.before`/`markdown.after` blocks render as GitHub Flavored Markdown —
tables, headings, links, images, code blocks, task lists. Raw HTML is
**dropped, never rendered** (so nothing authored can execute).

**Code blocks get a Copy button**, and `collapsed` / `title="…"` after the
language hide a long command behind **Expand/Collapse** — syntax and pitfalls in
`references/advanced.md` "Code blocks in messages".

## Keep it fast, or go async

The submission waits for the process to finish, under a request timeout (about a
minute). Heavy work done inline — slow API calls, large exports, multi-record
syncs — will blow the timeout and fail the submit.

**Go async when the work can be slow:**

- **Hand off to another process** — kick off the heavy work with
  `fcode.processes.run("process-identifier", options)` (see `fcode-javascript` /
  `fcode-python`) and return a quick acknowledgement (`message`)
  rather than awaiting it inline.
- **Make the action asynchronous** — with `factorial.awaitResult: false`
  (`fcode-factorial-actions`) Factorial only learns that the execution
  started; the process reports back itself (FactorialClient, a notification).
  It applies to every entry point of the action.

**Stay synchronous only when** the request is genuinely fast, or when data must
flow between steps. For passing data, don't block the submit — instead:

- **`preRenderProcess`** computes server-side `variables` before the form
  renders (see `references/advanced.md`). Opened from Factorial, it can trust
  `fcode.context.factorial` (who is looking) to adapt the form, never its
  parameters; hiding fields is UX only (`references/advanced.md` "Who is
  opening the form").
- **Multi-step forms across processes** — a multi-process flow, or
  `nextProcessId` chaining — carry state forward in `steps` + `variables`
  (below). If the steps are only visual — no work between them — use
  `ui:steps` instead and keep a single process.

## Multi-step forms

Three mechanisms, and picking the right one matters:

| Mechanism | Processes | Executions | Use when |
|---|---|---|---|
| **`ui:steps`** — steps within one form | one | one, after the last step | The split is purely visual; all the logic lives in one process |
| **Multi-process flow** — `process` steps in `ui:steps` | one per form | one per form | An intermediate step must execute something (validate externally, store a credential the next form needs) **and** the steps are known up front |
| **`nextProcessId`** — chaining | one per form | one per form | Each process decides at run time which form comes next |

They compose: a flow's entry form splits into `fields` steps, and a chained
process's form can itself declare `ui:steps`. A wizard whose processes always
return the same fixed `nextProcessId` is a flow written the hard way — declare
the flow instead, so the user gets one navigation and can go back.

**When a form grows long — roughly ten fields or more — split it with
`ui:steps`**, grouping related fields per step with the required ones early.

Detail for each mechanism — `ui:steps` layout and navigation, holding a step's
"Next" with `enabledWhen`, the worked multi-process install flow, `steps` +
`variables` state, `nextProcessId` — is in `references/multi-step.md`.

## Form features in references

Read these with `skill_read` when the form needs the feature:

| File | Read it when the form needs |
|---|---|
| `references/multi-step.md` | Steps (`ui:steps`), a wizard across processes (`process` steps), or `nextProcessId` chaining |
| `references/oauth.md` | To connect a third-party account (Slack, GitHub, …): `"ui:widget": "oauth"` and the `fcode.oauth` flow |
| `references/buttons.md` | Submit button text or variant, or action buttons (`"ui:field": "button"`): Check connection, Skip, Disconnect |
| `references/pairing-tables.md` | To map Factorial records to another system's records (`"ui:field": "pairing"`, `x-fcode-suggestion`, `x-fcode-status`) |
| `references/tables.md` | A grid of values or an editable list of rows (`"ui:field": "table"`) |
| `references/set-up-with-one.md` | A "Set up with One" button (`"ui:field": "launch-one"`) that hands the form to One |
| `references/advanced.md` | How forms look inside Factorial, variables (`embedFormOptions.variables`, `$ref` and Mustache, precedence, the empty-value rule), the server-side pre-render (who is opening the form, pre-filling current values into install/settings forms, a select of Factorial records), reacting to user input without client code, code blocks in messages |

## Automatic file uploads

A file field is `"type": "string"` with a `"ui": { "ui:widget": "file" }` key
**inside the property**:

```json
{
  "properties": {
    "inputFile": { "type": "string", "ui": { "ui:widget": "file" } }
  }
}
```

(A root-level `ui` map keyed by field name — rjsf's `uiSchema` convention — is
also merged, but per-property `ui` is the documented form; the root `ui` is
mainly for form-level options like `ui:submitButtonOptions`. For secret inputs
use `"isSensitive": true` on the property — it renders a password widget
automatically, while `"ui:widget": "password"` alone only hides the value and
the CLI warns about it on push; see `fcode-json-schema`.)

On submit the file is **uploaded to Storage before the process starts**, and the
parameter arrives as an `fcode.storage://…` reference (an **array** if multiple
files allowed). Strip the prefix to download:

```js
const { context: { parameters } } = fcode;
const stream = await fcode.storage.download(
  parameters.inputFile.replace("fcode.storage://", "")
);
```

Uploaded files count toward storage limits (1,000 files, 50 MB each —
`fcode-core-concepts` › Plans & limits) — delete them at the end of the process
if only needed transiently.

**What the reference proves.** The file lands in the installation's own
Storage, so a reference never reaches another company's files. Opened from
Factorial, the file is uploaded through an upload grant (`fcode-ui-triggers`)
to `upload-grants/<upload id>/<file name>`, and Factorial issues the grant only
to a person who passed the action's `requiredPolicies`. Served from its link,
the form uploads it to `<process slug>/<upload id>/<file name>`, the slug of a
process of the same form flow: match those slugs written out, never a pattern
of slug characters, which would also accept `..`. The platform records no person or submission for an
upload and does not compare the submitted reference with one: the parameter
is a string a caller can write by hand. So read, copy or delete only a
reference with one of those shapes, and treat the file's content as untrusted
input. Check the whole shape, not only how it starts: `..` reaches other
files, also percent-encoded (`%2e%2e`), because the download URL resolves it.
Match what the platform writes instead of excluding dots: the upload id is a
UUID, and the file name keeps only `A-Z a-z 0-9 . _ -` and never starts with a
dot. A process cannot verify more than that.

```javascript
const UPLOAD = String.raw`\/[0-9a-f-]{36}\/[A-Za-z0-9_-][A-Za-z0-9._-]*$`;
// Opened from Factorial: an upload grant
const GRANT_REF = new RegExp(String.raw`^fcode\.storage:\/\/upload-grants` + UPLOAD);
// Served from its link: only this flow's process slugs, written out
const PUBLIC_REF = new RegExp(String.raw`^fcode\.storage:\/\/(apply|apply-documents)` + UPLOAD);
const ref = fcode.context.factorial ? GRANT_REF : PUBLIC_REF;
if (!ref.test(inputFile)) throw new Error("Unexpected file reference");
```
