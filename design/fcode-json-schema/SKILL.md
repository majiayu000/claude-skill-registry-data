---
name: fcode-json-schema
description: Author Factorial Code process input-parameter schemas (parametersSchema.json) — every supported input type and validation option, with a complete annotated sample. Use when creating or editing a parametersSchema.json, or defining a Factorial Code (fcode) process's input parameters or form fields.
license: MIT
metadata:
  category: factorial-code
---

# Factorial Code — input parameter schemas

A process's input parameters are defined by a JSON Schema in
`parametersSchema.json`. The same schema is what `fcode-forms` renders as a web
form, so designing the schema *is* designing the form. Values arrive in code as
`fcode.context.parameters` (see `fcode-javascript` / `fcode-python`).

Schemas render with [react-jsonschema-form](https://rjsf-team.github.io/react-jsonschema-form/),
so its `ui:` options apply.

## How to author one

1. Top level is `"type": "object"` with a `properties` map (one entry per field)
   and an optional `required` array.
2. Pick a `type` per field (`string`, `integer`, `number`, `boolean`, `array`,
   `object`) and add validation (`minimum`/`maximum`, `format`, `enum`/`oneOf`,
   `uniqueItems`, nested `properties`).
3. Control rendering with a per-field `ui` object (e.g.
   `"ui": { "ui:widget": "textarea" }`).
4. **Open `assets/parametersSchema.sample.json`** for a complete, copy-pasteable
   schema exercising every supported type — adapt fields from it rather than
   guessing the shape.

## Field types & widgets (in the sample)

- **Text** — `"type": "string"`; `format: "email"`; `ui:widget` of `textarea`,
  `color`, `hidden`, or `file`.
- **Secret** — `"isSensitive": true` masks the input and marks it as a secret
  for the platform (e.g. passwords/tokens); the platform never serves its
  `default`/`examples`/`const` (see `fcode-forms`). `"ui:widget": "password"`
  alone only hides the value on screen — without `isSensitive` the field is not
  protected, and the CLI warns on push about a password widget or a
  secret-looking name (token, password, API key, client secret…) without it.
- **Numbers** — `integer` / `number` with `minimum` / `maximum`.
- **Boolean** — `"type": "boolean"`, a checkbox. An on/off setting ("Import
  sick leaves every day") is a switch: `"ui": { "ui:options": { "display":
  "switch" } }`; keep the checkbox for agreeing or confirming. Only the drawing
  changes (the value is still `true` / `false`). The `title` is the label
  beside the box or switch and the `description` shows under it: put there
  what the user agrees to (a consent's wording) or what turning the switch on
  does. See `oneSwitchField` in the sample.
- **Action button** — a `boolean` with `"ui": { "ui:field": "button" }` is a
  button that sets it to `true` and submits the form, for a second action
  beside the submit ("Check connection", "Disconnect"). Contract, button looks
  and `enabledWhen` in `fcode-forms` `references/buttons.md`; see
  `oneActionButton` in the sample.
- **Choices** — `enum` (select), `oneOf` of `{ const, title }` (labeled radio
  with `ui:widget: "radio"`), or an array with `ui:widget: "checkboxes"` +
  `uniqueItems`. A select or radio with no `default` opens with nothing
  chosen; with the field in `required`, the user has to pick one. Give a
  `default` when one choice is the right answer for most companies, and never
  rely on the form opening on the first choice. When each choice of a
  `checkboxes` list needs a sentence,
  add `"ui:options": { "display": "cards" }` and give the items as a `oneOf` of
  `{ const, title, description }`: each choice is a selectable card with its
  description. The value is the same array, in the choices' order. See
  `oneCardsField` in the sample.
- **Structured** — nested `object` with its own `properties`/`required`; arrays
  of strings or of objects (`type: "array"` + `items`); raw JSON via
  `"ui": { "ui:field": "json" }`. A `ui` inside `items` applies to every entry
  of the list (`ui:widget`, `ui:options`, `ui:enumNames`, `"ui:widget":
  "hidden"`…), and in a list of objects each item property's `ui` applies to
  that field in every entry, at any depth. A tuple (`items` as a list of
  schemas) takes each position's `ui` from its own schema. The form-level `ui`
  map applies by property name at every depth, list items included: a root
  `"email"` entry reaches every `email` field, so give a list field its own
  `ui` when only it should change.
- **Grid of values** — an `object` of fixed rows (each an `object`) or an
  `array` of objects with `"ui": { "ui:field": "table" }` renders as one
  editable table whose columns, rows and cells come from the schema. Contract
  in `fcode-forms` `references/tables.md`; see `oneTableField` in the sample.
- **Conditional fields** — use top-level `dependencies` to show/hide fields based
  on another field's value (see `anotherBooleanField` in the sample).
- **Content around a field** — a per-field `markdown` object with `before` /
  `after` strings renders block markdown (full GFM, incl. tables) above/below
  the field. Detail and a worked example in `fcode-forms`
  (`references/advanced.md`).
- **Long forms** — split roughly ten or more fields into steps with a root-level
  `ui:steps` node (a wizard by default, tabs with `"navigation": "free"` for a
  settings form); see `fcode-forms` §Multi-step forms. The same node can
  declare `process` steps that span several processes' forms (a multi-process
  flow, owned by `fcode-forms`).
- **Connect an external account** — a `string` or `boolean` with
  `"ui": { "ui:widget": "oauth", "ui:options": { "authorizationUrl": … } }`
  renders a button that completes an OAuth flow in a popup (`"ui:field":
  "oauth"` for an `object`; see `oneOauthConnectField` in the sample). Contract
  and callback in `fcode-forms` `references/oauth.md`.
- **Pair records with another system** — an `object` with
  `"ui": { "ui:field": "pairing" }` whose properties are one row each (a
  `string`; the other system's records as choices, once for the section in
  `x-fcode-choices` or per row as `oneOf` / `enum`, or, in a section that sets
  `ui:options.freeText: true`, no choices at all for a row the admin types, when
  those records can't be listed; without the flag such a row is dropped) renders as one reviewable
  table instead of a dropdown per record. Per row,
  `"x-fcode-suggestion": { "value", "reason" }` proposes a match and
  `"x-fcode-in-use": true` narrows the default list; `default` is the stored
  pair; `"x-fcode-status": "key"` or `{ "key", "value" }` shows the row's
  status in the app's own words, from the section's `ui:options.statuses`
  (`{ key: { as, label } }`). Use it for any mapping of more than a handful of Factorial records
  (accounts, tax codes, cost centers, wage types, absence codes, positions).
  Contract and semantics in `fcode-forms` `references/pairing-tables.md`; see `accountPairing`
  in the sample.
- **Let One fill the form** — a `"type": "object"` property with
  `"ui": { "ui:field": "launch-one", "ui:options": { "label", "prompt", … } }`
  renders a "Set up with One" button inside Factorial and submits nothing; see
  `fcode-forms` `references/set-up-with-one.md`.
- **Factorial records** — a field that picks Factorial records is never a
  text box for an ID. Four kinds have a native picker inside Factorial (search,
  paginated): mark the field with `x-fcode-entity` and draw it with the
  `ui:widget` of the same name.

  | `x-fcode-entity` and `ui:widget` | Picks | Value |
  |---|---|---|
  | `employee` | people (search, filters, avatars) | employee IDs, not access IDs |
  | `team` | teams | team IDs |
  | `workplace` | workplaces | workplace IDs (the public API's `locations`) |
  | `legalEntity` | legal entities | legal entity IDs |

  An `array` of `string` picks several and a `string` picks one; a required
  list also needs `"minItems": 1`, since `required` alone accepts an empty
  list. The values are the public API's IDs, as strings, the same IDs
  Factorial One passes. Only the
  employee picker takes `ui:options`: `onlyActive` (default `true`; `false`
  lists inactive employees too) and `filters`, the filter names to offer
  (e.g. `["team", "legalEntity"]`). See `employees` and `legalEntity` in the
  sample.

  ```json
  "teams": {
    "type": "array",
    "title": "Teams",
    "items": { "type": "string" },
    "x-fcode-entity": "team",
    "ui": { "ui:widget": "team" }
  }
  ```
- **Any other Factorial record, or part of a supported kind** — a time-off
  allowance or leave type, a project, a cost center, a job role, or only some
  of the records a picker lists (only the Portuguese legal entities): a select
  whose choices a `preRenderProcess` loads from the public API, a `oneOf` of
  `{ "const": "<id>", "title": "<name>" }`. Recipe in `fcode-forms`
  `references/advanced.md` §A select of Factorial records.

## Gotchas

- **A file field** (`"ui:widget": "file"`) is auto-uploaded to Storage before
  the process runs; the parameter arrives as an `fcode.storage://…` reference,
  not the file contents. Strip the prefix before `fcode.storage.download(...)`.
