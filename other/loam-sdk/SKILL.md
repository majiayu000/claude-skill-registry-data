---
name: loam-sdk
description: >
  Loam's worker app contract: loam-app.toml version 5, commands, grants,
  handlers, views and what app-check refuses. Use when writing a Loam builder
  draft or worker app; for the loop, use loam-builder.
---

# Loam SDK: worker apps

A worker app is what Loam's builder makes: a manifest, ES modules in JavaScript
with JSDoc types (no TypeScript), and an optional view, run in dedicated workers
with no network, no DOM and no `eval`. `app-check` builds and checks it; a
failing check names each problem with a code and a suggestion.

## The draft's files

| Path | Holds |
| --- | --- |
| `loam-app.toml` | The manifest |
| `src/handlers.js` | The handlers' entry, always present |
| `src/view.js` | The view's entry, only when the manifest lists a view |
| `src/*.js` | Other modules, imported relatively |
| `README.md` | What the app does |

Text only, UTF-8. Never write under `dist/`: `app-check` builds
`dist/handlers.js` and `dist/view.js` from the entries. Limits: 200 files,
224 KiB a file, 2 MiB a draft, and each write's encoded input within 256 KiB
(`APP_INPUT_TOO_LARGE` names a smaller split).

## The manifest

```toml
manifest_version = 5
protocol = 1
afd_contract = "1.0"

[plugin]
id = "pantry"
title = "Pantry"
version = "0.1.0"
description = "What is in the pantry: add an item, and read them back."
kind = "view"
domains = ["pantry"]

[view]
runtime = "worker"
handlers = "dist/handlers.js"

[[grants]]
name = "store"
reason = "Keeps the pantry's items."

[[commands]]
name = "pantry-item-add"
title = "Add an item"
description = "Add an item to the pantry by name."
effects = ["store-write"]
input_schema = { type = "object", properties = { name = { type = "string", minLength = 1, maxLength = 200 } }, required = ["name"], additionalProperties = false }
```

- `plugin.id` and the one domain are the artifact's instance id, which
  `app-create` chose; keep them. `kind = "view"` and `runtime = "worker"` are
  required (`APP_RUNTIME_REFUSED` otherwise), with or without a view.
- **A view** adds one resource, and its file is `src/view.js`:

  ```toml
  [[ui.resources]]
  uri = "ui://pantry/main"
  path = "dist/view.js"
  ```

  With no resource the app is headless: its commands run from the console and
  the copilot.
- **Only these keys** (`APP_MANIFEST_KEY_REFUSED` for any other, a table's
  line named): the root's `manifest_version`, `protocol`, `afd_contract`,
  `plugin`, `view`, `grants`, `commands` and `ui`; `plugin`'s `id`, `title`,
  `version`, `description`, `kind` and `domains`; `view`'s `runtime` and
  `handlers`; a resource's `uri`, `path` and `title`; a grant's `name`,
  `reason` and `required`; a command's `name`, `title`, `description`,
  `effects`, `input_schema`, `destructive`, `undoable` and `expose`; and
  `expose`'s `palette`, `agent`, `mcp`, `cli` and `apps`. So no `[[agents]]`,
  `skills`, `contexts`, `examples`, `tool_meta`, `confirm_prompt` or `errors`:
  the shell writes a destructive command's confirmation itself.
- **Names reach a model; prose does not.** Command names, property names and
  `enum` or `const` strings must match `^[A-Za-z0-9_.-]{1,64}$`, with at most 32
  `enum` values a property and schemas at most 32 levels deep. Titles and
  descriptions are shown to people.

## Commands

- A command's `name` is `<domain>-<name>`, kebab case: `pantry-item-add`.
  Without its domain it may not be a shell command's name (`item-list` is
  fine, `document-list` is not): `APP_COMMAND_CONFLICT`.
- `effects` is `["inspect"]` alone for a read, or the writes it makes, such as
  `["store-write"]`; mutation follows from it.
- `input_schema` is inline or a draft path. Set `additionalProperties = false`,
  bound free strings with `minLength`/`maxLength` (omit those on `enum`), mark
  `required`, and start command descriptions with standard verbs (`Create`,
  `List`, `Update`, `Delete`, `Retrieve`). Refused inputs never reach handlers.
- Mark `destructive = true` on a command that deletes, and say whether it is
  `undoable`.

## Grants

Each grant names a `reason` the person reads before the app runs. An artifact
may hold `store`, `clock`, `random`, `projects`, `documents`, `settings` and
`events`; never `calls`, `http`, `secrets` or `collaboration`
(`APP_GRANT_REFUSED`). Ask for the fewest: while a draft holds only `store`,
`clock` and `random`, the builder's writes and checks run without asking;
with any other grant, once the session has read the draft, each asks the
person. A preview asks whenever its grants or commands differ from the last
preview the person confirmed.

