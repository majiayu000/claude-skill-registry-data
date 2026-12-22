---
name: fcode-i18n
description: Workspace locales and translations for Factorial Code — i18n/<locale>.yaml files, the fcode.i18n helper in code and in form schemas, execution-locale selection, per-call locale overrides, primary-locale fallback, locale versioning, translating the copy a release changes, and the i18n:* and app:i18n:* CLI commands. Use when adding a locale, internationalizing process code or form text, translating an App before a release, rendering several languages in one execution, or testing and syncing translations.
license: MIT
metadata:
  category: factorial-code
---

# Factorial Code — i18n

A workspace keeps one **locale** per language it speaks: a YAML file of
translation keys under `i18n/`, synced by the CLI like any other resource.
`fcode.i18n("key")` resolves a key against the locale the current execution is
using — in process code, in module code, and (substituted server-side) in form
schemas. Platform model in `fcode-core-concepts`; CLI flow in `fcode-cli`; forms
in `fcode-forms`.

## Gotchas

- **Never alias `fcode.i18n`** — translations are only shipped to an execution
  when `fcode.i18n(` is statically detected in the source, so
  `const t = fcode.i18n; t("k")` throws **"i18n is disabled"** at runtime.
  Always call it literally, with the key as a hardcoded string (same class of
  rule as `fcode.import` module names).
- **The helper never fails.** A key with no translation anywhere resolves to
  **the key itself** — a raw `greetings.hello` in output means a missing
  translation, never a broken run. A placeholder you pass no argument for is
  left exactly as written; a non-object `args` (including arrays) is ignored.
- **Locale identifiers are case-sensitive** (`pt-BR` ≠ `pt-br`) and this is
  permanent platform-wide. Valid: up to 20 letters, numbers, `-` or `_`,
  starting with a letter or number (`^[A-Za-z0-9][A-Za-z0-9_-]{0,19}$`) — no
  dots. On a case-folding filesystem (macOS/Windows defaults) the CLI refuses
  to pull two locales differing only in case, since their files would collapse
  into one.
- **Never edit `i18n/<locale>.inherited.yaml`** — read-only, gitignored,
  regenerated on pull. To override an inherited key, write it into your own
  `i18n/<locale>.yaml`: overrides layer **key by key**, never file by file, so
  keys you don't mention keep resolving to the parent's text.
- **`locale` is a reserved name** on form and webhook endpoints, like
  `version_tag` and `async`: it selects the language and is stripped before
  the parameters are built. A form field or webhook body field named `locale`
  never reaches the process — use another name for business data.
- **Form-token arguments must be a flat object of scalars** —
  `{ "max": "500" }` works, `{ "max": { "chars": "500" } }` does not; a token
  with nested braces is left untouched in the served schema.
- **A per-call `{ locale }` naming a locale that doesn't exist fails
  silently** — the lookup behaves as if no locale was named, it never blanks
  output. Its value may be any runtime expression.
- **Don't pass a `version` option** — calls follow the workspace version the
  execution runs at (see "Versioning locales"). The option exists only so old
  snapshots keep running.
- **A YAML key written without a value counts as untranslated** — it falls
  through to the fallback locale rather than resolving to an empty string.
- **Translations ship with the release that changes the copy.** Every
  release candidate is checked against the workspace's primary locale and the
  release last deployed. When `settings.json` requires locales
  (`requiredLocales`), a candidate that leaves changed copy untranslated in one
  of them cannot be promoted without an operator. Translate before you request
  (see "Translating for a release").