- **Never ask for a Factorial ID as text.** Nobody knows the numeric ID of
  their legal entity or allowance, so a "Legal entity ID" box gets typos, names
  and IDs from another company. Use a native picker or a pre-rendered select
  (fields above), whatever the record.
- **Factorial's pickers only exist inside Factorial.** On a public form
  (`factorial.form.public`) an entity field falls back to a plain select
  when it lists its choices with `enum` / `oneOf`, and to a short notice
  otherwise (`ui:options.unavailableMessage` replaces the text). Keep a form
  with an entity field private (`fcode-factorial-actions`).
- **Keep both keys on an entity field.** `x-fcode-entity` says what the field
  means and is what Factorial One reads; `ui:widget` only draws it, and One never
  sees `ui` keys. Without `x-fcode-entity`, One does not know to pass IDs.
- **A picker lists what the person filling in the form may see**, not what the
  App may see. Check every ID the process receives before acting on it.
- **A picker has no "select all" and no filter of your own.** The user picks
  each record, and the process never receives "everything matching a filter".
  When only some records are valid (one country's legal entities, one policy's
  allowances), use a pre-rendered select of exactly those.
- **A pairing row's suggestion is not its `default`.** Put a proposal in
  `x-fcode-suggestion`, never in `default`: a `default` is a stored pair, shown
  as confirmed and submitted as it is, while a suggestion is only submitted
  once the user accepts it. A `"default": ""` is an explicit "not mapped"
  when the choices include a `""` option (without one the SDK drops it), and
  never a blank. Keep both on the row (`x-fcode-*` is what Factorial One
  reads; `ui` only draws the table).
