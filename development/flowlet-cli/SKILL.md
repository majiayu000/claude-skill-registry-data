---
name: flowplan-flowlet
description: Build, check and publish a Flowlet (a sandboxed custom block for Flowplan) with the flowlet command line tool. Use when asked to write or change a Flowplan Flowlet, block extension or flowplan-plugin.json.
---

# Build a Flowlet

A Flowlet is a folder of static files that Flowplan hosts and shows in a sandboxed frame. `flowplan-plugin.json` declares what it is and what it may do; `flowlet.js` (the SDK, served by Flowplan) is its only way to records and the page.

## Steps

1. `flowlet init <folder>` in an empty folder, then change the files. The template is a working example with records, two actions and an event.
2. `flowlet check <folder>` after every change. Fix every `Error`; read every `Hint`, most of them mean that something will not load.
3. `flowlet dev <folder>` serves it on http://127.0.0.1:4870 with sample records and reloads on changes. Look at it in light and dark, read only and not bound.
4. `flowlet pack <folder>` writes the ZIP. `flowlet publish` uploads it: run it only when the person asked for it.

From a checkout of the Flowplan repository, `flowlet` is `node sdk/flowlet-cli/bin/flowlet.mjs`.

## Rules of the frame

- No inline `<script>`, `<style>`, `style="…"` or `onclick="…"`: the policy blocks them. Use files, `addEventListener` and classes.
- No CDN, no external fonts or pictures: put every file into the folder. No `eval`.
- No cookies, `localStorage` or `sessionStorage`. Keep the block's state with `flowlet.state` (64 KB, 4,000 bytes on the home page).
- Requests only to origins in `grants` (`network:https://api.example.org`), and only when the administrators allow them.
- Write text with `textContent`, never `innerHTML`: record values come from other people.
- Colours from the SDK's variables (`--fp-text`, `--fp-bg`, `--fp-accent`, `--fp-border`, `--fp-muted`), so dark mode and high contrast work. Must fit a phone's width. The height follows by itself.

## Manifest

- Ask for as few `grants` as possible: `records.read`, `records.subscribe`, `records.update`, `records.create`, `page.read`, `user.self`, `workflow.trigger`. Deleting does not exist.
- `dataSources` name the properties the Flowlet uses (`text`, `number`, `checkbox`, `select`, `multiSelect`, `date`, `url`, `person`). People bind them to their own database, so never assume its names. Handle `info.bindings.<source>.bound === false` and `info.readOnly`.
- `actions` are data, not code: Flowplan itself creates or changes one record, from a workflow or an assistant. A value is `{ "input": "<name>" }` or `{ "value": … }`. Needs the grant `records.create` or `records.update`.
- `events` start workflows: declare them with their values and the grant `workflow.trigger`, send them with `flowlet.emit("<event>", { … })`, at most 10 per minute. Send an event when a person did something, never on load or from a subscription: a workflow that changes the same records would set it off again and again.
- Raise `version` with every release.

## SDK

```js
const info = await flowlet.ready; // blockType, readOnly, grants, settings, bindings, data
await flowlet.records.query("items", { filter: { rules: [{ property: "done", op: "unchecked" }] }, sort: [{ property: "title" }], limit: 50 });
const stop = flowlet.records.subscribe("items", {}, (result) => render(result.records));
await flowlet.records.update("items", id, { done: true });
await flowlet.records.create("items", { title: "New" });
await flowlet.emit("completed", { title: "New" });
await flowlet.state.patch([{ op: "set", path: ["tab"], value: "open" }]);
flowlet.toast("Saved", "info");
```

Every call returns a promise and rejects with a readable message: catch it and show it with `flowlet.toast(message, "error")`.

## The API token

`flowlet publish` reads it from `FLOWPLAN_TOKEN` or asks the person for it. Never write a token into a file, a command, a commit or your answer, and never ask the person to paste it into the chat. If it is missing, ask the person to run `flowlet publish` themselves in their terminal.
