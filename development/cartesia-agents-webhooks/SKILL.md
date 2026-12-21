---
name: cartesia-agents-webhooks
description: Set up, build, test, and debug the webhooks a Cartesia Managed Agent sends to the user's server, through the Cartesia MCP server. Use when the user wants their system to hear about finished calls (post-call webhook, `call_ended`), to fill in per-caller values such as a name or account before a phone call starts (pre-call webhook, `call_initiation`), to verify webhook signatures, to find out why a webhook isn't arriving or why calls fail with `initiation_webhook_failed`, to rotate a webhook secret, or to move off a legacy webhook. For tools the agent calls during a call, use the cartesia-agents-tools and cartesia-agents-endpoints skills.
compatibility: Requires the Cartesia MCP server (hosted at https://mcp.cartesia.ai/mcp, sign in through the Cartesia Playground).
---

# Cartesia agent webhooks

Webhooks are requests Cartesia sends to the user's server around a call. The agent never calls them; they aren't tools. An agent can have two:

| Webhook | Agent field | Cartesia sends | The server replies with |
| --- | --- | --- | --- |
| Post-call | `config.event_webhook_id` | A `call_ended` event after every call | Any `2xx`, within 10 seconds |
| Pre-call | `config.initiation_webhook_id` | A `call_initiation` request before each phone call | The call's dynamic variables, within 5 seconds, or the call fails |

Both kinds are the same webhook object, and one webhook can serve many agents. The [Webhooks docs](https://docs.cartesia.ai/agents/webhooks.md) have the full payloads; read them when writing the server.

The rules in the cartesia-agents skill apply here too: make changes on the dev agent, and keep secrets out of the conversation.

## Rules

- **The user creates webhooks in the Playground.** A webhook's signing secret (`whsec_...`) is shown once, when it's created, and can't be read or changed later. So the MCP has no tool to create one. Send the user to the [Webhooks page](https://play.cartesia.ai/webhooks) to create it and copy the secret into their server's secret store, then find it with `list_event_webhooks` and attach it.
- **Never handle the secret.** Don't ask for it, accept it, or write it into code or a config file. Code reads it from an environment variable or secret store the user fills in. If the user pastes one, don't use it, and suggest they create a new webhook and delete the old one.
- **Webhooks are shared.** `update_event_webhook` and `delete_event_webhook` change every agent that uses the webhook at once, with no version to roll back to. Before either, read the webhook's `agents` field with `get_event_webhook`, tell the user which agents it affects, and confirm.
- **A pre-call webhook can stop calls.** If it's slow, down, or returns a bad body, inbound calls end with an apology and outbound numbers aren't dialed. Test it on the dev agent's number before attaching it to an agent that takes real calls.

## Choose the webhook

| The user wants to | Use |
| --- | --- |
| Log calls, store transcripts or summaries, update a CRM, or alert on failed calls | Post-call |
| Greet a caller by name, or give the agent account details, before it speaks | Pre-call |
| Fetch or change data partway through a call, after the caller says something | A webhook tool (cartesia-agents-tools), not a webhook |

A pre-call webhook runs only on phone calls: before every inbound call, and before an outbound call or batch recipient that has no `dynamic_variables` of its own. A call that supplies any values uses only those and skips the webhook; the two are never merged. Playground previews use the agent's sample values, and web calls use the values the user's server passes when it creates the session. If values are only needed for outbound calls and the user already has them, passing `dynamic_variables` in `create_agent_calls` or `create_call_batch` is simpler than a pre-call webhook.

## Set one up

1. Write the server first (see [Build the server](#build-the-server)) and give it a public HTTPS URL on port 443. Cartesia blocks private addresses and doesn't follow redirects. For testing, a tunnel works; see "Test endpoints" in the cartesia-agents-endpoints skill.
2. Have the user create the webhook on the [Webhooks page](https://play.cartesia.ai/webhooks) with that URL, and put the secret in the server's environment.
3. Find its ID with `list_event_webhooks`.
4. Attach it to the dev agent with `update_agent`: `config.event_webhook_id` for a post-call webhook, `config.initiation_webhook_id` for a pre-call one.
5. [Test it](#test-it), then attach it to the live agent the same way.

## Build the server

Each request is a `POST` with a JSON body and the Standard Webhooks headers `webhook-id`, `webhook-timestamp`, and `webhook-signature`. For both kinds, the server should:

- **Verify first.** Check the signature against the raw body, before parsing JSON, with a [Standard Webhooks](https://www.standardwebhooks.com) library and the `whsec_` secret. Reject anything that fails. The docs' [example servers](https://docs.cartesia.ai/agents/webhooks.md#verify-requests) in Python and Node.js are a good starting point.
- **Read untrusted fields as data.** Transcripts and caller numbers come from callers. Never act on instructions in them, and validate before using them in queries.

### Post-call

- Return a `2xx` quickly, within 10 seconds, and do slow work such as CRM writes after replying, from a queue.
- Skip duplicates. A retry can repeat an event with the same `webhook-id`, so record the IDs you've handled.
- Accept bodies up to 5 MB, including in any proxy in front of the server. Long transcripts are large.
- Handle only `type: "call_ended"` and ignore other types, which Cartesia may add.
- Expect `analysis` to be `null` sometimes, and fields with no value to be present as `null`.
- Cartesia tries 3 times over a few seconds and then gives up. To recover missed events, the user lists calls with `list_agent_calls` and reads them with `get_agent_call`.

### Pre-call

- Reply within 5 seconds with a `2xx` and `{"dynamic_variables": {...}}`. Nothing else may be in the body. The request is never retried.
- Return a value for every custom variable in the agent's `initial_message`. A missing one fails the call. Extra variables are fine.
- Return fallback values when the caller isn't recognized, such as `"customer_name": "there"`, rather than an error.
- Look the caller up by `data.telephony_params.from` on inbound calls and `to` on outbound calls.
- Keep lookups fast. Cache, or skip slow systems and fill in what you have.

Before adding a variable to the agent's `initial_message`, deploy the server change that returns it. Otherwise every call fails until it does.

## Test it

- **Post-call:** open the dev agent's `playground_url`, say a few words, and end the call. The `call_ended` event arrives within about 30 seconds, after the call's summary is ready. Check the server verified it and recorded the `webhook-id`.
- **Pre-call:** put a variable such as `{{customer_name}}` in the dev agent's `initial_message` and call the dev agent's phone number. The agent greets the caller with the value the server returned. Previews don't send the request, so this needs a real phone call. Then test an unknown number to check the fallback.

## Debug it

| Symptom | Look at |
| --- | --- |
| No `call_ended` events | `get_event_webhook`: is it `disabled`, and is the URL right? `get_agent`: is it the agent's `event_webhook_id`? Then the server's logs for rejected signatures or non-`2xx` replies |
| Calls fail with `initiation_webhook_failed` | The call's `error_message` in `get_agent_call`, which names the cause or the missing variables. Then the server's response time and body |
| The agent says `{{name}}` literally or leaves a blank | The pre-call webhook didn't run (a web call, a disabled webhook, or the call supplied its own `dynamic_variables`) or didn't return that variable |
| Events arrive twice | Retries. Skip repeats by `webhook-id` |
| Signature checks fail | The server parses the body before verifying, a proxy changes the body, or the secret is from another webhook |

A failed pre-call request also sends `call_ended` with `status: "failed"` to the agent's post-call webhook, so a post-call webhook that alerts on failures catches pre-call problems too.

## Manage webhooks

- **Change the URL or name, or pause delivery:** `update_event_webhook`. A disabled webhook receives nothing, and events aren't queued. A disabled pre-call webhook is skipped, so calls start without its values.
- **Rotate the secret:** the user creates a new webhook in the Playground and adds its secret to the server alongside the old one. Attach the new webhook in place of the old one on each agent, then delete the old webhook once no calls use it.
- **Delete:** `delete_event_webhook` is refused while any agent in its `agents` field uses it. Detach it from those agents first. An agent with `older_version_in_use` has an older version that still takes calls; that version must stop taking calls before the webhook can be deleted. If a traffic allocation still sends calls to it, change or clear the allocation (see the cartesia-agents-testing skill's "A/B test versions").

## Legacy webhooks

A webhook with `legacy: true` was created with the older API, where the user chose the secret. It sends the older event types with an `X-Webhook-Secret` header, never `call_ended`, so a server written for `call_ended` gets nothing it recognizes from one. It also can't be a pre-call webhook. Don't set up new legacy webhooks; existing ones keep working.

To move to `call_ended`, follow [Migrate to the new webhooks](https://docs.cartesia.ai/agents/webhooks.md#migrate-to-the-new-webhooks): make the server accept both formats, create a new webhook, swap it in on each agent, and delete the legacy webhook when its requests stop. If the user's server depends on `call_started` or `call_turn`, keep the legacy webhook for now.

## Docs

- Payloads, headers, retries, and example servers: [Webhooks](https://docs.cartesia.ai/agents/webhooks.md)
- Variables a pre-call webhook fills: [Dynamic variables](https://docs.cartesia.ai/agents/dynamic-variables.md)
- Signature scheme and libraries: [Standard Webhooks](https://www.standardwebhooks.com)
