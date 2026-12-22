---
name: fcode-onprem-agent
description: Build a Factorial Code App that exchanges files with software installed on the customer's own machines (an on-premise payroll or accounting package) through the on-premise agent — pushing files, handling replies, pull batches and status in the `onprem-agent-events` process, acking, legal-entity scopes, and putting the agent install step in the App's own flow, with the SDK's `onPremAgent` (JavaScript) / `onprem_agent` (Python). Use when an App must reach a system with no API that reads and writes files on a customer machine.
license: MIT
metadata:
  category: factorial-code
---

# Factorial Code — On-premise agent

The **on-premise agent** connects an App to software that runs on the customer's
own machine and only reads and writes files in a folder: a payroll or
accounting package on an office server, usually with a small **connector**
next to it, written by the software's partner, that turns its files into the
software's imports and exports.

The customer installs the agent (a signed Windows service with a tray icon) on
that machine. It connects **out** to Factorial over HTTPS 443 (through the
customer's proxy), and moves files between the App and its folder. Three
parties, three responsibilities:

| Who | Owns |
|---|---|
| **The App** (your processes) | What to send and when, the file formats, what to do with replies and incoming files |
| **The agent** | Moving bytes to and from the folder, safely: atomic writes, retention, retries, updates. It never reads file contents |
| **The connector** (partner, on the machine) | Reading what the App sent into the software, writing replies and files back |

File formats belong to the App and the connector. The agent and the gateway
check only names, sizes, counts and SHA-256: never add format logic expecting
them to validate content.

## Prerequisites

- The App must use the on-premise agent. Pick "Uses the on-premise agent" in
  the App type step when creating the App in the dashboard; it is independent
  of the integrations framework. To move an existing App onto it, ask your
  Factorial contact (dashboard App settings). It cannot be enabled from the
  workspace, and it cannot be turned off.
- Once on, the App's workspaces inherit the base of its language,
  **`base-onprem-agent-js`** or **`base-onprem-agent-py`**. It provides the
  **On-premise agent** App tool (install / revoke agents) and the install-flow
  steps below.
- **The App needs permission to read employees** (its OAuth scopes). The base's
  agent form asks for no email: it makes the Factorial user submitting it the
  installation's alert contact, and reads their email from the Factorial API
  by their access (`fcode.context.factorial.actor.access_id`, with the
  installation's `FACTORIAL_TOKEN`). Without that permission the form says the
  App can't read employees and creates no token.
- The SDK finds the gateway by itself: in a process of an installation, it asks
  Factorial Code for the gateway's address and a short-lived token
  (`fcode.onPremAgentAccess()`, renewed as needed). There is nothing to
  configure and no variable to read. A `dev-` workspace has no installation, so
  it has no gateway: the SDK throws `FcodeOnPremAgentConfigError` there. It
  throws the same error when an installation can't get access right now (an
  outage), so never read it as "no gateway": where a page should still render,
  skip the SDK when `fcode.team.slug` doesn't start with `deploy-`, as the
  base's `readInstances()` / `read_instances()` does.

## The SDK

```js
const { onPremAgent } = require("@factorialco/fcode-sdk"); // ready-made; gets gateway access by itself
// or: const { FcodeOnPremAgent } = require("@factorialco/fcode-sdk"); new FcodeOnPremAgent({ ... })
```

```python
from fcode_sdk.onprem_agent import onprem_agent  # or FcodeOnPremAgent
```

| Call (JS / Python) | What it does |
|---|---|
| `push({ files, scope?, instanceId?, syncRunId?, idempotencyKey? })` / `push(...)` | Creates a push batch, streams each file (string, bytes, Blob, stream), commits. Returns `{ batchId, files }` once the gateway stored it — **not** once delivered; delivery continues while the agent is offline. |
| `readReply(batchId)` / `openReply(batchId)` | The connector's reply to a push batch (whole / stream). |
| `openFile(batchId, name)` / `readFile(...)` | A pull batch's file. Prefer the stream: files go up to 90 MiB. |
| `ack(batchId, content?)` | Acks a pull batch once (any content, possibly empty). Same content again is fine; different content is a conflict. |
| `status()` | `{ instances: [...] }`: status, scope (`{ id, label }` or `null`), version, last heartbeat and sync, pending batches, connector. |
| `createEnrolmentToken({ createdByEmail, scope? })` | Single-use token (24 h) plus `installerUrl` and `itChecklistUrl`. The email becomes the installation's one alert contact, for every agent, replacing the previous one, so pass the email of the Factorial user going through the flow, never a typed address. |
| `revokeInstance(instanceId)` | Stops an agent for good; it needs a new token to come back. Its batches still waiting fail. |
| `onReply` / `onBatch` / `onStatus`, `handleEvent(parameters)` | Event handling, below. |

Python mirrors every call in snake_case (`read_reply`, `open_file`,
`create_enrolment_token`, `handle_event`, `on_batch`, …). Its data stays in
wire shape, snake_case keys: `status()` instances (`instance_id`,
`last_heartbeat_at`, `pending_batches`) and event `data` (`batch_id`,
`instance_id`). Its handlers are plain functions, not `async def`.

`createEnrolmentToken` and `revokeInstance` are admin actions: a token lets a
machine receive the company's files. Prefer the base's **On-premise agent** tool
(below), which already guards them. A process of your own that calls either one
must set `"requiredPolicies": [["marketplace.integrations.install"]]` in its
`factorial` block, as the base's processes do (the policy that guards installing
the App), and take `createdByEmail` from the acting user in
`fcode.context.factorial`, never from the form's parameters.