- **Don't guess which languages an App needs.** Ask the user before you set
  `requiredLocales` or create locale files (see "Choosing the App's
  languages").

## Locale files

One YAML mapping of keys to text per locale, at `i18n/<locale>.yaml`. Nesting
is a convenience for whoever writes the file, not a data model: nested keys are
addressed with dots, so these two files are the same locale —

```yaml
# i18n/en.yaml
greetings:
  hello: "Hi %{name}"
  farewell: "See you"
```

```yaml
# identical to the file above
"greetings.hello": "Hi %{name}"
"greetings.farewell": "See you"
```

— which is what lets a child workspace override a single key without repeating
the parent's structure. `%{name}` placeholders are filled from the arguments
passed to the helper. A locale file is capped at 256 KB (the whole merged set
travels with each execution).

What the workspace **inherits** sits alongside what it owns, in
`i18n/<locale>.inherited.yaml` — read-only, gitignored (the CLI adds the
entry). When several parent workspaces define the same locale, the inherited
file holds their merge in the platform's resolution order, rewritten as a flat
mapping of dotted keys under a generated header; with a single parent the file
is kept verbatim, comments included. A local run layers your own file over it
exactly as the cloud does.

## The `fcode.i18n` helper

`fcode.i18n(key, args, options)` — same name and semantics in JavaScript and
Python, available in processes **and** modules (a process reaching it only
through a module still gets its translations):

```javascript
const greeting = fcode.i18n("greetings.hello", { name: "Ada" }); // "Hi Ada" in `en`
fcode.i18n("greetings.farewell");                    // no placeholders → no args
fcode.i18n("greetings.hello", { name: "Ada" }, { locale: "es" }); // another locale, this lookup only
const recipient = { name: "Ada", locale: "pt-BR" };               // ...and the value may be dynamic,
fcode.i18n("greetings.hello", { name: recipient.name }, { locale: recipient.locale }); // per recipient
const locale = fcode.i18n.locale;                    // the execution's locale
```

```python
greeting = fcode.i18n("greetings.hello", {"name": "Ada"})
fcode.i18n("greetings.farewell")
fcode.i18n("greetings.hello", {"name": "Ada"}, {"locale": "es"})
recipient = {"name": "Ada", "locale": "pt-BR"}
fcode.i18n("greetings.hello", {"name": recipient["name"]}, {"locale": recipient["locale"]})
locale = fcode.i18n.locale
```

- `version` — exists only for compatibility with old snapshots; never write
  it. Calls follow the execution's workspace version (versioning below).
- `locale` — reads **that lookup** in another locale, and the value may be
  dynamic (an employee's language), so one execution can speak several
  languages. A key the named locale hasn't translated falls back to the
  execution's locale, then the primary; a locale that doesn't exist behaves as
  if none was named — never worse than without the option. `fcode.i18n.locale`
  keeps reporting the execution's locale. Form-schema tokens do **not** take
  this option — a render is already in the language the request chose.
- `fcode.i18n.locale` — readable even when no `fcode.i18n(` call is detected
  (aliasing only breaks the lookup). With a call detected, it is the
  execution's locale, or the primary when none was named. Without one, it is
  the locale the execution named, and **empty** (`undefined` / `None`) when none
  was: guard it before putting it in a URL, or a JavaScript string join sends
  the literal `undefined`.
- Interpolation is a **single pass over own properties**: a substituted value
  containing `%{...}` is never rescanned (one argument can't reach another),
  and `%{constructor}` resolves nothing. Missing keys and arguments never
  throw (see Gotchas).

## Translating form schemas

Form schemas are rendered by the browser, so there is no runtime to resolve
keys in. Write the same call **as a string** in `parametersSchema.json` — in
titles, descriptions, `ui:placeholder`, `embedFormOptions.loadingOverlayContent`,
any visible text — and the platform substitutes it **before serving the
schema**. The browser receives a schema already written in one language;
translations never reach the client. Substitution runs after `preRenderProcess`,
so text a pre-render injects is translated too.

```json
{
  "type": "object",
  "properties": {
    "reason": {
      "type": "string",
      "title": "fcode.i18n(\"form.reason.label\")",
      "description": "fcode.i18n(\"form.reason.help\", { max: \"500\" })"
    }
  }
}
```

Arguments follow relaxed JavaScript syntax (single quotes, unquoted field
names, trailing commas all accepted) but must stay a **flat object of
scalars** — a nested value leaves the whole token unsubstituted (see Gotchas).

The reader's locale comes from Factorial, which requests the schema in the
user's language (the `Fcode-Locale` header or `?locale=`). The submit carries
the same locale, so the execution runs in the language the form was rendered
in. Forms themselves are in `fcode-forms`.

The form library's own texts follow `locale` too, in the same language as its
validation messages: the buttons to add, remove and reorder a list's items, the
empty-list message, the file dropzone and its read-error alert, a table's own
texts (yes / no cells, the empty select, add and remove row, select all) and
the like are in Spanish for `es` and English for `en`, and in English for any
other language. A region or a different case reads the same (`es-ES`, `ES`),
for the validation messages too. The default **Submit**, **Next** and **Back**
labels, the `ui:steps` leave confirmation (`leaveTitle`, `leaveMessage`,
`leaveConfirmLabel`, `leaveCancelLabel`) and a pairing table's `labels` stay
in English: set them in the schema's language, with tokens like any other
schema text (`ui:submitButtonOptions.submitText`, `nextLabel`, `backLabel`,
the `leave*` keys of `ui:steps.config`).

## How the execution locale is chosen

| Trigger | How to choose |
|---|---|
| Form | `?locale=` query parameter or `Fcode-Locale` header (parameter wins) |
| Webhook | `?locale=` query parameter or `Fcode-Locale` header (parameter wins) |
| Run now | Locale selector in the run dialog |
| Schedule | Locale selector when creating or editing the schedule |
| Rerun | Reuses the original execution's stored locale |
| OAuth completion | The locale of the execution that called `fcode.oauth.start()` (override with its `locale` option); none → primary |
| Per call | `locale` in the helper's options — that lookup only, value may be dynamic |

A malformed locale on the public endpoints is a `400`; an unknown-but-valid
one merely falls back. The chosen locale is stored on the execution, which is
why a rerun reproduces the original run's language even if the workspace's
default has moved since.

When nothing names a locale, the workspace's **primary locale** is used —
`primaryLocale` in `settings.json` (set it under Settings → Details, or edit the
file and `fcode settings:push`; field reference in `fcode-cli`) — and when none is
chosen, the first locale alphabetically. The primary locale is **also the
key-level fallback**: a key the chosen locale hasn't translated resolves from
the primary, and only a key missing from both resolves to its own name. So a
partially translated locale still resolves every key — but keep the primary
complete.

## CLI: syncing and testing locales

Locales are a CLI resource like any other:

```sh
fcode i18n:pull            # fetch every locale, inherited ones included
fcode i18n:status          # what changed locally vs the cloud
fcode i18n:add pt-BR       # track a new local file
fcode i18n:push            # create or update in the cloud
fcode i18n:remove pt-BR    # stop tracking it locally
fcode i18n:reset           # discard local changes
```

- Aggregate `fcode pull` / `push` / `status` include locales, so the usual
  whole-workspace commands already cover them.
- **There is no extract command** — moving hardcoded strings into locale files
  is the agent's job (next section); the CLI only syncs the files.
- **Pushing an identifier a parent workspace owns creates an override here**,
  layered key by key — it never edits the parent's file.
- `primaryLocale` and `requiredLocales` live in `settings.json` and sync with
  `fcode settings:push`.

Local runs resolve `fcode.i18n` against the same `i18n/` files, layered
exactly as the cloud does, so `fcode run my-process` behaves like production.
Pass `--locale` to run in a specific one:

```sh
fcode run my-process --locale pt-BR
```

`--locale` is not format-validated locally: a typo silently matches no file
and every key resolves to itself. If a local run shows raw keys, check the
flag's spelling (and case) first.

## Internationalizing existing code

There is no automated extraction — internationalizing a workspace is a code
transformation you perform, with the CLI as the sync vehicle:

1. **Agree scope with the user**: which locales, and which is primary (see
   "Choosing the App's languages"). Write `primaryLocale` and
   `requiredLocales` in `settings.json`; they reach the cloud with
   `fcode settings:push` (or aggregate `fcode push`).
2. **Inventory the user-facing strings.** Translate: form-schema titles,
   descriptions, placeholders and `loadingOverlayContent`; result `message`
   strings a form displays (these are markdown — keep any formatting like
   `**bold**`, links or table syntax intact in every locale); email subjects
   and bodies; webhook response bodies end users see. Do **not** translate:
   log messages, developer-facing errors, mail to the App's own team about
   the installation's failures (`fcode-core-concepts` §Sending email),
   datastore keys, variable names, slugs and identifiers.
3. **Name the keys** in dotted namespaces: `<process-slug>.<area>.<name>`
   (`order-sync.form.title`, `order-sync.email.subject`), with strings shared
   across processes under `common.*`. Extract dynamic parts as
   `%{placeholders}` — never concatenate translated fragments.
4. **Replace each string**: in code with a literal
   `fcode.i18n("key", { args })` call (never aliased, key hardcoded); in
   schemas with the token string (flat scalar args only).
5. **Populate `i18n/<locale>.yaml` for every locale** (`fcode i18n:add` for
   new ones). The primary locale must cover every key — it is the fallback all
   the others lean on.
6. **Test per locale**: `fcode run <slug> --locale <loc>`. A raw dotted key in
   the output is a missing translation; a literal `%{name}` is a missing
   argument.
7. **Push**: `fcode i18n:push` (or aggregate `fcode push`), plus
   `fcode settings:push` if `primaryLocale` or `requiredLocales` changed.

## Choosing the App's languages

Which languages an App speaks is the user's call, not yours: it depends on
the customers they sell to. **Ask before you write any locale file or set
`requiredLocales`**, when you create an App, internationalize one, or find an
App with copy and no `requiredLocales` in `settings.json` or
`settings.inherited.json`. Ask two things:

- **Which languages must every release be translated into?** Offer the
  locales the Factorial product ships as one answer, so the App matches the
  product it runs in: `ca`, `de`, `el`, `en`, `en-GB`, `en-US`, `es`, `es-MX`,
  `eu`, `fr`, `fr-NG`, `it`, `nl`, `pl`, `pt`, `pt-BR`, `ro`, `ru`, `sk`, `sr`,
  `sv`, `tr` (`ca`, `el`, `eu` and `sr` are not public yet). Or a shorter list
  of their own, such as the countries they sell in.
- **Which language is the copy written in?** That is `primaryLocale`, usually
  `en`.

Then write them in `settings.json`, create a file per locale (`fcode i18n:add
<locale>`), and push:

```json
{
  "primaryLocale": "en",
  "requiredLocales": ["ca", "de", "es", "fr", "it", "pt"]
}
```

- **Absent** inherits the value of a parent workspace (none by default).
- **A list** is the workspace's own. The primary locale may be listed or not;
  it is never checked against itself. At most 100 locale ids.
- **`null` or `[]`** requires none, even when a parent requires some: the
  release check then only informs.

A language added later is required from the next release on: that release
must translate every key into it, not only the changed ones (see
"Translating for a release"). Plan the translation before you add it, or
the release blocks.

Each required locale needs a file of the workspace's own: a parent's file
does not count, since the release translates the App's copy. The platform's
Locales page warns about a required locale with no such file; locally,
compare `requiredLocales` with the files in `i18n/` (or run `fcode
app:i18n:changes`, which reports the missing file).

## Translating for a release

Copy is translated in the release that adds or changes it, as Factorial's
monolith translates in the pull request that adds the English. The release
candidate plays the pull request: its base is the release last deployed.

**What the workspace declares**, in the `settings.json` of the App's `dev-`
workspace (Settings › Details in the platform edits the same values):

- **`primaryLocale`**: the locale the copy is written in, and the source the
  check compares every other locale with. When the App has no file for it,
  the source is its alphabetically first locale file, as at run time.
- **`requiredLocales`**: the locales every release must translate. Absent, it
  inherits a parent's list (none by default); `null` or `[]`, the check only
  informs (see "Choosing the App's languages").

The dashboard reads both from the `dev-` workspace when it tags a candidate,
own or inherited, so push `settings.json` before you request the release. The
check is stored with the candidate, and its Translations card shows that
stored check. Promotion checks again when the settings or the release last
deployed changed since, but the locale files are the candidate's own: after
fixing them, push and request a new candidate.

**What is checked**, for each locale against the source, only on the keys the
release changes since the release last deployed (gaps already in production
are counted but never block):

| Issue | Meaning |
|---|---|
| `missing` | The source has the key; the locale does not (or the key has no value). |
| `extra` | The locale has a key the source does not. |
| `empty` | The source copy is not empty; the translation is. |
| `placeholders` | The translation lost a `%{name}` of the source, or uses an unknown one. |
| `html` | The translation has other HTML tags (`<b>`, `<br>`, `<a href>`...) than the source. A bracketed word that is no HTML element, such as `<installer>`, is text to translate. |
| `encoding` | A line or paragraph separator (U+2028, U+2029), which breaks JavaScript strings. |
| `stale` | The source copy changed in this release; the translation did not. |

A required locale with no file, or a file that does not parse, also blocks.

**Procedure**, from inside a clone of the App's workspace (`fcode clone
dev-<app>`, or the `app/` checkout of a team folder; the team App folder
itself works too):

1. Write the source copy in `i18n/<primaryLocale>.yaml`, as usual. If
   `settings.json` sets no `requiredLocales` and inherits none, ask the user
   which languages to require first (see "Choosing the App's languages").
2. List what to translate:

   ```sh
   fcode app:i18n:changes          # summary, then per locale: key, issue, source text
   fcode app:i18n:changes --json   # { report, todo }: todo[].todo[] has key, kind, source, translation
   ```

   It sends the local `i18n/` files (not the inherited ones) and the local
   `primaryLocale` and `requiredLocales` (own or inherited) to the dashboard,
   which compares them with the release last deployed. Nothing is pushed.
   `--strict` exits `1` when the report would block promotion.
3. Translate each listed key into each listed locale. Keep every
   `%{placeholder}` and every HTML tag of the source, and markdown formatting
   in result messages. Translate a `stale` key again from its new source
   text. Write the translations as one JSON object of locales to dotted keys:

   ```sh
   fcode app:i18n:apply translations.json
   echo '{"es": {"order-sync.form.title": "Sincronizar pedidos"}}' | fcode app:i18n:apply -
   ```

   It keeps each file's comments, order and nesting, and creates missing
   files: track those with `fcode i18n:add <locale>`. Editing the YAML by
   hand works too.
4. Run `fcode app:i18n:changes` again until it reports nothing for the
   required locales, then `fcode push` the workspace (locales and
   `settings.json`).
5. Request the release (`fcode-release`). The request shows the same check;
   the review page shows the candidate's **Translations** card.

**Promotion.** A blocking report disables Promote for everyone but operators,
who must confirm they promote with missing translations. Customers using a
locale with a gap see the primary locale's copy, or the raw key (see
"How the execution locale is chosen").

## Versioning locales

Locales are versioned like processes and modules (model in
`fcode-core-concepts`): publishing snapshots the YAML under an immutable tag,
and aliases are movable pointers — but **per locale**: `production` on `en`
and `production` on `es` are two different aliases.

**Translations follow the workspace version.** Creating one
(`fcode settings:versions:create`, see `fcode-cli`) publishes a version of every
owned locale and leaves `fcode.i18n` calls and form schema tokens as written.
An execution at a workspace version (a tag, or an alias such as `stable`) reads
the workspace's own locales as they were published at that version, layered key
by key along the inheritance chain:

- each own locale the version contains answers with its snapshot at that version;
- an own locale the version does not contain contributes nothing, so the
  parents' text shows through;
- each parent workspace answers at its parent-link version pin, or with its
  current files when the link is not pinned (see `fcode-core-concepts`).

A form or action schema served at a version resolves its tokens the same way.
When the workspace has no version under that tag, and in executions without a
version, the own locales answer with their current files. A release keeps the
text it shipped with: fixing a released typo means publishing again — snapshots
are immutable. Deleting a locale (`DELETE /{team}/rest/locales/{locale}`,
`delete_locale`) deletes the versions published for that locale alone with it;
the versions a workspace version contains survive, and the locale keeps
answering executions at those versions.

Write `fcode.i18n` calls **without** a version. The `{ version: ... }` option
exists only so old snapshots keep running; never write it.

## REST API, SDKs & MCP tools

Locales are addressed by identifier, and `PUT` upserts, so a sync never needs
to know whether the workspace already had the locale:

```
GET    /{team}/rest/locales
GET    /{team}/rest/locales/{locale}
PUT    /{team}/rest/locales/{locale}     body: { "content": "<yaml>" }
DELETE /{team}/rest/locales/{locale}
```

Both SDKs expose the same surface as `FcodeI18n`:

```javascript
import { FcodeI18n } from "@factorialco/fcode-sdk";
const i18n = new FcodeI18n();
await i18n.list();                                        // inherited included
await i18n.set("pt-BR", 'greetings:\n  hello: "Olá %{name}"\n');
await i18n.delete("pt-BR");
```

```python
from fcode_sdk import FcodeI18n
i18n = FcodeI18n()
i18n.list()
i18n.set("pt-BR", 'greetings:\n  hello: "Olá %{name}"\n')
i18n.delete("pt-BR")
```

`set()` on an identifier a parent workspace owns creates an override here —
the same key-by-key layering the CLI push does.

The MCP server exposes `get_locales`, `get_locale`, `save_locale` and
`delete_locale`. **`save_locale` replaces the locale's content entirely** — to
add keys, `get_locale` first and write back the merged YAML.