- **A switch or cards is `ui:options.display`, never a `ui:widget`.** An
  unknown `ui:widget` (`"switch"`) stops the whole form from rendering, while an
  unknown option is ignored: a host on an older forms SDK keeps the checkbox(es).
    `"switch"` applies only to a boolean checkbox (nullable
  `["boolean", "null"]` too) and `"cards"` only to a `checkboxes` list; anywhere else `display` logs a console warning and is
  ignored.
- **`isSensitive: true`** only affects display/masking — still read the value
  from a secret variable, never hardcode it.
- **An oauth field's `authorizationUrl` must be injected with
  `{ "$ref": "#/variables/x" }`** from a `preRenderProcess` variable — never
  `{{x}}`, which Mustache HTML-escapes into a URL the widget refuses (the
  button renders disabled with a console warning).
- The schema is the single source of the form's fields — to change fields, edit
  the schema.
- **The schema is data, not code** — no executable JavaScript, and all form
  text is markdown (raw HTML is never rendered). React to input with
  conditional fields, action buttons or steps — see `fcode-forms`.
- **Size a choice field for the biggest customer.** Every option of an
  `enum`, a `oneOf` of `{ const, title }` or the `fcode-forms` module's
  `selectField` / `multiSelectField` ships inside the schema, so a list fed
  from a directory that grows with the company (all projects or cost centers)
  turns into thousands of options for a large account. Nobody can pick from
  that. Small organisational lists (allowances, leave types, roles) stay in the
  tens even for large accounts and are fine to list whole. People, teams,
  workplaces and legal entities have native pickers that page and search, so
  never list them in a select unless you need part of them. For a large
  directory, narrow the pre-rendered list with the API's filters to the records
  that can plausibly be chosen (keep it to a couple of hundred at most), or ask
  for something bounded the process resolves (a team, legal entity or
  workplace). Parameters are untrusted (`fcode-forms` §What a form may trust),
  so the process checks that each ID it receives is one the form offered and
  the caller may choose, and rejects anything else with a clear message.
- **Visible text can be translated**: schema strings (titles, descriptions,
  `ui:placeholder`) accept `fcode.i18n("key")` tokens, substituted server-side
  before the form is served — see `fcode-i18n`.