A preview never reaches the person's data: it refuses every call through
`documents`, `projects` and `events` and every settings write with
`APP_PREVIEW_GRANT_REFUSED` (settings read their defaults), and its store is
its own, empty at first. The person publishes to self to use real data. Until
the person confirms a preview it may call only its `store`, `clock` and
`random` and the shell's `scope-get`, `appearance-get`, `overlay-list` and
`overlay-dismiss`; anything else is `APP_PREVIEW_UNCONFIRMED`.

## Handlers

```js
import { serveWorkerHandlers } from '@lushly-dev/loam-sdk/remote';

serveWorkerHandlers({
	/** @param {{ name: string }} input */
	async 'item-add'(input, ctx) {
		const items = (await ctx.store.get('items')) ?? [];
		items.push({ name: input.name });
		await ctx.store.put('items', items);
		return { success: true, data: { item: { name: input.name } } };
	},
	async 'item-list'(_input, ctx) {
		return { success: true, data: { items: (await ctx.store.get('items')) ?? [] } };
	},
});
```

- Handlers are keyed by the command's name **without** its domain.
- A handler returns a `CommandResult`: `{ success: true, data }`, or
  `{ success: false, error: { code, message, suggestion } }` with a
  `suggestion` that says how to recover. A throw answers `HANDLER_THREW`, whose
  result says only that it threw; the thrown message goes to the console. A
  value that is not a result, or does not clone, is `HANDLER_RESULT_INVALID`.
- `ctx` holds `traceId`, `scope`, `config` and `client`, and with its grant:
  `now()` (`clock`), `random()` (`random`), `store` (`get`, `put`, `delete`,
  `list(prefix)` — returning values directly; write is `put`, never `set`),
  `documents` (`get`, `list`, `links`) and `events.list` (returning
  `CommandResult`). Use `ctx.now()` and `ctx.random()`, not `Date.now()` or
  `Math.random()`.
- The store belongs to the artifact and the person, never shared between
  people.
- `console.log`, `warn` and `error` go to the draft's log, lines cut at 2,000
  characters and at most 20 a second.

## Views

```js
import { client, connectWorkerView, h } from '@lushly-dev/loam-sdk/remote';

connectWorkerView((root) => {
	let value = '';
	const name = h('violet-text-field', { label: 'Item', required: true });
	name.on('input', (payload) => {
		value = payload.value ?? '';
	});
	const add = h('violet-button', { appearance: 'primary' }, 'Add');
	add.on('click', async () => {
		const result = await client.call('item-add', { name: value });
		if (result.success) {
			value = '';
			name.setValue('');
		}
	});
	root.append(h('section', {}, h('h1', {}, 'Pantry'), name, add));
});
```

- `h(tag, attributes, ...children)` makes an element; an element has
  `setAttribute`, `removeAttribute`, `setValue`, `setChecked`, `setText`,
  `append`, `remove`, `on(event, listener)` and `call(method)`. A removed
  element is never used again. The root takes `append` only.
- An event's payload is `{ value?, checked?, detail?, open? }` (`open` only on
  a dialog's `open-change`): no event object or node crosses, so keep the
  field's value from its `input` events.
- `client.call(name, input)` reaches the app's own command by its name
  without the domain, and any other name as a shell command under the app's
  grants. `context.current` holds the theme; `context.on` reports changes.
- Tags, attributes, events and methods come from the kit's allow-list
  (`app-kit-list`); a literal name off it is an `APP_KIT_UNKNOWN` warning and
  is refused when it runs. How to lay a view out:
  `loam-design`'s [worker-views reference](../loam-design/references/worker-views.md).
- Operations before the next microtask go as one batch, so build a tree before
  an `await`.

## What the check refuses in code

- **Imports** (`APP_IMPORT_REFUSED`): only relative `.js` files in the draft
  and `@lushly-dev/loam-sdk/remote`. No dynamic `import(`.
- **The DOM** (`APP_DOM_REFUSED`): no `document`, `window` or `customElements`.
- **Code from strings** (`APP_EVAL_REFUSED`): no `eval`, `Function` or
  `importScripts`; no `globalThis` or `self` passed around or read by a
  computed name; no call of a `constructor` member; no timer given a string.
- **The linker** (`APP_BUNDLE_FAILED`): a module that does not parse; an
  import of a file the draft does not hold or a name it does not export; an
  exported `let` or `var`, or an exported function or class the module
  reassigns (exports are copied once their module has run: export a `const`
  or a function and change state inside an object); an import cycle; a
  top-level `await`; `import.meta`; a name beginning `__loam$`; `<!--`
  anywhere; one name from two `export *`; and a manifest whose `handlers` is
  not `dist/handlers.js` or whose view `path` is not `dist/view.js`.
