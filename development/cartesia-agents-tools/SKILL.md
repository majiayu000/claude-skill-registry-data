---
name: cartesia-agents-tools
description: Add, change, and debug the tools a Cartesia Managed Agent can call during a call, through the Cartesia MCP server. Use when an agent needs to end or transfer calls, press keys, detect voicemail, look up or change data in another system, hand an important decision to another system (webhook tools), or trigger something in the caller's app (client tools); or when a tool is never called, called at the wrong time, fails, or times out. Build and test the agent itself with the cartesia-agents skill.
compatibility: Requires the Cartesia MCP server (hosted at https://mcp.cartesia.ai/mcp, sign in through the Cartesia Playground).
---

# Cartesia agent tools

Tools are actions a Managed Agent takes during a call. The model picks a tool from its name, its description, and the conversation. This skill covers choosing the kind of tool, defining it, attaching it, and testing it. Each MCP tool's description explains its arguments.

The rules in the cartesia-agents skill apply here too: make changes on the dev agent, look IDs up, read before you write, and keep secrets out of the conversation.

## When an agent needs a tool

Suggest a tool whenever the agent has to read from or write to anything outside the conversation, not only when the user asks for one:

- **Look something up:** order status, account details, opening times that change, availability.
- **Change something:** book or move an appointment, create a ticket, update a record, log the outcome of the call.
- **Make a decision that matters.** The models fast enough for voice are not the strongest reasoners, and their answers vary from call to call. When a decision has real consequences, such as eligibility, pricing, approving a refund, or where to route a caller, suggest to the user that the agent collect the facts and send them to an endpoint where a deterministic rule, a larger model, or a decision service decides, and that the agent relay the result. If the user agrees, the instructions say which facts to gather, when to call the tool, and to follow its answer.

If the user describes the agent deciding something important from the instructions alone, suggest moving that decision behind a tool, and explain why. The user decides whether to, and builds or chooses the endpoint; this skill defines the tool that calls it.

## Pick the kind of tool

| The agent needs to | Kind | Where it lives |
|---|---|---|
| End the call, transfer, press keypad tones, detect voicemail, or wait while the caller takes a moment | System tool | `config.system_tools` on the agent |
| Read or change data in another system: the user's API or a third-party service | Webhook tool | A shared tool, attached by ID |
| Do something in the user's own app, such as open a page or read on-screen state | Client tool | A shared tool, attached by ID |

Client tools only run on calls that come through the user's app over the [WebSocket API](https://docs.cartesia.ai/line/integrations/websocket-api.md). On phone calls and Playground previews the agent does not see them, so a phone agent that needs data must use a webhook tool.

## Shared tools change every agent at once

Webhook and client tools are shared. Editing one with `update_agent_tool` changes it at once for every agent that uses it, with no version to roll back to. Before editing a tool:

1. Check who uses it with `get_agent_tool` and `expand: ["agents"]`.
2. If a live agent uses it, create a new tool with the change, attach it to the dev agent, and test there. Once it is promoted, delete the old tool only when no agent uses it.

A copy never has the original's credentials: `get_agent_tool` doesn't return secret values, and the MCP can't send them. Create the copy without `authentication` or secret headers, then ask the user to add the credentials to the new tool in the Playground before testing. Never ask the user to paste them into the conversation.

Attaching and detaching do create agent versions. Prefer `attach_agent_tool` and `detach_agent_tool` over sending `config.tools` to `update_agent`, which replaces the whole list. An agent can use up to 64 tools.

## Write the name and description

The description is how the model decides when to call the tool. Say what the tool does and when to use it, in one or two sentences: "Looks up an order by its number. Use it when the caller asks about an order's status or delivery date." Name it as a plain verb phrase, such as `lookup_order`.

Write the "when" in the caller's words, covering the ways they're likely to ask: "Use it when the caller asks where their order is, when it will arrive, or whether it has shipped" catches more calls than "Use it for order status requests". The same goes for a transfer's `condition`.

Then say in the agent's instructions what to do with the result and what to say if the tool fails (see the cartesia-agents-prompting skill). The description says when to call the tool; the instructions say how the call goes around it.

## Execution settings

Webhook and client tools have no defaults for these, so decide them with the user:

- **`pre_tool_speech`**: whether the agent speaks before calling the tool.
  - `force`: always speak first. Use it when the caller waits on the result, so the line isn't silent while the tool runs and the caller doesn't think the call dropped. The agent writes this line itself, so it fits the moment; to shape it, say in the instructions what the agent tells the caller before each tool. A good line says what is happening and, for slower tools, that it takes a moment:
    - "One moment while I pull up your order."
    - "Let me see what's open on Tuesday. This takes a few seconds."
    - "I'll book that for you now."
  - `off`: don't speak. Use it for actions the caller doesn't need to hear about.
  - `auto`: the agent decides each time.
- **`execution_mode`**: `immediate` when the agent needs the result to answer. `async` when the call can carry on without it, such as logging a note.
- **`response_timeout_secs`**: 1 to 120, default 20. Keep it short for lookups the caller waits on.

See [Tools](https://docs.cartesia.ai/agents/tools.md#execution-settings).

## System tools

Set these on the agent's `config.system_tools` with `update_agent`. Omitting a tool leaves it as it is, `null` disables it, and `{}` enables it with defaults. Keep the built-in descriptions unless the agent calls a tool at the wrong time.

- **`end_call`**: almost every agent needs it. Without it, the agent can only say goodbye and stop talking.
- **`transfer_to_number`**: needs `transfers`, each with a destination and a `condition` that says when to use it. Destinations are E.164 numbers, SIP URIs (with SIP trunking), or one `{{variable}}`. Transfers only work on phone calls; a Playground or WebSocket test returns an error instead.
- **`voicemail_detection`**: for outbound calls. Set `message` to leave one before hanging up.
- **`send_dtmf`**: for agents that navigate phone menus.
- **`skip_turn`**: lets the caller say "give me a moment" without the agent filling the silence.

See [System tools](https://docs.cartesia.ai/agents/system-tools.md).

## Webhook tools

When the model calls a webhook tool, Cartesia sends an HTTPS request and gives the response body to the model. The endpoint can be the user's own API or a third-party API called directly. Ask the user for the URL and method, and for the API's documentation if it is a third-party service.

**Parameters.** A request can carry values in three places: placeholders in the URL path, such as `{order_id}` in `/orders/{order_id}` (`path_params_schema`, one entry per placeholder), the query string (`query_params_schema`), and a JSON body for `POST`, `PUT`, and `PATCH` (`request_body_schema`). Each value is filled in one of three ways:

- **The model fills it in** from the conversation. Give it a `description` saying what goes there and what it looks like, with an example when the format matters, such as "The order number the caller reads out, like ORD-12345". Add an `enum` if only certain values are valid.
- **A fixed value** that is the same on every request, such as an API version or account ID. Set `constant_value`. The model never sees or changes it.
- **A dynamic variable** that is already known: passed in when the call started, such as a customer ID on an outbound call, or saved from an earlier tool's response (see Responses). Set `dynamic_variable` to its name. If it has no value when the tool runs, Cartesia doesn't send the request and tells the model the tool failed.

Leave the model only what the caller says. Every value it fills in is one it can get wrong, so anything already known should be a fixed value or a dynamic variable.

**Credentials.** The MCP cannot send them. Create the tool without `authentication` or secret headers, then have the user add the bearer token, basic auth, or API key header at [play.cartesia.ai/tools](https://play.cartesia.ai/tools). Never put a credential in a plain header value. When updating a tool that has credentials, send the secret objects back as `get_agent_tool` returned them to keep them.

**Responses.** What the endpoint sends back is what the model reads:

- **Success (2xx):** the body is the tool result, cut off with a note after 16 KiB. The model reads all of it, so a long or noisy response is slower and easier to misread or read aloud. If the user controls the endpoint, suggest it return only what the agent needs. If not, say in the instructions which fields matter.
- **Failure:** a non-2xx status, a timeout, or an unreachable URL gives the model an error describing what went wrong, and the call carries on. Say in the instructions what the agent does then, such as offering a callback or a transfer.

**Saving values for later.** `assignments` copy fields from a successful JSON response into dynamic variables, so later tools, transfer destinations, and descriptions can use them without the model repeating them. Each assignment names a `dynamic_variable` and a `value_path`: for `{"customer": {"id": "C-42"}}`, the path `customer.id` saves `C-42`. For example, `lookup_customer` saves `customer.id` as `customer_id`, and `book_appointment` sends `customer_id` as a dynamic variable, so the model never handles the ID.

- A missing or `null` field leaves the variable's earlier value. Objects and lists are saved as JSON text.
- Sending `assignments` replaces the whole list, so read the tool with `get_agent_tool` and include the existing ones.

**Limits to check with the user.** The URL must be public HTTPS at its final address, since Cartesia does not follow redirects. `GET`, `PUT`, and `DELETE` are retried once on a network error, `408`, `429`, or `5xx`; `POST` and `PATCH` are never retried.

See [Webhook tools](https://docs.cartesia.ai/agents/webhook-tools.md).

## Client tools

When the model calls a client tool, the user's app receives a `client_tool_call` event on its WebSocket connection, runs the function, and sends `client_tool_result` back if one is expected.

- Describe the arguments in `parameters` as a JSON Schema object with scalar types or arrays of them.
- Set `expects_response: true` when the result changes what the agent says next. The agent waits up to `response_timeout_secs`, then gets `Tool call timed out`. Use `false` for fire-and-forget actions such as opening a page.
- The app must handle the tool by its `name`, so agree the name with whoever writes the app before creating the tool, and tell them when it changes.

See [Client tools](https://docs.cartesia.ai/agents/client-tools.md) for the event shapes.

## Mock an endpoint

To test how the agent handles a tool before the real endpoint is ready, point a webhook tool at an echo service such as [httpbin.org](https://httpbin.org) or [Postman Echo](https://postman-echo.com). They send back the request they receive, so values fixed in the request come back to the agent as the tool result. This lets the user try specific cases, such as an order that shipped, one that can't be found, or a slow lookup, before anything is built.

1. Create a separate mock tool with the name, description, and model-filled parameters the real tool will have, and attach it to the dev agent only.
2. Put the result you want the agent to see in `constant_value` parameters:
   - `GET https://httpbin.org/anything` with query parameters: `status=shipped` comes back under `args`.
   - `POST https://postman-echo.com/post` with a body: it comes back under `json`, so nested fields work.
3. Model-filled parameters come back too, which shows what the model took from the caller. Assignments can be tested with paths such as `args.status` or `json.order.status`.

For failure paths, `https://httpbin.org/status/503` returns that status code, and `https://postman-echo.com/delay/5` waits 5 seconds before answering; a delay longer than `response_timeout_secs` tests a timeout.

The echo response also includes headers, the URL, and other request details, so the agent reads more than a real response would contain.

Echo services are public third-party sites outside the user's control, and anything sent to them may be logged. Never send them confidential or sensitive data, or anything belonging to a real customer:

- Make up every constant value. Use invented names, numbers, and IDs, not ones copied from the user's systems.
- Don't fill a mock's parameters or headers from dynamic variables that carry real data, such as the caller's phone number or a customer ID from production.
- Tell whoever makes the test call that what they say may be sent to the echo service, and to give made-up details rather than their own.
- Attach a mock tool only to a dev agent, never to an agent that takes real calls.

When the real endpoint is ready, create the real tool, attach it to the dev agent, detach the mock, and test again.

## Test a tool

The MCP cannot call a tool on its own; test it on a call.

1. For a webhook tool, ask the user to check the endpoint works with a direct request first, so a call does not fail on something unrelated to the agent.
2. Run a test call on the dev agent (see the cartesia-agents skill). Use a browser test for client tools only through the user's app, and a phone call for transfers.
3. Ask the caller to try the normal case, a value the tool cannot find, and a request the tool should not be used for.
4. Read `get_agent_call_logs` for the request and the error, then `get_agent_call` for what the model did with the result.

| Symptom | Look at |
|---|---|
| Never called | The tool's description, whether it is attached, and whether the instructions say when to use it |
| Called at the wrong time | The description, and the transfer `condition` for transfers |
| Wrong or missing arguments | Parameter descriptions and `enum`, and whether the caller was asked for the value |
| Request skipped for a missing variable | The call's `dynamic_variables`, or the assignment that should have set it |
| Failed or timed out | The call logs, `response_timeout_secs`, the URL, and the credentials in the Playground |
| Long silence before the answer | `pre_tool_speech`, `execution_mode`, and how long the endpoint takes |
| Agent read out raw data | The response is too large or not shaped for the model; ask the user to return less, or say in the instructions how to summarize it |
| Client tool never fired | The call did not come through the WebSocket API, or the app does not handle that tool name |