Compression is the SDK's business: uploads go gzipped, downloads come back as
the original bytes. Sizes and SHA-256 are always of the original bytes.

Limits per batch: 1 to 1000 files. Files you push, and acks, go up to 2 GiB each;
the files of a pull batch, and replies, which the connector sends, up to 90 MiB each
(the agent moves a bigger one to `failed\` and it never reaches the App). Names are plain file
names; `manifest.json`, `meta.json`, `error.json`, `reply` and `ack` are reserved,
and Windows refuses or mangles a few more, so they are refused too: two names
differing only in case, names ending in `.`, and device names in any case and
with any extension (`CON`, `PRN`, `AUX`, `NUL`, `COM0`–`COM9`, `LPT0`–`LPT9`:
`nul`, `COM1.txt`).

## Receiving events: `onprem-agent-events`

Every installation workspace needs a process with the slug Factorial invokes,
**`onprem-agent-events`** (a fixed name, not one of the lifecycle slugs).
Factorial runs it once per event, with the event as its parameters. The gateway never calls the App directly: it posts the event to
Factorial, which invokes the process as a **backend** Factorial Action, as a
system actor. So the process is exposed to backend calls, waits for the result,
and has **no webhook**:

```json
// processes/onprem-agent-events/metadata.json (only the relevant keys)
{
  "webhook": { "enabled": false },
  "factorial": { "enabled": true, "awaitResult": true, "backend": { "enabled": true } }
}
```

(The `factorial` block itself is owned by `fcode-factorial-actions`.) Keep
`awaitResult: true`: with `false`, the process answers `started` before it has
handled anything, so Factorial refuses every event as not delivered. The gateway
delivers each one again for 48 hours, the process runs again on every attempt
(importing duplicates unless its handlers are idempotent), and the App's team gets
an email about a failing events process. Nothing gets through until the process
awaits its result.

```js
// processes/onprem-agent-events/index.js
const { onPremAgent } = require("@factorialco/fcode-sdk");

onPremAgent.onReply(async ({ batchId, reply, scope }) => {
  const text = (await onPremAgent.readReply(batchId)).toString("utf8");
  // record the outcome of what you pushed
});

onPremAgent.onBatch(async ({ batchId, files, scope, instanceId }) => {
  for (const file of files) {
    const stream = await onPremAgent.openFile(batchId, file.name); // never whole in memory
    // import it
  }
  return "ok"; // returned content (or "") is sent as the batch's ack
});

onPremAgent.onStatus(async ({ instanceId, status }) => {
  // status is the instance as status() lists it; status.status is online, offline, …
});

async function main() {
  // Factorial runs this for the gateway as a system actor: refuse a run with hand-made parameters.
  const actor = fcode.context.factorial?.actor;
  if (actor?.type !== "system" || actor.service !== "on-premise-gateway") {
    throw new Error("onprem-agent-events only handles events from the on-premise gateway");
  }
  return onPremAgent.handleEvent(fcode.context.parameters);
}
module.exports = { main };
```

```python
# processes/onprem-agent-events/main.py
from fcode_sdk.onprem_agent import onprem_agent


@onprem_agent.on_reply
def on_reply(data, event):
    text = onprem_agent.read_reply(data["batch_id"]).decode("utf-8")
    # record the outcome of what you pushed


@onprem_agent.on_batch
def on_batch(data, event):
    for file in data["files"]:
        with onprem_agent.open_file(data["batch_id"], file["name"]) as stream:
            pass  # import it, never whole in memory
    return "ok"  # returned content (or "") is sent as the batch's ack


def main():
    # Factorial runs this for the gateway as a system actor: refuse a run with hand-made parameters.
    actor = (fcode.context.factorial or {}).get("actor") or {}
    if actor.get("type") != "system" or actor.get("service") != "on-premise-gateway":
        raise RuntimeError("onprem-agent-events only handles events from the on-premise gateway")
    return onprem_agent.handle_event(fcode.context.parameters)
```

| Event | `data`: JS (camelCase) / Python (snake_case, as on the wire) |
|---|---|
| `agent.reply` | `{ batchId, instanceId, scope, reply: { size, sha256 } }` / `batch_id`, `instance_id` — the connector replied to a push batch, now closed |
| `agent.batch` | `{ batchId, instanceId, scope, files: [{ name, size, sha256 }] }` / `batch_id`, `instance_id` — a pull batch from the machine |
| `agent.status` | `{ instanceId, status }` / `instance_id` — `status` is the instance as `status()` lists it |

`scope` is the agent's scope, an object `{ id, label }`, or `null` for an unscoped
agent, while `push({ scope })` takes the id: push back with `scope: scope.id`
(Python: `data["scope"]["id"]`), and compare `scope?.id === "le-12"`, never the
object.

Rules:

- **At least once.** An event can arrive again (after a timeout, a restart).
  Make handlers idempotent: key what you record by the event id (second handler
  argument) or the batch id.
- **A thrown error is retried** (10 s doubling to 1 h, for 48 h), and so is a
  run that exceeds the synchronous budget (about 50 s). Keep handlers short:
  import what fits, and hand long work to another process or a scheduled run.
  A pull batch counts as delivered only when its event succeeded.
- **One ack per pull batch.** Every `onBatch` handler runs, and at most one may
  return ack content: if two do, the event fails with `multiple_acks` and no ack
  is sent.
- Events carry only metadata. Read contents through the SDK, as streams.
- **Pull files and replies are untrusted input.** Whatever runs on the
  customer's machine writes them, and the agent and the gateway check only
  names, sizes and SHA-256. Validate their format and limits, and import or
  update only records that belong to the batch's `scope.id`: an agent scoped to
  `le-12` can still deliver records for `le-34`.
- The process runs for the gateway only: check that `fcode.context.factorial.actor`
  is the system actor `on-premise-gateway` (as above), so a run with hand-made
  parameters can't import another entity's batch. A local `fcode run` fails that
  check too.
- Unknown event types return `{ handled: false }`: don't throw on them.

## Scopes: one agent per legal entity

When each legal entity keeps its own on-premise dataset (one Sage company per
Société, say), give each agent a **scope** (the base's form enrols it, below) and
push with `push({ scope: id, files })`, so a folder only ever receives one entity's
files. Replies and pull batches carry the scope, so the App knows the entity
without a lookup. Without scopes, an installation should have exactly one active agent,
serving the whole company: as soon as it has two, the gateway refuses a `push`
that names neither `scope` nor `instanceId` (422 `instance_required`), so a
second agent installed for redundancy breaks every unscoped push. With more than
one agent, give them scopes, or pass `instanceId` on every push. The same
`instance_required` comes back with no active agent at all (not installed yet,
the install step skipped, every agent revoked): a sync that pushes right after
installing must handle it, and tell the admin to install the agent.

The base sets scopes up for you. Define a module `onprem-agent-scopes` in the App
that exports `agentScopes()` (Python: `agent_scopes()`), returning what an agent
can serve:

```js
// modules/onprem-agent-scopes/onprem-agent-scopes.js
async function agentScopes() {
  // One per legal entity or dataset; read them from the App's settings or Factorial.
  return [
    { id: "le-12", label: "ACME Iberia S.L." },
    { id: "le-34", label: "ACME France SAS" },
  ];
}

module.exports = { agentScopes };
```

Ids are 1 to 100 characters of `A-Z a-z 0-9 . _ : -`, labels 1 to 200 characters,
and ids don't repeat. The base's form (the **On-premise agent** tool and the
install step) then asks which scope a new agent serves, offers only those no
active agent serves yet, and creates the scoped token. Each scope has at most one
active agent: the gateway refuses a token, or an enrolment, for a scope another
agent serves (409 `scope_taken`), and the base's form explains it. Don't write
your own setup step for scopes: it would have to repeat those checks and
explain that refusal itself.

## Installing the agent from the App

The inherited **On-premise agent** App tool always lets an admin install
another agent or revoke one. To make it part of installing the App, put the
base's two pages in the App's `install` flow, after a first `fields` step and
before the App's own settings, and skip them once an agent exists:

```json
"ui:steps": { "steps": [
  { "title": "Welcome", "fields": ["intro"] },
  { "title": "On-premise agent", "process": "onprem-agent-setup" },
  { "title": "Install the agent", "process": "onprem-agent-instructions" },
  { "title": "Settings", "process": "settings" }
] }
```

```js
// processes/install/index.js
async function main() {
  const { agentStepsToSkip } = fcode.import("onprem-agent-setup");
  return { skipSteps: await agentStepsToSkip() };
}
```

(`skipSteps` is the flow's own mechanism: see `fcode-forms`, `references/multi-step.md`.) Python:
`fcode.import_module("onprem-agent-setup").agent_steps_to_skip()`. The base
module also exports `agentConnectionMessage()` / `agent_connection_message()`
(markdown saying whether the agent is connected, for the message that ends the
flow). An App with scopes uses the same steps: the base asks for the scope
there, from the App's `onprem-agent-scopes` module (above).

## Gotchas

- `push` returning is not delivery: track the reply (`onReply`), and show the
  customer `status()` (pending batches, last sync) rather than assuming.
- Don't poll `status()` in a loop to wait for a reply: `onReply` is the signal.
- Never put file contents in logs, variables or the datastore just to pass
  them between processes: keep the `batchId` and read again (files are kept 7
  days after the batch ends; then they answer 410).
- The agent's own settings (folder, proxy, connector account) are the
  customer's IT business, set on the machine. The App never configures them.
